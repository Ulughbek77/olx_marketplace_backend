from __future__ import annotations

from django.db import models
from django.utils.text import slugify

from apps.common.mixins import TimestampMixin


def category_icon_upload_path(instance: "Category", filename: str) -> str:
    return f"categories/{instance.id}/icons/{filename}"


class Category(TimestampMixin):
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        related_name="children",
        null=True,
        blank=True,
    )
    icon = models.ImageField(
        upload_to=category_icon_upload_path,
        null=True,
        blank=True,
    )
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    order_num = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ("order_num", "name")

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs) -> None:
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

