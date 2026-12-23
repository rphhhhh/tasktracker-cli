"""Тесты фабрик."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tasktracker.factories import (  # noqa: E402
    create_deadline_filter,
    create_pipeline,
    create_priority_filter,
    create_status_filter,
)

TASKS = [
    {"title": "A", "priority": 5, "status": "open", "days_left": 1},
    {"title": "B", "priority": 2, "status": "done", "days_left": 10},
]


class TestFactories(unittest.TestCase):
    def test_priority_includes_boundary(self):
        self.assertEqual(create_priority_filter(5)(TASKS), TASKS[:1])

    def test_status(self):
        self.assertEqual(create_status_filter("done")(TASKS), TASKS[1:])

    def test_deadline_and_pipeline(self):
        pipe = create_pipeline([create_deadline_filter(10),
                                create_status_filter("open")])
        self.assertEqual(pipe(TASKS), TASKS[:1])

    def test_empty_input(self):
        self.assertEqual(create_priority_filter(1)([]), [])
