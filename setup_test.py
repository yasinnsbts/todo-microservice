import sys
import os

print("=" * 60)
print("НАСТРОЙКА И ТЕСТ ПРОЕКТА")
print("=" * 60)

# Добавляем текущую директорию в Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

print(f"Python path includes: {sys.path[0]}")

try:
    print("\n1. Тестируем базовые импорты...")
    
    # Тест 1: Модели
    from app.models import Base, TodoItem
    print(f"   ✅ models: Base и TodoItem импортированы")
    
    # Тест 2: Схемы
    from app.schemas import TodoItemCreate, TodoItem
    print(f"   ✅ schemas: TodoItemCreate и TodoItem импортированы")
    
    # Тест 3: CRUD
    from app import crud
    print(f"   ✅ crud: модуль импортирован")
    
    # Тест 4: База данных
    from app.database import SessionLocal, get_db, DATABASE_PATH
    print(f"   ✅ database: SessionLocal, get_db импортированы")
    print(f"   ✅ Путь к БД: {DATABASE_PATH}")
    
    # Тест 5: Инициализация БД
    from app.init_db import init_database
    print(f"   ✅ init_db: функция импортирована")
    
    print("\n2. Инициализируем базу данных...")
    engine = init_database()
    print(f"   ✅ База данных создана: {engine}")
    
    print("\n3. Тестируем сессию БД...")
    from sqlalchemy.orm import Session
    db = SessionLocal()
    print(f"   ✅ Сессия создана: {db}")
    
    # Тест 6: Создаем тестовую запись
    print("\n4. Тестируем создание записи...")
    test_item = TodoItemCreate(title="Тестовая задача", description="Проверка работы")
    result = crud.create_todo_item(db, test_item)
    print(f"   ✅ Запись создана: ID={result.id}, Title={result.title}")
    
    # Тест 7: Читаем записи
    items = crud.get_todo_items(db, limit=10)
    print(f"   ✅ Записей в БД: {len(items)}")
    
    db.close()
    print("   ✅ Сессия закрыта")
    
    print("\n" + "=" * 60)
    print("🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")
    print("=" * 60)
    
except Exception as e:
    print(f"\n❌ ОШИБКА: {e}")
    import traceback
    traceback.print_exc()
    print("\n" + "=" * 60)
    print("ТЕСТИРОВАНИЕ ПРОВАЛЕНО")
    print("=" * 60)
