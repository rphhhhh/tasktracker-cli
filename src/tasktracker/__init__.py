"""Task Tracker — пакет для обработки списка задач."""

__version__ = "1.0.0"

from .analyzers import TaskBoard
from .pipeline import TaskPipeline

__all__ = ["TaskBoard", "TaskPipeline", "__version__"]
