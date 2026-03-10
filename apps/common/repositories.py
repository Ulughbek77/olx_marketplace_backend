"""
Base repository abstractions used across the project.
"""

from typing import Any, Iterable, Optional, Type

from django.db import models


class BaseRepository:
    """
    Simple repository wrapper around a Django model.
    Domain-specific repositories should subclass this.
    """

    def __init__(self, model: Type[models.Model]) -> None:
        self.model = model

    def get(self, *args, **kwargs) -> models.Model:
        return self.model.objects.get(*args, **kwargs)

    def filter(self, *args, **kwargs) -> models.QuerySet:
        return self.model.objects.filter(*args, **kwargs)

    def create(self, **kwargs) -> models.Model:
        return self.model.objects.create(**kwargs)

    def update(self, instance: models.Model, **kwargs) -> models.Model:
        for field, value in kwargs.items():
            setattr(instance, field, value)
        instance.save(update_fields=list(kwargs.keys()))
        return instance

    def delete(self, instance: models.Model) -> None:
        instance.delete()

    def bulk_create(self, objs: Iterable[models.Model]) -> list[models.Model]:
        return self.model.objects.bulk_create(objs)

    def first(self, *args, **kwargs) -> Optional[models.Model]:
        return self.model.objects.filter(*args, **kwargs).first()

