from __future__ import annotations

import importlib
import keyword
import os
import shutil
import tempfile
from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.core.management.commands.startapp import Command as DjangoStartAppCommand


class Command(BaseCommand):
    """Django custom management command to scaffold and register a new app.

    This module provides the `Command` management command, designed to automate
    the repetitive setup tasks when creating a new application within the
    `apps/` directory of a Django project.

    Key Features & Workflow:
        1. Validation: Ensures the provided app name is non-empty, follows valid
           Python module identifier naming rules, and is not a reserved keyword.
        2. Path Resolution: Dynamically locates the active `settings.py` via Django's
           `SETTINGS_MODULE` and resolves the backend root directory.
        3. Directory Scaffolding: Creates the `apps/` package and the target
           app directory (`apps/<app_name>/`) if they do not exist, ensuring
           proper `__init__.py` initialization.
        4. Django Scaffolding: Invokes Django's native `startapp` command programmatically
           with suppressed verbose output.
        5. Cleanup: Automatically deletes unwanted default template files (`tests.py`
           and `views.py`) to maintain a clean project structure.
        6. Configuration Generation: Generates a custom `apps.py` containing a properly
           formatted PascalCase `AppConfig` class (e.g., `payment_service` -> `PaymentServiceConfig`).
        7. Automatic Registration: Parses `settings.py`, locates the `# Development Apps`
           marker comment, and inserts the new app configuration entry at the end of the
           development apps block using an atomic file write (`tempfile` + `os.replace`).
        8. Transactional Safety & Rollback: Implements comprehensive exception handling
           and cleanup mechanisms to safely rollback created directories/files if any
           step of the scaffolding or registration fails.

    Usage Example:
        python manage.py createapp payments
    """

    help = (
        "Creates a Django app inside the apps package, configures apps.py, "
        "removes unwanted default files, and registers the app in INSTALLED_APPS."
    )

    development_apps_marker = "# Development Apps"

    def add_arguments(self, parser):
        parser.add_argument("app_name", type=str, help="Name of the Django app to create.")

    def handle(self, *args, **options):
        app_name = options["app_name"].strip()

        self.validate_app_name(app_name)

        backend_dir = Path(settings.BASE_DIR).resolve()
        apps_dir = backend_dir / "apps"
        app_dir = apps_dir / app_name
        settings_path = self.get_settings_path()

        class_name = self.get_config_class_name(app_name)
        app_config = f"apps.{app_name}.apps.{class_name}"

        self.validate_preconditions(
            app_name=app_name,
            app_dir=app_dir,
            settings_path=settings_path,
            app_config=app_config,
        )

        apps_dir_created = False
        apps_init_created = False
        app_created = False

        try:
            if not apps_dir.exists():
                apps_dir.mkdir(parents=True)
                apps_dir_created = True

            apps_init_path = apps_dir / "__init__.py"

            if not apps_init_path.exists():
                apps_init_path.touch()
                apps_init_created = True

            app_dir.mkdir()
            app_created = True

            self.generate_django_app(app_name=app_name, app_dir=app_dir)

            self.remove_unwanted_files(app_dir)

            self.write_app_config(app_name=app_name, app_dir=app_dir, class_name=class_name)

            self.register_app(settings_path=settings_path, app_config=app_config)

        except Exception as exc:
            self.rollback(
                app_dir=app_dir,
                apps_dir=apps_dir,
                app_created=app_created,
                apps_init_created=apps_init_created,
                apps_dir_created=apps_dir_created,
            )

            if isinstance(exc, CommandError):
                raise

            raise CommandError(f"Failed to create app '{app_name}': {exc}") from exc

        self.stdout.write(self.style.SUCCESS(f"App '{app_name}' successfully created and configured."))
        self.stdout.write(
            self.style.SUCCESS(
                f"App '{app_name}' registered in settings.py " f"under '{self.development_apps_marker}'."
            )
        )

    def validate_app_name(self, app_name: str) -> None:
        if not app_name:
            raise CommandError("App name is required.")

        if not app_name.isidentifier():
            raise CommandError(f"'{app_name}' is not a valid Python module name.")

        if keyword.iskeyword(app_name):
            raise CommandError(f"'{app_name}' is a reserved Python keyword.")

    def get_settings_path(self) -> Path:
        settings_module_name = settings.SETTINGS_MODULE

        if not settings_module_name:
            raise CommandError("DJANGO_SETTINGS_MODULE is not configured.")

        try:
            settings_module = importlib.import_module(settings_module_name)
        except ImportError as exc:
            raise CommandError(f"Could not import settings module '{settings_module_name}'.") from exc

        module_file = getattr(settings_module, "__file__", None)

        if not module_file:
            raise CommandError(f"Could not determine the path of '{settings_module_name}'.")

        settings_path = Path(module_file).resolve()

        if settings_path.suffix == ".pyc":
            settings_path = settings_path.with_suffix(".py")

        if not settings_path.is_file():
            raise CommandError(f"Settings file not found at '{settings_path}'.")

        return settings_path

    def get_config_class_name(self, app_name: str) -> str:
        pascal_case_name = "".join(part[:1].upper() + part[1:] for part in app_name.split("_") if part)

        if not pascal_case_name:
            raise CommandError(f"Could not generate an AppConfig class for '{app_name}'.")

        return f"{pascal_case_name}Config"

    def validate_preconditions(self, *, app_name: str, app_dir: Path, settings_path: Path, app_config: str) -> None:
        if app_dir.exists():
            raise CommandError(f"App '{app_name}' already exists at '{app_dir}'.")

        settings_content = settings_path.read_text(encoding="utf-8")

        if self.development_apps_marker not in settings_content:
            raise CommandError(f"Marker '{self.development_apps_marker}' was not found " f"in '{settings_path}'.")

        if self.is_app_registered(settings_content, app_config):
            raise CommandError(f"App '{app_config}' is already registered in settings.py.")

    def generate_django_app(self, *, app_name: str, app_dir: Path) -> None:
        try:
            call_command(DjangoStartAppCommand(), app_name, str(app_dir), verbosity=0)
        except Exception as exc:
            raise CommandError(f"Django could not generate app '{app_name}': {exc}") from exc

    def remove_unwanted_files(self, app_dir: Path) -> None:
        unwanted_files = (app_dir / "tests.py", app_dir / "views.py")

        for file_path in unwanted_files:
            file_path.unlink(missing_ok=True)

    def write_app_config(self, *, app_name: str, app_dir: Path, class_name: str) -> None:
        apps_file = app_dir / "apps.py"

        content = (
            "from django.apps import AppConfig\n"
            "\n"
            "\n"
            f"class {class_name}(AppConfig):\n"
            "    default_auto_field = 'django.db.models.BigAutoField'\n"
            f"    name = 'apps.{app_name}'\n"
        )

        apps_file.write_text(content, encoding="utf-8")

    def register_app(self, *, settings_path: Path, app_config: str) -> None:
        original_content = settings_path.read_text(encoding="utf-8")

        if self.is_app_registered(original_content, app_config):
            raise CommandError(f"App '{app_config}' is already registered in settings.py.")

        lines = original_content.splitlines(keepends=True)
        marker_index = self.find_marker_index(lines)
        insert_index = self.find_insertion_index(lines, marker_index)

        newline = self.detect_newline(original_content)
        app_entry = f"    {app_config!r},{newline}"

        lines.insert(insert_index, app_entry)
        updated_content = "".join(lines)

        self.atomic_write(file_path=settings_path, content=updated_content)

    def find_marker_index(self, lines: list[str]) -> int:
        for index, line in enumerate(lines):
            if self.development_apps_marker in line:
                return index

        raise CommandError(f"Marker '{self.development_apps_marker}' was not found.")

    def find_insertion_index(self, lines: list[str], marker_index: int) -> int:
        for index in range(marker_index + 1, len(lines)):
            stripped_line = lines[index].strip()

            if not stripped_line or stripped_line.startswith("#"):
                return index

            if stripped_line == "]":
                return index

        raise CommandError("Could not determine where the Development Apps block ends.")

    def is_app_registered(self, settings_content: str, app_config: str) -> bool:
        possible_entries = (
            f"'{app_config}'",
            f'"{app_config}"',
        )

        return any(entry in settings_content for entry in possible_entries)

    def detect_newline(self, content: str) -> str:
        if "\r\n" in content:
            return "\r\n"

        return "\n"

    def atomic_write(self, *, file_path: Path, content: str) -> None:
        temporary_path: Path | None = None

        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                newline="",
                dir=file_path.parent,
                prefix=f".{file_path.name}.",
                suffix=".tmp",
                delete=False,
            ) as temporary_file:
                temporary_file.write(content)
                temporary_file.flush()
                os.fsync(temporary_file.fileno())
                temporary_path = Path(temporary_file.name)

            try:
                file_mode = file_path.stat().st_mode
                os.chmod(temporary_path, file_mode)
            except OSError:
                pass

            os.replace(temporary_path, file_path)

        except OSError as exc:
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)

            raise CommandError(f"Could not update '{file_path}' atomically: {exc}") from exc

    def rollback(
        self,
        *,
        app_dir: Path,
        apps_dir: Path,
        app_created: bool,
        apps_init_created: bool,
        apps_dir_created: bool,
    ) -> None:
        if app_created and app_dir.exists():
            shutil.rmtree(app_dir, ignore_errors=True)

        apps_init_path = apps_dir / "__init__.py"

        if apps_init_created:
            apps_init_path.unlink(missing_ok=True)

        if apps_dir_created and apps_dir.exists():
            try:
                apps_dir.rmdir()
            except OSError:
                pass
