"""
URL configuration for bakuid project.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

urlpatterns = [
    # Api Endpoints
    path(
        "api/",
        include(
            [
                path("teacher/", include("apps.teacherform.urls")),
                path("videogenerator/", include("apps.videogenerator.urls")),
            ]
        ),
    ),
    # Health check endpoint
    path("ht/", include("health_check.urls")),
    # DRF Spectacular (API schema)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    # DRF Spectacular UIs:
    path(
        "api/schema/swagger-ui/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/schema/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
    path(settings.ADMIN_URL, admin.site.urls),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL, document_root=settings.MEDIA_ROOT
    )
