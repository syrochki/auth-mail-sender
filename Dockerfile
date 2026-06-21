FROM python:3.13.6-bookworm

ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /mailtestapp

# Установка poetry
RUN pip install --upgrade pip wheel "poetry==2.1.1"

# отключение окружения
RUN poetry config virtualenvs.create false

# копирование зависимостей и миграций бд проекта
COPY pyproject.toml poetry.lock ./
COPY ./migrations ./migrations

# Уставнока зависимостсей
RUN poetry lock
RUN poetry install --no-interaction --no-ansi --no-root

# Копирование остальной части 
COPY . .

# Создание стартового скрипта для применения миграций в бд
RUN echo '#!/bin/sh\n\
    alembic upgrade head\n\
    exec "$@"' > /entrypoint.sh && chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]


# команда для запуска контейнера
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
