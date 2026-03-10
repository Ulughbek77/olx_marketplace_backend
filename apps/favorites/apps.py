from django.apps import AppConfig


class FavoritesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.favorites"

    def ready(self) -> None:
        from . import signals  # noqa: F401


