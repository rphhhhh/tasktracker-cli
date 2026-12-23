"""Чтение и запись JSON-файлов с задачами."""

import json
from pathlib import Path
from typing import Any

FIELDS = {"title": str, "priority": int, "status": str, "days_left": int}


class StorageError(Exception):
    """Ошибка работы с файлом, несущая код выхода."""

    def __init__(self, message: str, exit_code: int) -> None:
        """Запоминает сообщение и код выхода."""
        super().__init__(message)
        self.exit_code = exit_code


def _validate(data: Any) -> None:
    """Проверяет, что данные — список задач с нужными полями."""
    if not isinstance(data, list):
        raise StorageError("Неверный формат: ожидается список задач", 3)
    for number, task in enumerate(data, start=1):
        if not isinstance(task, dict):
            raise StorageError(
                f"Неверный формат: элемент {number} не является объектом", 3
            )
        for field, kind in FIELDS.items():
            if type(task.get(field)) is not kind:
                raise StorageError(
                    f"Неверный формат: задача {number}, поле '{field}' "
                    f"должно иметь тип {kind.__name__}",
                    3,
                )


def load_data(path: Path) -> tuple[list[dict[str, Any]], int]:
    """Читает задачи из файла.

    Возвращает список задач и число прочитанных символов.
    Пустой файл даёт пустой список и 0 символов.
    """
    try:
        if not path.exists():
            raise StorageError(f"Файл не найден: {path}", 1)
        if not path.is_file():
            raise StorageError(f"Это не файл: {path}", 1)
        text = path.read_text(encoding="utf-8-sig")
    except PermissionError as error:
        raise StorageError(f"Нет прав на чтение: {path}", 1) from error
    except UnicodeDecodeError as error:
        raise StorageError(
            f"Неверный формат: файл не в кодировке UTF-8: {path}", 3
        ) from error
    except OSError as error:
        raise StorageError(
            f"Не удалось прочитать {path}: {error.strerror}", 1
        ) from error

    if not text.strip():
        return [], 0
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, RecursionError) as error:
        raise StorageError(f"Неверный формат JSON в {path}: {error}", 3) \
            from error
    _validate(data)
    return data, len(text)


def save_data(path: Path, data: Any) -> None:
    """Записывает данные в JSON, создавая папки при необходимости."""
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except PermissionError as error:
        raise StorageError(f"Нет прав на запись: {path}", 2) from error
    except OSError as error:
        raise StorageError(
            f"Не удалось записать {path}: {error.strerror}", 2
        ) from error
