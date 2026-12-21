from .base import env

CLERK_SECRET_KEY = env.str("CLERK_SECRET_KEY", default="")
CLERK_AUTHORIZED_PARTIES = env.list("CLERK_AUTHORIZED_PARTIES", default=[])
