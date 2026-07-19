FROM python:3.11-slim

WORKDIR /app

# Оновлюємо pip та встановлюємо залежності
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо весь код проекту
COPY . .

# Додаємо кореневу папку в PYTHONPATH, щоб імпорти src.* працювали коректно
ENV PYTHONPATH=/app