from apps.teacherform.models import ExtractedImage, TeacherForm, UserFeedback
from rest_framework import serializers
from drf_base64.fields import Base64FileField
import random


class ExtractedImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExtractedImage
        fields = ["image"]


class TeacherFormSerializer(serializers.ModelSerializer):
    file = Base64FileField()
    extracted_images = ExtractedImageSerializer(many=True, read_only=True)

    class Meta:
        model = TeacherForm
        fields = "__all__"
        extra_kwargs = {
            "t3_ai_response": {"write_only": True},
        }


class UserFeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserFeedback
        fields = "__all__"
        read_only_fields = ["interaction_id"]

    def create(self, validated_data):
        random_int = random.randint(1, 100000)
        validated_data["interaction_id"] = random_int

        return super().create(validated_data)
