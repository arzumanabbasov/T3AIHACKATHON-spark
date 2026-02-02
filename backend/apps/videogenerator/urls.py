from django.urls import path

from . import views

urlpatterns = [
    path(
        "generate-video/",
        views.VideoGeneratorCreateView.as_view(),
        name="generate_video",
    ),
]
