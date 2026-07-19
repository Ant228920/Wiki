import os
from dotenv import load_dotenv

# Завантажуємо змінні з .env файлу (корисно для локального запуску без docker)
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://population_user:population_pass@localhost:5432/population_db")
DATA_SOURCE = os.getenv("DATA_SOURCE", "wikipedia").lower()