"""Тесты конвейера."""

import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


from tasktracker.factories import create_priority_filter  # noqa: E402
from tasktracker.pipeline import TaskPipeline  # noqa: E402

TASKS = [
    {"title": "A", "priority": 5, "status": "open", "days_left": 1},
    {"title": "B", "priority": 2, "status": "done", "days_left": 10},
]


class TestPipeline(unittest.TestCase):
    def test_process(self):
        pipeline = TaskPipeline([create_priority_filter(3)])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(pipeline.process(TASKS), TASKS[:1])

    def test_len_and_iter(self):
        filters = [create_priority_filter(3)]
        pipeline = TaskPipeline(filters)
        self.assertEqual(len(pipeline), 1)
        self.assertEqual(list(pipeline), filters)

    def test_no_filters(self):
        self.assertEqual(TaskPipeline([]).process(TASKS), TASKS)
