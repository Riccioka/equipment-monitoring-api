# Equipment Monitoring API

## Описание проекта

Equipment Monitoring API — серверное приложение для мониторинга состояния оборудования и подключённых к нему датчиков.

Приложение позволяет регистрировать оборудование и датчики, сохранять измерения, проверять значения на соответствие допустимым диапазонам и формировать предупреждения при обнаружении отклонений.

## Технологии

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Docker
- Docker Compose
- Pytest
- Ruff
- Black
- Pre-commit

## Архитектура проекта

```text
lr2/
├── app/
│   ├── routers/
│   │   ├── equipment.py
│   │   ├── sensors.py
│   │   ├── measurements.py
│   │   └── alerts.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── services.py
├── tests/
│   ├── conftest.py
│   └── test_api.py
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Запуск проекта с помощью Docker

Для запуска необходимы установленные Docker Desktop и Docker Compose.

1. Склонировать репозиторий:

```bash
git clone [ссылка на репозиторий]
```

2. Перейти в директорию проекта:

```bash
cd lr2
```

3. Собрать и запустить приложение:

```bash
docker compose up -d --build
```

4. Открыть документацию API:

http://localhost:8000/docs

## API

Основные доступные эндпоинты:

| Метод | URL | Назначение |
|---|---|---|
| GET | `/equipment/` | Получение списка оборудования |
| POST | `/equipment/` | Добавление оборудования |
| GET | `/equipment/{equipment_id}` | Получение оборудования по ID |
| GET | `/sensors/` | Получение списка датчиков |
| POST | `/sensors/` | Добавление датчика |
| GET | `/sensors/{sensor_id}` | Получение датчика по ID |
| POST | `/sensors/{sensor_id}/simulate` | Имитация измерения |
| GET | `/measurements` | Получение измерений |
| POST | `/measurements` | Добавление измерения |
| GET | `/sensors/{sensor_id}/measurements` | История измерений датчика |
| GET | `/alerts/` | Получение предупреждений |

Полная документация API доступна через Swagger UI.

## Тестирование

Для запуска тестов используется команда:

```bash
python -m pytest -v
```

В проекте реализовано 6 автоматизированных тестов API.

## Проверка качества кода

Проверка кода с помощью Ruff:

```bash
ruff check app tests
```

Проверка форматирования с помощью Black:

```bash
black --check app tests
```

Git Hooks настроены с помощью pre-commit и автоматически запускают тесты и проверки качества кода перед созданием коммита.

## Остановка приложения

Для остановки контейнеров используется команда:

```bash
docker compose down
```

## Автор

Красильникова А.И.

Учебный проект в рамках дисциплины «Программная инженерия управляющих систем».