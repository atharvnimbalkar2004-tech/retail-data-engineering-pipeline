"""Environment-based application configuration."""
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")


def database_url():
    """Build a SQLAlchemy URL without manually interpolating credentials."""
    return URL.create(
        "postgresql+psycopg2",
        username=os.getenv("POSTGRES_USER", "retail_user"),
        password=os.getenv("POSTGRES_PASSWORD", "retail_dev_password"),
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.getenv("POSTGRES_DB", "retail_dw"),
    )


def get_engine():
    return create_engine(database_url(), pool_pre_ping=True)
