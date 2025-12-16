from sqlalchemy import Column, Integer, String, Boolean, Text
from sqlalchemy.orm import declarative_base

# Создаем Base здесь - это будет единственное место его определения
Base = declarative_base()

class TodoItem(Base):
    __tablename__ = "todo_items"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    completed = Column(Boolean, default=False)
    
    def __repr__(self):
        return f"TodoItem(id={self.id}, title='{self.title}', completed={self.completed})"
