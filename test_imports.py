import sys
sys.path.insert(0, '/Users/yaroslavsinelnikov/Desktop/todo_microservice')

print("Проверка импортов...")
try:
    from app.database import SessionLocal, engine, init_db, get_db
    print("✅ database.py импортируется успешно")
    
    from app import models
    print("✅ models.py импортируется успешно")
    
    from app import schemas
    print("✅ schemas.py импортируется успешно")
    
    from app import crud
    print("✅ crud.py импортируется успешно")
    
    from app.main import app
    print("✅ main.py импортируется успешно")
    print("\n🎉 Все импорты работают!")
    
except ImportError as e:
    print(f"❌ Ошибка: {e}")
    import traceback
    traceback.print_exc()
