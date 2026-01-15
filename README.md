# Video Service
REST API сервис для работы с базой данных видео.

## Технологии
- Python 3.12
- FastAPI
- SQLAlchemy
- Pydantic
- PostgreSQL
- Docker
- Docker Compose

## Запуск проекта
### 1. Подготовка проекта
Распаковать архив с проектом и перейти в корень проекта.

### 2. Создание файла .env
POSTGRES_USER=admin  
POSTGRES_PASSWORD=admin  
POSTGRES_DB=video  
POSTGRES_HOST=postgres-db  
POSTGRES_PORT=5432

### 3. Запуск приложения
docker-compose build  
docker compose up -d

## Доступ к сервису
Swagger UI: http://localhost:8000/docs

## Описание API
POST /videos — добавить новое видео  
GET /videos — получить список всех видео с поддержкой фильтрации  
GET /videos/{video_id} — получить информацию о видео по ID  
PATCH /videos/{video_id}/status — обновить статус видео  

## Дополнительно
- Таблица videos создаётся автоматически при запуске сервиса
- Валидация входных данных реализована с помощью Pydantic
- Базовая обработка ошибок реализована через HTTPException
