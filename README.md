# tasktracker-cli

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Консольная утилита для фильтрации и анализа списка задач из JSON-файла.

Репозиторий: https://github.com/rphhhhh/tasktracker-cli

## Вариант

Вариант студента: 8. Задание ЛР № 10: **Closure_2**.
Предметная область: задачи (Task Tracker). Вход конвейера: `list[dict]`.

## Формат данных

Выбран JSON, потому что каждая задача — запись с несколькими полями.

## Структура проекта

```
tasktracker-cli/
├── main.py                 точка входа CLI
├── pyproject.toml          настройки установки пакета
├── data/input.json         пример входных данных
├── src/tasktracker/
│   ├── __init__.py
│   ├── storage.py          чтение и запись файлов
│   ├── journal.py          журнал data/app.log
│   ├── factories/          фабрики фильтров
│   ├── decorators/         log_calls, count_calls, retry
│   ├── analyzers/          TaskBoard и статистика
│   └── pipeline/           TaskPipeline
├── tests/                  тесты
└── examples/demo_usage.sh  примеры запуска
```

## Установка

Нужен Python 3.10 или новее. Внешних зависимостей нет.

```bash
git clone https://github.com/rphhhhh/tasktracker-cli.git
cd tasktracker-cli
```

Команды `python main.py ...` работают без установки. Чтобы импортировать
пакет (`from tasktracker.factories import ...`), установите его:

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e .
```

## Примеры запуска

```bash
python main.py -i data/input.json --min-priority 3 -v
python main.py -i data/input.json -o data/output.json --status open
python main.py -i data/input.json --mode analyze --status open --days-left 3
python main.py -i data/input.json --mode stats
python main.py --help
```

## Формат входного файла

```json
[
  {"title": "Починить баг", "priority": 5, "status": "open", "days_left": 1}
]
```

Все четыре поля обязательны: `title` и `status` — строки, `priority` и
`days_left` — целые числа.

## Аргументы

| Аргумент | Тип | По умолчанию | Назначение |
|---|---|---|---|
| `-i`, `--input` | путь | обязательный | входной файл |
| `-o`, `--output` | путь | `data/output.json` | файл результата |
| `-m`, `--mode` | process / analyze / stats | `process` | режим |
| `-v`, `--verbose` | флаг | выключен | подробный вывод |
| `--min-priority` | int | нет | приоритет не ниже |
| `--status` | str | нет | точный статус |
| `--days-left` | int | нет | дней до срока не больше |
| `-h`, `--help` | флаг | — | справка |

## Режимы

- `process` — фильтрует задачи конвейером и сохраняет список.
- `analyze` — применяет фильтры через `TaskBoard`, сохраняет размер и историю.
- `stats` — количество задач, число по статусам, диапазон и среднее значение
  приоритета, диапазон дней до срока.

Коды выхода: `0` — успех, `1` — ошибка чтения, `2` — ошибка записи,
`3` — неверный формат. Неверные аргументы `argparse` тоже завершает кодом 2.

## Тесты

```bash
python -m unittest discover tests -v
```

## Автор

ФИО: Нордукян Рафаэль Арамаисович, группа: ИТ-5
