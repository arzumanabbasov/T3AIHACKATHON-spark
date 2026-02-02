from django.db import models


class VideoGenerator(models.Model):
    input = models.CharField(max_length=1000)
    output = models.FileField(upload_to="videos/", blank=True, null=True)
