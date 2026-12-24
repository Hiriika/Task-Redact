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
            required_field = {
                "title", "category", "description", "date_start", "timeline",
                "priority", "priority_name", "complexity", "complexity_name", "completed", "status",  
            }
            if not isinstance(data, list) or any(
                not isinstance(task, dict) or set(task) != required_field
                for task in data
            ):
                print("Неверный формат данных. Ожидается список задач со всеми полями.")
                sys.exit(1)
            loaded_tasks = []
            
            for number, item in enumerate(data, start=1):
                try:
                    loaded_tasks.append(Task.from_dict(item))
                except ValueError as error:
                    print(f"Не удалось загрузить задачу #{number}. {error}")
                    sys.exit(1)
            print("Файл данных загружен успешно.\n\n")
            return loaded_tasks
    except FileNotFoundError:
        print("Файл данных не найден либо он пустой.")
        print("Создан новый список.\n\n")
        return []
    except json.JSONDecodeError:
        print("Файл поврежден либо некорректен.")
        defend = input("Если продолжить файл будет перезаписан, продолжить? (да/нет).\n\n")
        if defend.lower().strip() == "да":
            return []
        else:
            sys.exit()
    except UnicodeDecodeError:
        print("Не корректная кодировка")
        sys.exit(1)
            
