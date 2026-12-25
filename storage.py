"""Загрузка данных из JSON и сохранение в JSON"""
import json
import sys
import os
from tempfile import NamedTemporaryFile
from models import Task

def save_data(tasks):
    data = [task.to_dict() for task in tasks]
    
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
        
    print("\nСохранено")
    
def load_data():
    try:
        with open("data.json", "r", encoding="utf-8-sig") as file:
            data = json.load(file)
            
    except FileNotFoundError:
        print("Файл данных не найден Создан новый список.\n\n")
        return []
    
    except json.JSONDecodeError:
        print("Файл поврежден либо содержит некорректный JSON.")
        answer = input("Если продолжить, файл будет перезаписан. Продолжить? (да/нет): ").strip().lower()
        if answer == "да":
            return []
        sys.exit()
        
    except UnicodeDecodeError:
        print("Некорректная кодировка файла. Ожидается UTF-8.")
        sys.exit(1)
    
    if not isinstance(data, list):
        print("Неверный формат данных. Ожидается список задач.")
        sys.exit(1)
        
    loaded_tasks = []
    
    for number, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            print(f"Ошибка: запись #{number} должна быть словарем.")
            sys.exit(1)
            
        try:
            task = Task.from_dict(item)
            
        except (ValueError, TypeError) as error:
            print(f"Не удалось загрузить задачу #{number}. {error}")
            sys.exit(1)
            
        loaded_tasks.append(task)
        
    print("Файл данных загружен успешно.\n")
    return loaded_tasks
            
