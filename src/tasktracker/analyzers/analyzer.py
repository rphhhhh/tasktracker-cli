"""Класс-анализатор TaskBoard (ЛР 8, задание 3)."""

from tasktracker.factories.transformers import TaskFilter, Tasks


class TaskBoard:
    """Доска задач с историей применённых фильтров."""
    def __init__(self, tasks: Tasks) -> None:
        """Создаёт доску из копии списка задач."""
        self._tasks = list(tasks)  # текущие задачи
        self._history = []  # сюда пишем имена применённых фильтров

    def __call__(self, filter_func: TaskFilter) -> "TaskBoard":
        """Применяет фильтр и запоминает его имя."""
        self._tasks = filter_func(self._tasks)  # меняем сам объект
        # добавляем имя фильтра в историю
        self._history.append(filter_func.__name__)
        return self  # возвращаю self, так удобнее

    def __len__(self) -> int:
        """Количество задач на доске."""
        return len(self._tasks)

    def __str__(self) -> str:
        """Краткое описание доски."""
        first = self._tasks[:3]  # берём первые 3 задачи
        # по строке на задачу
        lines = [
            f"  - {t['title']} (приоритет {t['priority']}, {t['status']}, "
            f"{t['days_left']} дн.)"
            for t in first
        ]
        # если задач больше трёх
        rest = len(self._tasks) - 3
        more = f"\n  ... и ещё {rest}" if rest > 0 else ""
        header = f"TaskBoard: {len(self._tasks)} задач\n"
        return header + "\n".join(lines) + more

    def history(self) -> list[str]:
        """Имена применённых фильтров."""
        return list(self._history)  # возвращаем список имён фильтров
