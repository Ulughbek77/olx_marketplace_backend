from __future__ import annotations

from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from apps.favorites.models import Favorite
from apps.products.models import Product


@receiver(post_save, sender=Favorite)
def increment_favorite_count(sender, instance: Favorite, created: bool, **kwargs):
    if created:
        Product.objects.filter(pk=instance.product_id).update(
            favorite_count=models.F("favorite_count") + 1  # type: ignore[name-defined]
        )


@receiver(post_delete, sender=Favorite)
def decrement_favorite_count(sender, instance: Favorite, **kwargs):
    Product.objects.filter(pk=instance.product_id).update(
        favorite_count=models.F("favorite_count") - 1  # type: ignore[name-defined]
    )

