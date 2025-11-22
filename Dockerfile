FROM python:3.11-slim

WORKDIR /app

RUN pip install poetry

RUN poetry config virtualenvs.create false

COPY pyproject.toml poetry.lock* ./

RUN poetry install --no-interaction --no-ansi

COPY . .

EXPOSE 8789

CMD ["python", "manage.py", "runserver", "0.0.0.0:8789"]

