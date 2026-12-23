"""Фабрики фильтров задач (ЛР 8, задание 1)."""

from collections.abc import Callable, Iterable
from typing import Any

Tasks = list[dict[str, Any]]
TaskFilter = Callable[[Tasks], Tasks]


def create_priority_filter(min_priority: int) -> TaskFilter:
    """Фильтр задач с приоритетом не ниже min_priority."""
    # вложенная ф-я, она запоминает min_priority
    def priority_filter(tasks: Tasks) -> Tasks:
        # оставляем где приоритет не ниже
        return [t for t in tasks if t["priority"] >= min_priority]
    priority_filter.__name__ = f"priority_filter(>={min_priority})"  # даю имя
    return priority_filter  # возвращаем саму ф-ю без скобок


def create_status_filter(status: str) -> TaskFilter:
    """Фильтр задач с указанным статусом."""
    def status_filter(tasks: Tasks) -> Tasks:  # запоминает status
        # берём только с нужным статусом
        return [t for t in tasks if t["status"] == status]
    status_filter.__name__ = f"status_filter({status})"  # имя с параметром
    return status_filter


def create_deadline_filter(days_left: int) -> TaskFilter:
    """Фильтр задач, до срока которых не больше days_left дн."""
    def deadline_filter(tasks: Tasks) -> Tasks:  # запоминает days_left
        # осталось не больше days_left дней
        return [t for t in tasks if t["days_left"] <= days_left]
    # имя с параметром
    deadline_filter.__name__ = f"deadline_filter(<={days_left}d)"
    return deadline_filter


def create_pipeline(filters: Iterable[TaskFilter]) -> TaskFilter:
    """Объединяет несколько фильтров в один."""
    filters = list(filters)  # делаю копию списка

    def pipeline(tasks: Tasks) -> Tasks:  # запоминает список filters
        result = tasks  # сначала берём все задачи
        for f in filters:
            result = f(result)  # результат передаём в следующий фильтр
        return result
    pipeline.__name__ = "pipeline"  # имя для логов
    return pipeline
