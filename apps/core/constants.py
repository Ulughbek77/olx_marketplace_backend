from django.db import models


class UserRole(models.TextChoices):
    CUSTOMER = "customer", "Customer"
    SELLER = "seller", "Seller"


class ProductStatus(models.TextChoices):
    MODERATION = "moderation", "Moderation"
    ACTIVE = "active", "Active"
    REJECTED = "rejected", "Rejected"
    SOLD = "sold", "Sold"
    ARCHIVED = "archived", "Archived"


class ProductCondition(models.TextChoices):
    NEW = "new", "New"
    USED = "used", "Used"


class PriceType(models.TextChoices):
    FIXED = "fixed", "Fixed"
    NEGOTIABLE = "negotiable", "Negotiable"


class OrderStatus(models.TextChoices):
    WAITING = "waiting", "Waiting"
    AGREED = "agreed", "Agreed"
    PURCHASED = "purchased", "Purchased"
    CANCELLED = "cancelled", "Cancelled"

