from ragnar.core.config import Settings


def test_settings_load_without_env_file():
    settings = Settings(
        _env_file=None,
        BOT_TOKEN="test-token",
        POSTGRES_PASSWORD="test-password",
    )

    assert settings.environment == "development"
    assert settings.db_host == "127.0.0.1"
    assert settings.bot_token.get_secret_value() == "test-token"
    assert settings.db_password.get_secret_value() == "test-password"