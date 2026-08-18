# Vehicle Service Diary

Считает ближайшее ТО по пробегу и выделяет автомобили, которым требуется обслуживание.

## Запуск

```bash
python src/vehicle_service_diary.py due examples/fleet.json
```

Проверка: `python -m unittest discover -s tests -v`. Инструмент работает локально и не отправляет записи во внешние сервисы.
