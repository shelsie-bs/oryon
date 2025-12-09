FROM python:3.11-slim

WORKDIR /app

# Installer le client MySQL pour les tests
RUN apt-get update && apt-get install -y default-mysql-client && apt-get clean


COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY ./src ./src

EXPOSE 8000

ENV PYTHONPATH=/app

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000","--reload"]
