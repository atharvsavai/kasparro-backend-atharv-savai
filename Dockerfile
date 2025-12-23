FROM python:3.11

WORKDIR /app

COPY . .

ENV PYTHONPATH=/app

RUN pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic requests pandas

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
