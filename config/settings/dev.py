from .base import *  # noqa

DEBUG = True

ALLOWED_HOSTS = ["*"]

# For local development we use SQLite to avoid PostgreSQL setup issues.
# Production still uses PostgreSQL via config.settings.prod.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


