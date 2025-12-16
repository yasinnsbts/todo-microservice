import sys
import os

# Добавляем путь к проекту
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from sqlalchemy import create_engine
from app.models import Base
from app.database import DATABASE_PATH

def init_database():
    """Инициализация базы данных"""
    print(f"Initializing database at: {DATABASE_PATH}")
    
    # Создаем engine
    SQLALCHEMY_DATABASE_URL = f"sqlite:///{DATABASE_PATH}"
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL, 
        connect_args={"check_same_thread": False}
    )
    
    # Создаем таблицы
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")
    
    return engine

if __name__ == "__main__":
    init_database()
