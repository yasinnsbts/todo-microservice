from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

# Определяем путь к базе данных
# Для Docker используем /app/data, для локальной разработки - data
if os.path.exists("/app/data"):
    # В Docker контейнере
    DATABASE_DIR = "/app/data"
else:
    # Локальная разработка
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

# SessionLocal
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
