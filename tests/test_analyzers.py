"""Тесты анализатора."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tasktracker.analyzers import TaskBoard, compute_stats  # noqa: E402
from tasktracker.factories import create_status_filter  # noqa: E402

TASKS = [
    {"title": "A", "priority": 5, "status": "open", "days_left": 1},
    {"title": "B", "priority": 2, "status": "done", "days_left": 10},
]


class TestAnalyzers(unittest.TestCase):
    def test_board_filters_and_keeps_history(self):
        board = TaskBoard(TASKS)(create_status_filter("open"))
        self.assertEqual(len(board), 1)
        self.assertEqual(board.history(), ["status_filter(open)"])
        self.assertIn("TaskBoard: 1 задач", str(board))

    def test_stats(self):
        stats = compute_stats(TASKS)
        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["average_priority"], 3.5)

    def test_stats_empty(self):
        self.assertIsNone(compute_stats([])["priority_range"])
