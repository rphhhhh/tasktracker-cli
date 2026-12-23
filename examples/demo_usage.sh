#!/usr/bin/env bash
# Примеры запуска
cd "$(dirname "$0")/.." || exit 1
python main.py --help
python main.py -i data/input.json --mode process --min-priority 3 -v
python main.py -i data/input.json --mode analyze --status open --days-left 3
python main.py -i data/input.json --mode stats
