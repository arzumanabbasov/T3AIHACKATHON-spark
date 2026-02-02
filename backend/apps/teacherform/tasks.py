from celery import shared_task
import os
import time
from django.utils.translation import gettext_lazy as _
import json
import time

from django.core.files import File
from apps.videogenerator import images, narration, video


from elevenlabs.client import ElevenLabs
import os

from apps.videogenerator.llm import t3_ai_response

elevenlabs = ElevenLabs(api_key=os.getenv("ELEVEN_API_KEY"))
from apps.teacherform.models import TeacherForm


def convert_avi_to_mp4(avi_file_path, output_name):
    command = (
        f"ffmpeg -i '{avi_file_path}' -ac 2 -b:v 2000k -c:a aac -c:v libx264 -b:a 160k "
        f"-vprofile high -bf 0 -strict experimental -f mp4 '{output_name}.mp4'"
    )
    os.system(command)
    return True


@shared_task
def generate_video(teacher_form_id, response_text):
    teacher_form = TeacherForm.objects.get(id=teacher_form_id)
    print("Generating video for teacher form", teacher_form.id)

    short_id = str(int(time.time()))
    caption_settings = {}
    output_file_avi = "short.avi"
    output_file_mp4 = "short.mp4"

    basedir = os.path.join("shorts", short_id)
    os.makedirs(basedir, exist_ok=True)

    response_text.replace("’", "'").replace("`", "'").replace(
        "…", "..."
    ).replace("“", '"').replace("”", '"')

    with open(os.path.join(basedir, "response.txt"), "w") as f:
        f.write(response_text)

    data, narrations = narration.parse(response_text)
    with open(os.path.join(basedir, "data.json"), "w") as f:
        json.dump(data, f, ensure_ascii=False)

    print(f"Generating narration...")
    narration.create(data, os.path.join(basedir, "narrations"))

    print("Generating images...")
    images.create_from_data(data, os.path.join(basedir, "images"))

    print("Generating video...")
    video.create_video(narrations, basedir, output_file_avi, caption_settings)

    video_path_avi = os.path.join(basedir, output_file_avi)
    if not os.path.exists(video_path_avi):
        raise FileNotFoundError(f"AVI file not found at {video_path_avi}")

    print("Converting video to MP4...")
    convert_avi_to_mp4(video_path_avi, os.path.join(basedir, "short"))

    video_path_mp4 = os.path.join(basedir, output_file_mp4)
    if not os.path.exists(video_path_mp4):
        raise FileNotFoundError(f"MP4 file not found at {video_path_mp4}")

    teacher_form.video_file = File(
        file=open(video_path_mp4, "rb"), name=output_file_mp4
    )
    teacher_form.save()
    print(f"DONE! Here's your video: {video_path_mp4}")
