import json
from openai import OpenAI
import time

from django.core.files import File
from apps.videogenerator import images, narration, video
from .models import VideoGenerator


from rest_framework.permissions import AllowAny
from .serializers import VideoGeneratorSerializer
from rest_framework.generics import CreateAPIView
from apps.videogenerator.llm import t3_ai_response


from elevenlabs.client import ElevenLabs
import os

elevenlabs = ElevenLabs(api_key=os.getenv("ELEVEN_API_KEY"))


class VideoGeneratorCreateView(CreateAPIView):
    queryset = VideoGenerator.objects.all()
    serializer_class = VideoGeneratorSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        video_generator_instance = serializer.save()

        short_id = str(int(time.time()))
        caption_settings = {}
        output_file = "short.avi"

        basedir = os.path.join("shorts", short_id)
        os.makedirs(basedir, exist_ok=True)

        response_text = t3_ai_response(serializer.instance.input)

        response_text.replace("’", "'").replace("`", "'").replace(
            "…", "..."
        ).replace("“", '"').replace("”", '"')
        print("Response text: ", response_text)

        with open(os.path.join(basedir, "response.txt"), "w") as f:
            f.write(response_text)

        data, narrations = narration.parse(response_text)
        print("Data: ", data)
        print("Narrations: ", narrations)
        with open(os.path.join(basedir, "data.json"), "w") as f:
            json.dump(data, f, ensure_ascii=False)

        print(f"Generating narration...")
        narration.create(data, os.path.join(basedir, "narrations"))

        print("Generating images...")
        images.create_from_data(data, os.path.join(basedir, "images"))

        print("Generating video...")
        video.create_video(narrations, basedir, output_file, caption_settings)

        print(f"DONE! Here's your video: {os.path.join(basedir, output_file)}")

        video_path = os.path.join(basedir, output_file)

        video_generator_instance.output = File(
            file=open(video_path, "rb"), name=output_file
        )
        video_generator_instance.save()

        print(f"DONE! Here's your video: {video_path}")

        return video_generator_instance
