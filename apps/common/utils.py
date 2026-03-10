"""
Common utilities shared across apps.
"""

from __future__ import annotations

from typing import Any


def safe_int(value: Any, default: int | None = None) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default

