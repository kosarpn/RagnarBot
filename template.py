
import logging
import os
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s]: %(message)s",
)

PROJECT_NAME = "ragnar"

list_of_files = [
    # Application entry points
    "src/ragnar/__init__.py",
    "src/ragnar/main.py",
    "src/ragnar/bootstrap.py",

    # Core
    "src/ragnar/core/__init__.py",
    "src/ragnar/core/config.py",
    "src/ragnar/core/logging.py",
    "src/ragnar/core/exceptions.py",
    "src/ragnar/core/security.py",

    # Domain
    "src/ragnar/domain/__init__.py",
    "src/ragnar/domain/shared/__init__.py",

    # Users and roles
    "src/ragnar/domain/users/__init__.py",
    "src/ragnar/domain/users/entities.py",
    "src/ragnar/domain/users/value_objects.py",
    "src/ragnar/domain/users/repositories.py",

    # Advisors
    "src/ragnar/domain/advisors/__init__.py",
    "src/ragnar/domain/advisors/entities.py",
    "src/ragnar/domain/advisors/repositories.py",

    # Students
    "src/ragnar/domain/students/__init__.py",
    "src/ragnar/domain/students/entities.py",
    "src/ragnar/domain/students/repositories.py",

    # Classes and enrollments
    "src/ragnar/domain/classes/__init__.py",
    "src/ragnar/domain/classes/entities.py",
    "src/ragnar/domain/classes/repositories.py",

    # Study planning
    "src/ragnar/domain/planning/__init__.py",
    "src/ragnar/domain/planning/entities.py",
    "src/ragnar/domain/planning/value_objects.py",
    "src/ragnar/domain/planning/repositories.py",

    # Study logs
    "src/ragnar/domain/study_logs/__init__.py",
    "src/ragnar/domain/study_logs/entities.py",
    "src/ragnar/domain/study_logs/repositories.py",

    # Exams
    "src/ragnar/domain/exams/__init__.py",
    "src/ragnar/domain/exams/entities.py",
    "src/ragnar/domain/exams/repositories.py",

    # Application layer
    "src/ragnar/application/__init__.py",
    "src/ragnar/application/common/__init__.py",
    "src/ragnar/application/common/unit_of_work.py",

    "src/ragnar/application/users/__init__.py",
    "src/ragnar/application/advisors/__init__.py",
    "src/ragnar/application/students/__init__.py",
    "src/ragnar/application/classes/__init__.py",
    "src/ragnar/application/planning/__init__.py",
    "src/ragnar/application/study_logs/__init__.py",
    "src/ragnar/application/exams/__init__.py",

    # Infrastructure
    "src/ragnar/infrastructure/__init__.py",
    "src/ragnar/infrastructure/database/__init__.py",
    "src/ragnar/infrastructure/database/models/__init__.py",
    "src/ragnar/infrastructure/database/repositories/__init__.py",
    "src/ragnar/infrastructure/database/session.py",
    "src/ragnar/infrastructure/cache/__init__.py",
    "src/ragnar/infrastructure/external/__init__.py",

    # Telegram presentation
    "src/ragnar/presentation/__init__.py",
    "src/ragnar/presentation/telegram/__init__.py",
    "src/ragnar/presentation/telegram/routers/__init__.py",
    "src/ragnar/presentation/telegram/handlers/__init__.py",
    "src/ragnar/presentation/telegram/keyboards/__init__.py",
    "src/ragnar/presentation/telegram/filters/__init__.py",
    "src/ragnar/presentation/telegram/middlewares/__init__.py",

    # Tests
    "tests/unit/__init__.py",
    "tests/integration/__init__.py",
    "tests/e2e/__init__.py",

    # Project files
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
        logging.info("Creating directory: %s", filedir)

    if not filepath.exists():
        filepath.touch()
        logging.info("Creating file: %s", filepath)
    else:
        logging.info("File already exists: %s", filepath)
