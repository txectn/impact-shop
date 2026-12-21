import os

from .base import BASE_DIR

# Create logs directory if it doesn't exist
os.makedirs(BASE_DIR / "logs", exist_ok=True)

# Logging configuration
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
