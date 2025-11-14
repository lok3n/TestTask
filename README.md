# API для вопросов и ответов

Простой REST API на FastAPI + PostgreSQL

## Запуск

```bash
docker-compose up
```

Приложение запустится на http://localhost:8000

## Структура

- app/ - основной код приложения
- alembic/ - миграции базы данных
- tests/ - тесты

## API

**Вопросы:**
- GET /questions/ - список вопросов
- POST /questions/ - создать вопрос
- GET /questions/{id} - получить вопрос с ответами
- DELETE /questions/{id} - удалить вопрос

**Ответы:**
- POST /questions/{id}/answers/ - добавить ответ
- GET /answers/{id} - получить ответ
- DELETE /answers/{id} - удалить ответ

Документация: http://localhost:8000/docs

## Технологии

FastAPI, PostgreSQL, SQLAlchemy, Alembic, Docker
