from __future__ import annotations

from django.utils import timezone

from config.celery_app import app
from apps.core.constants import ProductStatus
from apps.products.models import Product


@app.task
def expire_products() -> int:
    """
    Archive products whose expires_at has passed.
    Returns the number of products updated.
    """
    now = timezone.now()
    updated = (
        Product.objects.filter(
            status=ProductStatus.ACTIVE,
            expires_at__lte=now,
        ).update(status=ProductStatus.ARCHIVED)
    )
    return updated

