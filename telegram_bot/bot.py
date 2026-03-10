from __future__ import annotations

from telegram.ext import Application, CommandHandler

from telegram_bot.config import settings
from telegram_bot.handlers import help_cmd, profile, start, token_cmd


def main() -> None:
    if not settings.bot_token:
        raise RuntimeError(
            "BOT_TOKEN environment variable is not set. "
            "Set BOT_TOKEN before running the bot."
        )

    application = (
        Application.builder()
        .token(settings.bot_token)
        .concurrent_updates(True)
        .build()
    )

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("token", token_cmd))
    application.add_handler(CommandHandler("profile", profile))
    application.add_handler(CommandHandler("help", help_cmd))

    application.run_polling()


if __name__ == "__main__":
    main()

