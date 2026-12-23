"""Тесты декораторов."""

import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


from tasktracker.decorators import count_calls, log_calls, retry  # noqa: E402


class TestDecorators(unittest.TestCase):
    def test_log_calls(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(log_calls(max)(1, 2), 2)
        self.assertIn("[LOG]", output.getvalue())

    def test_count_calls(self):
        func = count_calls(lambda: None)
        func()
        func()
        self.assertEqual(func.call_count, 2)

    def test_retry_raises_after_all_attempts(self):
        calls = []

        @retry(times=3)
        def fail():
            calls.append(1)
            raise ValueError

        with self.assertRaises(ValueError):
            fail()
        self.assertEqual(len(calls), 3)
