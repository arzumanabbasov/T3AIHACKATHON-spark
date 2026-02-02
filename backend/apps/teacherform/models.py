import logging
import json
import os
from django.db import models


logger = logging.getLogger(__name__)


class TeacherForm(models.Model):
    group_number = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to="teacherform/")
    extracted_images = models.ManyToManyField(
        "ExtractedImage",
        related_name="teacher_forms",
        blank=True,
    )
    t3_ai_response = models.ForeignKey(
        "T3AIResponse",
        on_delete=models.CASCADE,
        related_name="teacher_form",
        blank=True,
        null=True,
    )
    video_file = models.FileField(
        upload_to="teacherform/videos/", blank=True, null=True
    )
    video_file_1 = models.FileField(
        upload_to="teacherform/videos/", blank=True, null=True
    )

    def __str__(self):
        return self.title


class ExtractedImage(models.Model):
    image = models.ImageField(upload_to="extracted_images/")
    page_number = models.IntegerField()
    image_number = models.IntegerField()


class T3AIResponse(models.Model):
    prompt = models.TextField()
    response = models.TextField()
    youtube_link = models.URLField(blank=True, null=True)


class UserFeedback(models.Model):
    RATING_CHOICES = [
        ("like", "Like"),
        ("dislike", "Dislike"),
    ]
    FEEDBACK_CHOICES = [
        ("foto", "Foto sorunu"),
        ("content", "Kontent sorunu"),
        ("audio", "Video ses sorunu"),
        ("captions", "Altyazı sorunu"),
        ("view", "Görüntü sorunu"),
        ("other", "Diğer"),
    ]

    interaction_id = models.IntegerField(primary_key=True)
    user_id = models.CharField(max_length=120, blank=True, null=True)
    post_id = models.IntegerField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    rating = models.CharField(
        max_length=100,
        choices=RATING_CHOICES,
        blank=True,
        null=True,
    )
    feedback = models.CharField(
        max_length=1000,
        blank=True,
        null=True,
        choices=FEEDBACK_CHOICES,
    )
    feedback_text = models.TextField(blank=True, null=True)

    session_duration = models.CharField(max_length=100, blank=True, null=True)
    is_mobile = models.BooleanField(blank=True, null=True)
    browser = models.CharField(max_length=100, blank=True, null=True)

    def save(self, *args, **kwargs):
        data = {
            "interaction_id": self.interaction_id,
            "user_id": self.user_id,
            "post_id": self.post_id,
            "timestamp": (
                self.timestamp.strftime("%Y-%m-%d %H:%M:%S")
                if self.timestamp
                else None
            ),
            "rating": self.rating,
            "feedback": self.feedback,
            "feedback_text": self.feedback_text,
            "session_duration": self.session_duration,
            "is_mobile": self.is_mobile,
            "browser": self.browser,
        }

        file_path = "django.json"

        if os.path.exists(file_path):
            with open(file_path, "r") as file:
                try:
                    existing_data = json.load(file)
                except json.JSONDecodeError:
                    existing_data = []
        else:
            existing_data = []

        existing_data.append(data)

        with open(file_path, "w") as file:
            json.dump(existing_data, file, indent=4)

        super().save(*args, **kwargs)
