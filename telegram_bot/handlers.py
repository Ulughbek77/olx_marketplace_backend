from __future__ import annotations

from typing import Dict, Optional

from telegram import Update, User as TgUser
from telegram.ext import ContextTypes

from telegram_bot.api_client import BackendAPIError, get_profile, telegram_login

# In-memory token storage: telegram_id -> {"access": str, "refresh": str}
TOKENS: Dict[int, Dict[str, str]] = {}


def _get_photo_url(user: TgUser) -> Optional[str]:
    # To keep it simple and avoid additional API calls, we skip fetching real photo URL.
    # If needed, this can be implemented via get_user_profile_photos + file API.
    return None


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_user is None:
        return

    tg_user = update.effective_user
    photo_url = _get_photo_url(tg_user)

    try:
        result = await telegram_login(
            telegram_id=tg_user.id,
            username=tg_user.username,
            first_name=tg_user.first_name,
            last_name=tg_user.last_name,
            photo_url=photo_url,
        )
    except BackendAPIError as exc:
        await update.message.reply_text(
            "Kechirasiz, server bilan bog‘lanib bo‘lmadi. "
            "Iltimos birozdan so‘ng qayta urinib ko‘ring.\n\n"
            f"Texnik ma'lumot: {exc}"
        )
        return

    TOKENS[tg_user.id] = {
        "access": result["access"],
        "refresh": result["refresh"],
    }

    user = result.get("user", {})
    full_name = f'{user.get("first_name", "")} {user.get("last_name", "")}'.strip()
    role = user.get("role", "customer")

    await update.message.reply_text(
        "Marketplace botiga xush kelibsiz!\n\n"
        f"Siz muvaffaqiyatli tizimga kirdingiz.\n"
        f"Foydalanuvchi: {full_name or tg_user.full_name}\n"
        f"Rol: {role}\n\n"
        "Yordam uchun /help buyrug‘idan foydalaning."
    )


async def token_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_user is None:
        return
    tg_id = update.effective_user.id
    tokens = TOKENS.get(tg_id)

    if not tokens:
        await update.message.reply_text(
            "Siz hali tizimga kirmagansiz. Avval /start buyrug‘ini yuboring."
        )
        return

    await update.message.reply_text(
        "Sizning access tokeningiz (backend API uchun):\n"
        f"`{tokens['access']}`",
        parse_mode="Markdown",
    )


async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_user is None:
        return
    tg_id = update.effective_user.id
    tokens = TOKENS.get(tg_id)

    if not tokens:
        await update.message.reply_text(
            "Siz hali tizimga kirmagansiz. Avval /start buyrug‘ini yuboring."
        )
        return

    try:
        profile_data = await get_profile(tokens["access"])
    except BackendAPIError as exc:
        await update.message.reply_text(
            "Profil ma'lumotlarini olishda xatolik yuz berdi.\n"
            "Iltimos birozdan so‘ng qayta urinib ko‘ring.\n\n"
            f"Texnik ma'lumot: {exc}"
        )
        return

    full_name = f'{profile_data.get("first_name", "")} {profile_data.get("last_name", "")}'.strip()
    role = profile_data.get("role", "customer")
    phone = profile_data.get("phone_number") or "kiritilmagan"

    await update.message.reply_text(
        "Sizning profilingiz:\n"
        f"Ism: {full_name}\n"
        f"Rol: {role}\n"
        f"Telefon: {phone}"
    )


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Mavjud buyruqlar:\n"
        "/start - Tizimga kirish (Telegram orqali autentifikatsiya)\n"
        "/token - Hozirgi access tokeningizni ko‘rish\n"
        "/profile - Profil ma'lumotlaringizni ko‘rish\n"
        "/help - Ushbu yordam oynasini ko‘rsatish"
    )

