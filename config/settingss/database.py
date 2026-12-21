from .base import env

# Database
DATABASES = {
    "default": env.db(),
}
