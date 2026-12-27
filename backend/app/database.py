import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

url = URL.create(
    "mysql+pymysql",
    username="pm_user",
    password=os.getenv("DB_PASSWORD"),
    host="localhost",
    port=3306,
    database="preventive_maintenance",
)

engine = create_engine(url, pool_pre_ping=True)


def check_database():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))