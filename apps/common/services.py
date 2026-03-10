"""
Shared service-layer utilities and base classes.

Concrete domain services (authentication, products, orders, etc.)
will live inside their respective apps and can optionally inherit
from these base classes.
"""

from dataclasses import dataclass
from typing import Protocol


class RepositoryProtocol(Protocol):
    """Minimal protocol for repositories used by services."""

    def get(self, *args, **kwargs):
        ...

    def filter(self, *args, **kwargs):
        ...

    def create(self, **kwargs):
        ...


@dataclass
class ServiceResult:
    success: bool
    data: object | None = None
    error: str | None = None


class BaseService:
    """Base class for application services."""

    @staticmethod
    def ok(data: object | None = None) -> ServiceResult:
        return ServiceResult(success=True, data=data)

    @staticmethod
    def fail(error: str) -> ServiceResult:
        return ServiceResult(success=False, error=error)

