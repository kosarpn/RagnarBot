from aiogram import Dispatcher

from ragnar.bootstrap import create_dispatcher


def test_create_dispatcher():
    dispatcher = create_dispatcher()

    assert isinstance(dispatcher, Dispatcher)