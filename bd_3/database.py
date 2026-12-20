from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Файл salon.db создастся рядом с main.py
SQLALCHEMY_DATABASE_URL = "sqlite:///./salon.db"

# check_same_thread=False нужен для SQLite + FastAPI (несколько потоков)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()