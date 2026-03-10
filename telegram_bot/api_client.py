from __future__ import annotations

from typing import Any, Dict, Optional

import httpx

from telegram_bot.config import settings


class BackendAPIError(Exception):
    """Raised when the Django backend cannot be reached or returns an error."""


def _get_client() -> httpx.AsyncClient:
    """
    Return a configured AsyncClient instance.

    This is a regular function so it can be used directly in
    `async with _get_client() as client:`.
    """
    return httpx.AsyncClient(base_url=settings.backend_url, timeout=10.0)


async def telegram_login(
    telegram_id: int,
    username: Optional[str],
    first_name: Optional[str],
    last_name: Optional[str],
    photo_url: Optional[str],
) -> Dict[str, Any]:
    """
    Call the Django backend Telegram login endpoint.
    Returns a dict with keys: access, refresh, user.
    """
    payload = {
        "telegram_id": str(telegram_id),
        "username": username or "",
        "first_name": first_name or "",
        "last_name": last_name or "",
        "photo_url": photo_url or "",
    }

    async with _get_client() as client:
        try:
            response = await client.post("/api/v1/auth/telegram-login/", json=payload)
        except httpx.RequestError as exc:
            raise BackendAPIError(f"Backend is not reachable: {exc}") from exc

    if response.status_code != 200:
        raise BackendAPIError(
            f"Backend responded with {response.status_code}: {response.text}"
        )

    return response.json()


async def get_profile(access_token: str) -> Dict[str, Any]:
    """
    Call the Django backend to fetch the current user's profile.
    """
    headers = {"Authorization": f"Bearer {access_token}"}

    async with _get_client() as client:
        try:
            response = await client.get("/api/v1/users/me/", headers=headers)
        except httpx.RequestError as exc:
            raise BackendAPIError(f"Backend is not reachable: {exc}") from exc

    if response.status_code != 200:
        raise BackendAPIError(
            f"Backend responded with {response.status_code}: {response.text}"
        )

    return response.json()

