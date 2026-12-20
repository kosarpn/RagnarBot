from unittest.mock import AsyncMock, MagicMock

import pytest


@pytest.fixture
def fake_message():
    message = MagicMock()
    message.answer = AsyncMock()
    return message