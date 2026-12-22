"""Django settings for the DRF booking backend (twelve-factor env configuration)."""

from __future__ import annotations

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
APP_ENV = os.environ.get("APP_ENV", "local").lower()

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "local-dev-only-not-for-production")
if APP_ENV == "production" and SECRET_KEY == "local-dev-only-not-for-production":
    raise RuntimeError("DJANGO_SECRET_KEY must be set when APP_ENV=production.")

DEBUG = APP_ENV != "production" and os.environ.get("DJANGO_DEBUG", "1") == "1"
ALLOWED_HOSTS = [h.strip() for h in os.environ.get("DJANGO_ALLOWED_HOSTS", "127.0.0.1,localhost").split(",") if h.strip()]

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.auth",
    "rest_framework",
    "bookings",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "booking_drf.urls"
WSGI_APPLICATION = "booking_drf.wsgi.application"
USE_TZ = True
TIME_ZONE = "UTC"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

if os.environ.get("POSTGRES_DB"):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.environ["POSTGRES_DB"],
            "USER": os.environ.get("POSTGRES_USER", "booking"),
            "PASSWORD": os.environ.get("POSTGRES_PASSWORD", "booking"),
            "HOST": os.environ.get("POSTGRES_HOST", "127.0.0.1"),
            "PORT": os.environ.get("POSTGRES_PORT", "5432"),
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": os.environ.get("DRF_BOOKING_DB", str(BASE_DIR / "booking_drf.sqlite3")),
        }
    }

REST_FRAMEWORK = {
    "EXCEPTION_HANDLER": "bookings.exceptions.contract_exception_handler",
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "UNAUTHENTICATED_USER": None,
}
