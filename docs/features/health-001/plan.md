# Plan: health-001

## Файлы
- app.py: добавить функцию health(), возвращающую новый dict при каждом вызове.
- test_app.py: тесты на AC-1..AC-4.

## Модули
1. health() в app.py (один модуль, параллельных линий нет).

## Тесты по AC
- AC-1 → test_health_returns_status_and_version
- AC-2 → test_version_constant
- AC-3 → test_status_is_string_ok
- AC-4 → test_result_is_independent_between_calls

## Риски
- Неявная общая мутабельная структура. Решение: возвращать новый dict в каждом вызове.
