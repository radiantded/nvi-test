import os

from dotenv import load_dotenv


load_dotenv()


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://postgres:postgres@db:5432/postgres",
)
ALLOWED_ORIGIN = os.getenv(
    "ALLOWED_ORIGIN",
    "http://localhost:8000"
)
