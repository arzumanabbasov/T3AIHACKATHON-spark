from .models import VideoGenerator
from rest_framework import serializers


class VideoGeneratorSerializer(serializers.ModelSerializer):
    class Meta:
        model = VideoGenerator
        fields = ("input",)
