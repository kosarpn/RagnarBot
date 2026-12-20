
from aiogram import Router

from ragnar.presentation.telegram.handlers.start import router as start_router

main_router = Router(name="main")

main_router.include_router(start_router)

__all__ = ["main_router"]
