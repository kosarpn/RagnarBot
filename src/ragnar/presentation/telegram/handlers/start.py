
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router(name="start")


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
        "سلام! \n\n"
        "به Ragnar خوش اومدی.\n"
        "دستیار هوشمند برنامه‌ریزی و پیگیری مطالعه."
    )
