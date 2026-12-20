
import asyncio
import logging

from ragnar.bootstrap import create_bot, create_dispatcher
from ragnar.core.logging import configure_logging
from ragnar.infrastructure.database.session import close_database


async def main() -> None:
    configure_logging()

    logger = logging.getLogger(__name__)

    bot = create_bot()
    dispatcher = create_dispatcher()

    try:
        logger.info("Starting RagnarBot...")
        await dispatcher.start_polling(bot)
    finally:
        await bot.session.close()
        await close_database()
        logger.info("RagnarBot stopped.")


if __name__ == "__main__":
    asyncio.run(main())
