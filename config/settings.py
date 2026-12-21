from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace

import environ
import os

from .admin.UNFOLD import UNFOLD

# ============================================================
# Base configuration
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env()
environ.Env.read_env(BASE_DIR / ".env")

# Environment
ENV = env("ENV", default="development").lower()

# Secret key
SECRET_KEY = env("SECRET_KEY")

# Debug
DEBUG = env.bool("DEBUG", default=False)

if ENV == "production":
    DEBUG = False

# Allowed hosts
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=[])

# URL configuration
ROOT_URLCONF = "config.urls"

# WSGI / ASGI
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

# Default primary key
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Language / Time zone
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Dhaka"

USE_I18N = True
USE_TZ = True

# Custom user model
AUTH_USER_MODEL = "accounts.User"

# ============================================================
# Installed apps
# ============================================================

INSTALLED_APPS = [
    "unfold",

    # Django apps
    "accounts.apps.AccountsConfig",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party apps
    "rest_framework",
    "rest_framework_simplejwt.token_blacklist",
    "corsheaders",
    "django_filters",

    # Keep django-cleanup last
    "django_cleanup.apps.CleanupConfig",
]

# ============================================================
# Unfold admin configuration
# ============================================================

UNFOLD = UNFOLD

# ============================================================
# Templates
# ============================================================

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# ============================================================
# Database
# ============================================================

DATABASES = {
    "default": env.db(),
}

# ============================================================
# Cache (Redis)
# ============================================================

CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": env.str(
            "REDIS_CACHE_URL",
            default="redis://127.0.0.1:6379/1",
        ),
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        },
    },
}

# ============================================================
# Celery
# ============================================================

# Redis database 0 is used as the Celery message broker.
CELERY_BROKER_URL = env.str(
    "CELERY_BROKER_URL",
    default="redis://localhost:6379/0",
)

# Celery Beat schedule
#
# Register periodic tasks here when needed.
#
# Example:
#
# from celery.schedules import crontab
#
# CELERY_BEAT_SCHEDULE = {
#     "example-periodic-task": {
#         "task": "your_app.tasks.example_task",
#         "schedule": crontab(hour=3, minute=0),
#     },
# }
CELERY_BEAT_SCHEDULE = {}

# ============================================================
# Clerk
# ============================================================

CLERK_SECRET_KEY = env.str("CLERK_SECRET_KEY", default="")
CLERK_AUTHORIZED_PARTIES = env.list("CLERK_AUTHORIZED_PARTIES", default=[])

# ============================================================
# CORS / CSRF
# ============================================================

CORS_ALLOWED_ORIGINS = env.list(
    "CORS_ALLOWED_ORIGINS",
    default=[],
)

CORS_ALLOW_CREDENTIALS = env.bool(
    "CORS_ALLOW_CREDENTIALS",
    default=True,
)

CSRF_TRUSTED_ORIGINS = env.list(
    "CSRF_TRUSTED_ORIGINS",
    default=[],
)

# ============================================================
# Sessions / JWT
# ============================================================

SESSION_POLICY = SimpleNamespace(
    ABSOLUTE_LIFETIME=timedelta(
        days=env.int("ABSOLUTE_SESSION_LIFETIME_DAYS", default=30),
    ),
)

SIMPLE_JWT = {
    # Token lifetimes
    "ACCESS_TOKEN_LIFETIME": timedelta(
        minutes=env.int("ACCESS_TOKEN_LIFETIME_MINUTES", default=15),
    ),
    "REFRESH_TOKEN_LIFETIME": timedelta(
        days=env.int("REFRESH_TOKEN_LIFETIME_DAYS", default=7),
    ),

    # Refresh-token security
    "ROTATE_REFRESH_TOKENS": env.bool(
        "ROTATE_REFRESH_TOKENS",
        default=True,
    ),
    "BLACKLIST_AFTER_ROTATION": env.bool(
        "BLACKLIST_AFTER_ROTATION",
        default=True,
    ),

    # Password-change revocation
    "CHECK_REVOKE_TOKEN": env.bool(
        "CHECK_REVOKE_TOKEN",
        default=True,
    ),

    # JWT signing key
    "SIGNING_KEY": env("JWT_SIGNING_KEY"),

    # Authorization header
    "AUTH_HEADER_TYPES": (
        env.str("AUTH_HEADER_TYPES", default="Bearer"),
    ),
}

# ============================================================
# Logging
# ============================================================

# Create logs directory if it doesn't exist
os.makedirs(BASE_DIR / "logs", exist_ok=True)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,

    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
        },
        "file": {
            "class": "logging.FileHandler",
            "filename": BASE_DIR / "logs/app.log",
        },
    },

    "root": {
        "handlers": ["console", "file"],
        "level": "ERROR",
    },
}

# ============================================================
# Middleware
# ============================================================

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# ============================================================
# Django REST Framework
# ============================================================

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "accounts.core.jwtService.CustomJWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticated",
    ),
    "DEFAULT_RENDERER_CLASSES": (
        "rest_framework.renderers.JSONRenderer",
    ),

    # Throttling settings
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon": "100/minute",
    },
}

# ============================================================
# Security (production)
# ============================================================

if ENV == "production":
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True

    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True

    CSRF_COOKIE_SECURE = True
    CSRF_COOKIE_HTTPONLY = True

    SECURE_SSL_REDIRECT = True

# ============================================================
# Static & media files
# ============================================================

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"