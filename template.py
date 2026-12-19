import os
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s]: %(message)s"
)

PROJECT_NAME = "ragnar"

list_of_files = [
    "src/ragnar/__init__.py",
    "src/ragnar/main.py",
    "src/ragnar/bootstrap.py",

    "src/ragnar/core/__init__.py",
    "src/ragnar/core/config.py",
    "src/ragnar/core/logging.py",
    "src/ragnar/core/exceptions.py",
    "src/ragnar/core/security.py",

    "src/ragnar/domain/__init__.py",
    "src/ragnar/domain/shared/__init__.py",

    "src/ragnar/domain/players/__init__.py",
    "src/ragnar/domain/players/entities.py",
    "src/ragnar/domain/players/value_objects.py",
    "src/ragnar/domain/players/events.py",
    "src/ragnar/domain/players/repositories.py",

    "src/ragnar/domain/battles/__init__.py",
    "src/ragnar/domain/battles/entities.py",
    "src/ragnar/domain/battles/rules.py",
    "src/ragnar/domain/battles/events.py",
    "src/ragnar/domain/battles/repositories.py",

    "src/ragnar/domain/economy/__init__.py",
    "src/ragnar/domain/progression/__init__.py",
    "src/ragnar/domain/leagues/__init__.py",

    "src/ragnar/application/__init__.py",
    "src/ragnar/application/players/__init__.py",
    "src/ragnar/application/players/register_player.py",
    "src/ragnar/application/players/get_profile.py",

    "src/ragnar/application/battles/__init__.py",
    "src/ragnar/application/battles/challenge_player.py",
    "src/ragnar/application/battles/accept_challenge.py",
    "src/ragnar/application/battles/resolve_battle.py",

    "src/ragnar/application/economy/__init__.py",
    "src/ragnar/application/common/__init__.py",
    "src/ragnar/application/common/unit_of_work.py",

    "src/ragnar/infrastructure/__init__.py",
    "src/ragnar/infrastructure/database/__init__.py",
    "src/ragnar/infrastructure/database/models.py",
    "src/ragnar/infrastructure/database/session.py",
    "src/ragnar/infrastructure/database/repositories/__init__.py",
    "src/ragnar/infrastructure/cache/__init__.py",
    "src/ragnar/infrastructure/external/__init__.py",

    "src/ragnar/presentation/__init__.py",
    "src/ragnar/presentation/telegram/__init__.py",
    "src/ragnar/presentation/telegram/routers/__init__.py",
    "src/ragnar/presentation/telegram/routers/start.py",
    "src/ragnar/presentation/telegram/routers/profile.py",
    "src/ragnar/presentation/telegram/routers/battle.py",
    "src/ragnar/presentation/telegram/routers/leaderboard.py",
    "src/ragnar/presentation/telegram/middlewares/__init__.py",
    "src/ragnar/presentation/telegram/filters/__init__.py",
    "src/ragnar/presentation/telegram/keyboards/__init__.py",
    "tests/unit/__init__.py",
    "tests/integration/__init__.py",
    "tests/e2e/__init__.py",
    "docs/.gitkeep",
    "scripts/.gitkeep",
    ".env.example",
    "pyproject.toml",
    "Dockerfile",
    "compose.yaml",
]

for filepath in list_of_files:
    filepath = Path(filepath)

    filedir, filename = os.path.split(filepath)

    if filedir:
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file: {filename}")

    if not filepath.exists():
        filepath.touch()
        logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"{filename} already exists")