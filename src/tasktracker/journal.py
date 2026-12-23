"""Журнал работы утилиты."""

import sys
from datetime import datetime
from pathlib import Path


def write_log(path: Path, message: str, level: str = "INFO") -> None:
    """Дописывает в журнал строку с меткой времени и уровнем."""
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = " ".join(message.splitlines())
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8", errors="replace") as file:
            file.write(f"[{stamp}] [{level}] {line}\n")
    except OSError as error:
        print(f"Предупреждение: журнал недоступен: {error}", file=sys.stderr)
