from sqlalchemy.orm import Session
from app import models
from app import schemas

def get_todo_item(db: Session, item_id: int):
    return db.query(models.TodoItem).filter(models.TodoItem.id == item_id).first()

def get_todo_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.TodoItem).offset(skip).limit(limit).all()

def create_todo_item(db: Session, item: schemas.TodoItemCreate):
    db_item = models.TodoItem(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_todo_item(db: Session, item_id: int, item: schemas.TodoItemUpdate):
    db_item = get_todo_item(db, item_id)
    if db_item:
        update_data = item.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_item, key, value)
        db.commit()
        db.refresh(db_item)
    return db_item

def delete_todo_item(db: Session, item_id: int):
    db_item = get_todo_item(db, item_id)
    if db_item:
        db.delete(db_item)
        db.commit()
        return True
    return False
