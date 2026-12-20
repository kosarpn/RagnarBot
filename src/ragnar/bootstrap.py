from aiogram import Bot, Dispatcher

from ragnar.core.config import get_settings
from ragnar.presentation.telegram.routers import main_router


def create_bot() -> Bot:
    settings = get_settings()
    return Bot(token=settings.bot_token.get_secret_value())


def create_dispatcher() -> Dispatcher:
    dispatcher = Dispatcher()
    dispatcher.include_router(main_router)
    return dispatcher