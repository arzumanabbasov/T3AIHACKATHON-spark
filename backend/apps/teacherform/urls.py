from apps.teacherform.views import (
    TeacherFormCreateAPIView,
    TeacherFormListAPIView,
    UserFeedbackCreateAPIView,
)
from django.urls import path

urlpatterns = [
    path("", TeacherFormListAPIView.as_view(), name="teacher-form-list"),
    path(
        "form/", TeacherFormCreateAPIView.as_view(), name="teacher-form-create"
    ),
    path(
        "user-feedback/",
        UserFeedbackCreateAPIView.as_view(),
        name="user-feedback-create",
    ),
]
