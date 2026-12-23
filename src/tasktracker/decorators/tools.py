"""Декораторы (ЛР 8, задание 2)."""

import functools
from collections.abc import Callable
from typing import Any


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Печатает аргументы и результат каждого вызова."""
    @functools.wraps(func)  # чтобы не потерять имя и docstring
    # args и kwargs чтобы работало с любой ф-ей
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"[LOG] Вызов '{func.__name__}' с аргументами {args}"
              + (f" и {kwargs}" if kwargs else ""))  # пишем имя и аргументы
        result = func(*args, **kwargs)  # вызываем настоящую функцию
        print(f"[LOG] Результат: {result}")  # пишем что вернулось
        return result  # обязательно возвращаем результат
    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Считает вызовы функции в атрибуте call_count."""
    @functools.wraps(func)  # сохраняем метаданные
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1  # +1 при каждом вызове
        return func(*args, **kwargs)
    # ставим 0 тут, снаружи wrapper, иначе будет обнуляться
    wrapper.call_count = 0
    return wrapper  # теперь можно писать func.call_count


def retry(
    times: int = 3,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Повторяет вызов до times раз при ошибке."""
    # 2 уровень, сам декоратор
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)  # метаданные
        def wrapper(*args: Any, **kwargs: Any) -> Any:  # 3 уровень
            last_exception = None  # тут запоминаем последнюю ошибку
            for _ in range(times):  # пробуем times раз
                try:
                    return func(*args, **kwargs)  # получилось, сразу выходим
                except Exception as e:  # если упало
                    last_exception = e  # запоминаем ошибку и пробуем снова
            # все попытки неудачные, кидаем последнюю ошибку
            raise last_exception
        return wrapper
    return decorator
