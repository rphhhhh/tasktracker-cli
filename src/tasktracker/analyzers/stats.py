"""Сводная статистика по задачам."""

from collections import Counter
from typing import Any

from tasktracker.analyzers.analyzer import TaskBoard
from tasktracker.factories.transformers import Tasks


def compute_stats(tasks: Tasks) -> dict[str, Any]:
    """Возвращает количество, статусы, приоритеты и сроки задач."""
    priorities = [task["priority"] for task in tasks]
    days = [task["days_left"] for task in tasks]
    average = round(sum(priorities) / len(priorities), 2) if tasks else None
    priority_range = [min(priorities), max(priorities)] if tasks else None
    return {
        "total": len(TaskBoard(tasks)),
        "by_status": dict(Counter(task["status"] for task in tasks)),
        "priority_range": priority_range,
        "average_priority": average,
        "days_left_range": [min(days), max(days)] if tasks else None,
    }
