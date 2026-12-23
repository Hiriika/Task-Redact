"""Загрузка данных из JSON и сохранение в JSON"""
import json
import sys

def save_data(tasks):
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)
    print("\nСохранено")
    
def load_data():
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            data = json.load(file)
            required_field = {
                "title", "category", "description", "date_start", "timeline",
                "priority", "priority_name", "complexity", "complexity_name", "status",  
            }
            if not isinstance(data, list) or any(
                not isinstance(task, dict) or not required_field.issubset(task)
                for task in data
            ):
                print("Неверный формат данных. Ожидается список задач со всеми полями.")
                sys.exit(1)
            print("Файл данных загружен успешно.\n\n")
            return data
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
            
