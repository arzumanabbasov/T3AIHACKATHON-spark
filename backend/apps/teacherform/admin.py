from django.contrib import admin
from apps.teacherform.models import (
    TeacherForm,
    ExtractedImage,
    T3AIResponse,
    UserFeedback,
)

admin.site.register(TeacherForm)
admin.site.register(ExtractedImage)
admin.site.register(T3AIResponse)
admin.site.register(UserFeedback)
