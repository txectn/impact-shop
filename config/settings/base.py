from pathlib import Path

import environ

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Environment variables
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

# WSGI application
WSGI_APPLICATION = "config.wsgi.application"

# ASGI application
ASGI_APPLICATION = "config.asgi.application"

# Templates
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

# Default primary key
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Language
LANGUAGE_CODE = "en-us"

# Time zone
TIME_ZONE = "Asia/Dhaka"

# Internationalization
USE_I18N = True

# Time zone support
USE_TZ = True

# Custom user model
AUTH_USER_MODEL = "accounts.User"

