"""Settings for local development environment with enabled debugging tools."""

from config.settings.base import *  # noqa: F403

DEBUG = True

# https://docs.djangoproject.com/en/dev/ref/settings/#allowed-hosts
ALLOWED_HOSTS = ["*"]

if USE_DOCKER:  # noqa: F405
    ALLOWED_HOSTS += ["0.0.0.0"]  # nosec B104


# CACHES
# ------------------------------------------------------------------------------
# https://docs.djangoproject.com/en/dev/ref/settings/#caches
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379",
    }
}


# https://django-debug-toolbar.readthedocs.io/en/latest/installation.html#internal-ips

if USE_DOCKER:  # noqa: F405
    import socket

    hostname, _, ips = socket.gethostbyname_ex(socket.gethostname())
    INTERNAL_IPS = [ip[: ip.rfind(".")] + ".1" for ip in ips]
    INTERNAL_IPS += ["127.0.0.1", "10.0.2.2"]
else:
    INTERNAL_IPS = ["127.0.0.1", "localhost"]

# EMAIL
# ---------------------------------------------------------------------
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# https://docs.djangoproject.com/en/dev/ref/settings/#default-from-email
DEFAULT_FROM_EMAIL = "Spark <info@spark.com>"
# https://docs.djangoproject.com/en/dev/ref/settings/#server-email
SERVER_EMAIL = "Spark <info@spark.com>"

# Ngrok
NGROK_URL = env("DJANGO_NGROK_URL", default=None)  # noqa: F405

# LOGGING["handlers"]["console"]["formatter"] = "json"  # noqa: F405
