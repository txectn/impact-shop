from datetime import timedelta
from types import SimpleNamespace

import environ

env = environ.Env()

SESSION_POLICY = SimpleNamespace(
    ABSOLUTE_LIFETIME=timedelta(
        days=env.int("ABSOLUTE_SESSION_LIFETIME_DAYS", default=30),
    ),
)

# JWT configuration
SIMPLE_JWT = {
    # Token lifetimes
    "ACCESS_TOKEN_LIFETIME": timedelta(
        minutes=env.int(
            "ACCESS_TOKEN_LIFETIME_MINUTES",
            default=15,
        ),
    ),

    "REFRESH_TOKEN_LIFETIME": timedelta(
        days=env.int(
            "REFRESH_TOKEN_LIFETIME_DAYS",
            default=7,
        ),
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
        env.str(
            "AUTH_HEADER_TYPES",
            default="Bearer",
        ),
    ),
}
