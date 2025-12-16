from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

# Импортируем Base из models
from app.models import Base

# Путь к базе данных - для локальной разработки
DATABASE_DIR = "data"
DATABASE_NAME = "todo.db"
DATABASE_PATH = os.path.join(DATABASE_DIR, DATABASE_NAME)

# Убедимся, что директория существует
os.makedirs(DATABASE_DIR, exist_ok=True)

SQLALCHEMY_DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

print(f"Database path: {DATABASE_PATH}")
print(f"Database URL: {SQLALCHEMY_DATABASE_URL}")

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False},
    echo=False
)

# ВАЖНО: SessionLocal должен быть здесь!
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    # Создаем таблицы
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Для тестирования файла напрямую
if __name__ == "__main__":
    import sys
    import os
    # Добавляем путь к проекту в sys.path
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, project_root)
    
    try:
        init_db()
        print("Database initialized successfully!")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
