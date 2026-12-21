from ..admin.UNFOLD import UNFOLD

# Installed apps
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

# Unfold admin configuration
UNFOLD = UNFOLD
