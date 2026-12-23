"""Класс-конвейер TaskPipeline (ЛР 8, задание 4)."""

from collections.abc import Iterable, Iterator

from tasktracker.factories.transformers import TaskFilter, Tasks


class TaskPipeline:
    """Конвейер последовательного применения фильтров."""
    def __init__(self, filters: Iterable[TaskFilter]) -> None:
        """Сохраняет копию списка фильтров."""
        self._filters = list(filters)  # сохраняем

    def process(self, tasks: Tasks) -> Tasks:
        """Прогоняет задачи через все фильтры."""
        current = tasks  # начинаем с исходных задач
        for f in self._filters:
            current = f(current)  # применяем фильтр
            # печатаем имя фильтра и что осталось
            print(f"[{f.__name__}] -> {[t['title'] for t in current]}")
        return current  # итог

    def __len__(self) -> int:
        """Количество фильтров."""
        return len(self._filters)

    def __iter__(self) -> Iterator[TaskFilter]:
        """Перебор фильтров."""
        return iter(self._filters)
