"""CLI-утилита Task Tracker: фильтрация и анализ списка задач."""

import argparse
import contextlib
import functools
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from tasktracker import __version__  # noqa: E402
from tasktracker.analyzers import TaskBoard, compute_stats  # noqa: E402
from tasktracker.decorators import log_calls  # noqa: E402
from tasktracker.factories import (  # noqa: E402
    create_deadline_filter,
    create_priority_filter,
    create_status_filter,
)
from tasktracker.journal import write_log  # noqa: E402
from tasktracker.pipeline import TaskPipeline  # noqa: E402
from tasktracker.storage import (  # noqa: E402
    StorageError,
    load_data,
    save_data,
)

LOG_PATH = ROOT / "data" / "app.log"
DEFAULT_OUTPUT = ROOT / "data" / "output.json"
EXAMPLES = """примеры:
  python main.py -i data/input.json --min-priority 3 -v
  python main.py -i data/input.json --mode analyze --status open
  python main.py -i data/input.json --mode stats --days-left 5
"""


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Фильтрация и анализ задач из JSON-файла.",
        epilog=EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("-i", "--input", type=Path, required=True,
                        help="путь к входному JSON-файлу")
    parser.add_argument("-o", "--output", type=Path, default=DEFAULT_OUTPUT,
                        help="файл результата (по умолчанию data/output.json)")
    parser.add_argument("-m", "--mode", default="process",
                        choices=["process", "analyze", "stats"],
                        help="режим работы (по умолчанию process)")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="подробный вывод каждого шага")
    parser.add_argument("--min-priority", type=int,
                        help="оставить задачи с приоритетом не ниже N")
    parser.add_argument("--status",
                        help="оставить задачи с этим статусом (open, done)")
    parser.add_argument("--days-left", type=int,
                        help="оставить задачи, где до срока не больше N дней")
    return parser.parse_args(argv)


def with_logging(filter_func, verbose: bool):
    """Добавляет к фильтру запись в журнал и подробный вывод."""
    inner = log_calls(filter_func) if verbose else filter_func

    @functools.wraps(filter_func)
    def wrapper(tasks):
        result = inner(tasks)
        write_log(LOG_PATH, f"Фильтр {filter_func.__name__}: "
                            f"осталось задач {len(result)}")
        return result

    return wrapper


def build_filters(args: argparse.Namespace) -> list:
    """Собирает фильтры из фабрик по заданным аргументам."""
    filters = []
    if args.status is not None:
        filters.append(create_status_filter(args.status))
    if args.min_priority is not None:
        filters.append(create_priority_filter(args.min_priority))
    if args.days_left is not None:
        filters.append(create_deadline_filter(args.days_left))
    return [with_logging(item, args.verbose) for item in filters]


def run_pipeline(tasks: list, filters: list, verbose: bool) -> list:
    """Запускает конвейер; его пошаговая печать видна только с -v."""
    target = sys.stdout if verbose else io.StringIO()
    with contextlib.redirect_stdout(target):
        return TaskPipeline(filters).process(tasks)


def mode_process(tasks: list, filters: list, args: argparse.Namespace):
    """Фильтрует задачи конвейером и возвращает результат."""
    result = run_pipeline(tasks, filters, args.verbose)
    print(TaskBoard(result))
    return result


def mode_analyze(tasks: list, filters: list, args: argparse.Namespace):
    """Применяет фильтры через TaskBoard и показывает историю."""
    board = TaskBoard(tasks)
    for item in filters:
        board(item)
    history = board.history()
    print(board)
    print(f"Размер: {len(board)}")
    print(f"История: {', '.join(history) or 'пусто'}")
    return {"size": len(board), "history": history}


def mode_stats(tasks: list, filters: list, args: argparse.Namespace):
    """Считает статистику по задачам (после фильтров, если заданы)."""
    stats = compute_stats(run_pipeline(tasks, filters, args.verbose))
    labels = {
        "total": "Всего задач",
        "by_status": "По статусам",
        "priority_range": "Приоритет (мин, макс)",
        "average_priority": "Средний приоритет",
        "days_left_range": "Дней до срока (мин, макс)",
    }
    for key, value in stats.items():
        print(f"{labels[key]}: {'нет данных' if value is None else value}")
    return stats


MODES = {"process": mode_process, "analyze": mode_analyze,
         "stats": mode_stats}


def main(argv: list[str] | None = None) -> int:
    """Выполняет команду и возвращает код выхода."""
    args = parse_args(argv)
    write_log(LOG_PATH, f"Запуск tasktracker {__version__}")
    write_log(LOG_PATH, "Аргументы: " + ", ".join(
        f"{key}={value}" for key, value in vars(args).items()))
    try:
        tasks, size = load_data(args.input)
        write_log(LOG_PATH, f"Загружен файл: {args.input} "
                            f"({size} символов, задач: {len(tasks)})")
        if size == 0:
            message = f"Файл пустой: {args.input}"
            print(f"Предупреждение: {message}", file=sys.stderr)
            write_log(LOG_PATH, message, "WARNING")

        filters = build_filters(args)
        if not filters:
            message = "Фильтры не заданы — используются исходные данные"
            print(f"Предупреждение: {message}", file=sys.stderr)
            write_log(LOG_PATH, message, "WARNING")

        result = MODES[args.mode](tasks, filters, args)
        save_data(args.output, result)
    except StorageError as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        write_log(LOG_PATH, str(error), "ERROR")
        write_log(LOG_PATH, f"Завершение с кодом {error.exit_code}")
        return error.exit_code

    write_log(LOG_PATH, f"Результат сохранён: {args.output}")
    write_log(LOG_PATH, "Завершение с кодом 0")
    print(f"Результат сохранён: {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
