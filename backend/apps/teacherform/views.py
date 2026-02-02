import cv2
import numpy as np
import logging
from rest_framework.generics import CreateAPIView, ListAPIView
from rest_framework.permissions import AllowAny
import fitz
from PyPDF2 import PdfReader
from django.core.files.base import ContentFile

from apps.teacherform.services import generate_completion
from apps.teacherform.tasks import generate_video
from apps.videogenerator.llm import t3_ai_response

from .serializers import TeacherFormSerializer, UserFeedbackSerializer
from .models import T3AIResponse, TeacherForm, ExtractedImage, UserFeedback
from .services import fill_area_with_text, color_symbol_map


logger = logging.getLogger(__name__)


class TeacherFormListAPIView(ListAPIView):
    serializer_class = TeacherFormSerializer
    queryset = TeacherForm.objects.all()
    permission_classes = [AllowAny]


class TeacherFormCreateAPIView(CreateAPIView):
    serializer_class = TeacherFormSerializer
    queryset = TeacherForm.objects.all()
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        teacher_form = serializer.save()
        response_text = self.generate_t3ai_response(teacher_form)
        self.extract_images_from_pdf(teacher_form)
        generate_video.delay(teacher_form.id, response_text)

    def generate_t3ai_response(self, teacher_form):
        reader = PdfReader(teacher_form.file)
        page = reader.pages[0]
        text = page.extract_text()

        response_text = t3_ai_response(text)
        t3ai_response = T3AIResponse.objects.create(
            prompt="prompt",
            response=response_text,
        )

        teacher_form.t3_ai_response = t3ai_response
        teacher_form.save()
        return response_text

    def extract_images_from_pdf(self, teacher_form):
        pdf_path = teacher_form.file.path
        pdf_file = fitz.open(pdf_path)

        for page_index in range(len(pdf_file)):
            page = pdf_file[page_index]
            image_list = page.get_images(full=True)

            for image_index, img in enumerate(image_list, start=1):
                xref = img[0]
                base_image = pdf_file.extract_image(xref)
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]

                image_name = f"{teacher_form.title}_page{page_index + 1}_image{image_index}.{image_ext}"
                image_array = cv2.imdecode(
                    np.frombuffer(image_bytes, np.uint8), -1
                )
                hsv_image = cv2.cvtColor(image_array, cv2.COLOR_BGR2HSV)

                for color, symbol in color_symbol_map.items():
                    # Convert color ranges to tuples if needed
                    if not isinstance(color[0], tuple):
                        color = (tuple(color[0]), tuple(color[1]))

                    lower_color = np.array(color[0])
                    upper_color = np.array(color[1])

                    # Create a mask for the color
                    mask = cv2.inRange(hsv_image, lower_color, upper_color)

                    # Find contours for the current color mask
                    contours, _ = cv2.findContours(
                        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
                    )

                    # Iterate over contours and fill the area with the symbol
                    for contour in contours:
                        x, y, w, h = cv2.boundingRect(contour)
                        fill_area_with_text(image_array, symbol, (x, y), w, h)

                # Convert the modified image array back to bytes
                _, encoded_image = cv2.imencode(f".{image_ext}", image_array)
                image_bytes = encoded_image.tobytes()

                # Save the extracted image
                image_file = ContentFile(image_bytes, name=image_name)
                teacher_form.extracted_images.add(
                    ExtractedImage.objects.create(
                        image=image_file,
                        page_number=page_index + 1,
                        image_number=image_index,
                    )
                )


class UserFeedbackCreateAPIView(CreateAPIView):
    serializer_class = UserFeedbackSerializer
    queryset = UserFeedback.objects.all()
    permission_classes = [AllowAny]
