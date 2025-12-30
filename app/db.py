import os

from app.adapters.repositories import user_repository, task_repository
from app.base import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

def get_database_url():
    host = os.getenv("POSTGRES_HOST", "db")
    user = os.getenv("POSTGRES_USER", "postgres")
    password = os.getenv("POSTGRES_PASSWORD", "db_password")
    db_name = os.getenv("POSTGRES_DB", "taskmanager_db")
    
    return f"postgresql://{user}:{password}@{host}:5432/{db_name}"

DATABASE_URL = get_database_url()

engine = create_engine(DATABASE_URL, future=True, echo=False)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

Base.metadata.create_all(bind=engine)
