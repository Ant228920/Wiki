import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://population_user:population_pass@localhost:5432/population_db")
DATA_SOURCE = os.getenv("DATA_SOURCE", "wikipedia").lower()