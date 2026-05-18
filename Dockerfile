FROM python:3.11-slim

ENV APP_DIR=/app-database

COPY alembic.ini pyproject.toml README.md poetry.lock $APP_DIR/
COPY ./alembic  $APP_DIR/alembic
COPY ./database $APP_DIR/database

WORKDIR /app-database
# hadolint ignore=DL3013
RUN pip install --no-cache-dir --upgrade pip  \
    && pip install --no-cache-dir poetry==2.1.1  \
    && poetry install --no-cache
