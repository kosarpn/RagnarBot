import pytest

from ragnar.presentation.telegram.handlers.start import start_handler


@pytest.mark.asyncio
async def test_start_handler(fake_message):
    await start_handler(fake_message)

    fake_message.answer.assert_awaited_once()

    response = fake_message.answer.await_args.args[0]

    assert "به Ragnar خوش اومدی" in response
    