from .base import env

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
#         # Full Python import path of the Celery task.
#         "task": "your_app.tasks.example_task",
#
#         # Run every day at 3:00 AM.
#         "schedule": crontab(
#             hour=3,
#             minute=0,
#         ),
#     },
# }

CELERY_BEAT_SCHEDULE = {}
