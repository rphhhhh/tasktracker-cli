# Отчёт по ЛР № 10

Вариант 8 (ЛР № 8: Closure_2), предметная область — задачи (Task Tracker).
Формат JSON: каждая задача — запись с несколькими полями.
Таблица аргументов CLI приведена в [README.md](README.md).

## git log --graph --oneline --all

```
* 7e5dd98 (HEAD -> main, origin/main, origin/HEAD) docs: add author and repository link
* 8be4db6 docs: add lab report
*   3389262 chore: merge feature/cli into main
|\  
| * b38c5aa (origin/feature/cli, feature/cli) docs: add usage examples
| * 58242a6 chore: add sample input data
| * 2c2898d feat: add CLI interface with argparse
| * e4f7bdb feat: implement file IO with pathlib and error handling
|/  
*   28b302b chore: merge feature/refactoring into main
|\  
| * 282f5ec (origin/feature/refactoring, feature/refactoring) test: add unit tests for factories and pipeline
| * b1dfe5a refactor: split LR8 code into modular package
|/  
* b6b191b chore: initialize project with gitignore and license
```

## python -m unittest discover tests -v

```
test_board_filters_and_keeps_history (test_analyzers.TestAnalyzers.test_board_filters_and_keeps_history) ... ok
test_stats (test_analyzers.TestAnalyzers.test_stats) ... ok
test_stats_empty (test_analyzers.TestAnalyzers.test_stats_empty) ... ok
test_count_calls (test_decorators.TestDecorators.test_count_calls) ... ok
test_log_calls (test_decorators.TestDecorators.test_log_calls) ... ok
test_retry_raises_after_all_attempts (test_decorators.TestDecorators.test_retry_raises_after_all_attempts) ... ok
test_deadline_and_pipeline (test_factories.TestFactories.test_deadline_and_pipeline) ... ok
test_empty_input (test_factories.TestFactories.test_empty_input) ... ok
test_priority_includes_boundary (test_factories.TestFactories.test_priority_includes_boundary) ... ok
test_status (test_factories.TestFactories.test_status) ... ok
test_len_and_iter (test_pipeline.TestPipeline.test_len_and_iter) ... ok
test_no_filters (test_pipeline.TestPipeline.test_no_filters) ... ok
test_process (test_pipeline.TestPipeline.test_process) ... ok

----------------------------------------------------------------------
Ran 13 tests in 0.000s

OK
```

## Негативные сценарии

```
$ python main.py -i data/input.json --min-priority 3
TaskBoard: 3 задач
  - Починить баг (приоритет 5, open, 1 дн.)
  - Написать тесты (приоритет 3, open, 4 дн.)
  - Релиз версии 2.0 (приоритет 4, open, 2 дн.)
Результат сохранён: /tmp/t/data/output.json
код выхода: 0

$ python main.py -i missing.json
Ошибка: Файл не найден: missing.json
код выхода: 1

$ python main.py -i data/
Ошибка: Это не файл: data
код выхода: 1

$ python main.py -i data/empty.json
Предупреждение: Файл пустой: data/empty.json
Предупреждение: Фильтры не заданы — используются исходные данные
TaskBoard: 0 задач

Результат сохранён: /tmp/t/data/output.json
код выхода: 0

$ python main.py -i data/broken.json
Ошибка: Неверный формат JSON в data/broken.json: Expecting property name enclosed in double quotes: line 1 column 3 (char 2)
код выхода: 3

$ python main.py -i data/input.json -o /root/out.json
Предупреждение: Фильтры не заданы — используются исходные данные
TaskBoard: 5 задач
  - Починить баг (приоритет 5, open, 1 дн.)
  - Написать тесты (приоритет 3, open, 4 дн.)
  - Обновить доки (приоритет 2, done, 10 дн.)
  ... и ещё 2
Ошибка: Нет прав на запись: /root/out.json
код выхода: 2
```

## Пример data/app.log

```
[2026-12-24 01:29:32] [INFO] Запуск tasktracker 1.0.0
[2026-12-24 01:29:32] [INFO] Аргументы: input=data/input.json, output=/tmp/t/data/output.json, mode=process, verbose=False, min_priority=3, status=open, days_left=None
[2026-12-24 01:29:32] [INFO] Загружен файл: data/input.json (401 символов, задач: 5)
[2026-12-24 01:29:32] [INFO] Фильтр status_filter(open): осталось задач 4
[2026-12-24 01:29:32] [INFO] Фильтр priority_filter(>=3): осталось задач 3
[2026-12-24 01:29:32] [INFO] Результат сохранён: /tmp/t/data/output.json
[2026-12-24 01:29:32] [INFO] Завершение с кодом 0
```
