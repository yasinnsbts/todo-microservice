from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import sys
import os

# Добавляем путь к проекту для корректных импортов
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# Теперь импортируем наши модули
from app import crud, schemas
from app.database import get_db, SessionLocal, engine
from app.models import Base
from app.init_db import init_database

# Инициализируем базу данных
print("Initializing database...")
try:
    init_database()
    print("Database initialized successfully!")
except Exception as e:
    print(f"Database initialization warning: {e}")

app = FastAPI(
    title="Todo Service API",
    description="Микросервис для управления задачами",
    version="1.0.0",
)

@app.post("/items/", response_model=schemas.TodoItem, tags=["items"])
def create_item(item: schemas.TodoItemCreate, db: Session = Depends(get_db)):
    """Создание новой задачи"""
    return crud.create_todo_item(db=db, item=item)

@app.get("/items/", response_model=List[schemas.TodoItem], tags=["items"])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получение списка всех задач"""
    items = crud.get_todo_items(db, skip=skip, limit=limit)
    return items

@app.get("/items/{item_id}", response_model=schemas.TodoItem, tags=["items"])
def read_item(item_id: int, db: Session = Depends(get_db)):
    """Получение задачи по ID"""
    db_item = crud.get_todo_item(db, item_id=item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item

@app.put("/items/{item_id}", response_model=schemas.TodoItem, tags=["items"])
def update_item(item_id: int, item: schemas.TodoItemUpdate, db: Session = Depends(get_db)):
    """Обновление задачи по ID"""
    db_item = crud.update_todo_item(db, item_id=item_id, item=item)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item

@app.delete("/items/{item_id}", tags=["items"])
def delete_item(item_id: int, db: Session = Depends(get_db)):
    """Удаление задачи по ID"""
    success = crud.delete_todo_item(db, item_id=item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted successfully"}

@app.get("/health", tags=["health"])
def health_check():
    """Проверка здоровья сервиса"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
