from datetime import datetime
from math import isfinite
import json
import sys

menu = [
        "1. Создать",
        "2. Редактировать",
        "3. Показать все",
        "4. Категории",
        "5. Поиск",
        "6. Фильтр",
        "7. Статистика",
        "8. Удалить",
        "9. Сохранить",
        "0. Выход",
    ]

def save_data():
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)
        
def load_data():
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            data = json.load(file)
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

tasks = load_data()

def main():

    print("===TASK REDACT V0.7===")
    print("Автор: Тулупов Кирилл\n")

    user_name = input("Введите ваше имя: ")
    print(f"Здравствуйте,  {user_name}!")

    #########################################################

    while True:
        print()
        for i in range(20):
            print("-", end="")
        print()
        print()

        for item in menu:
            print(item)
        choice = input("\nВведите от 0 до 9: ")

        match choice:

            #############################################

            case "1":  # создать задачу
                print()
                for i in range(20):
                    print("-", end="")
                print("\n\n===Создание новой задачи===")

                task = {
                    "category": "",
                    "title": "",
                    "description": "",
                    "date_start": None,
                    "timeline": 0,
                    "priority": 0,
                    "complexity": 0,
                    "priority_name": "",
                    "complexity_name": "",
                    "completed": False,
                    "status": "Бэклог"
                }

                # категория
                while True:
                    category = input("\nВведите категорию: ")  # str
                    if not category.strip():
                        print("Категория не может быть пустой")
                    else:
                        task["category"] = category
                        break

                # заголовок
                while True:
                    title = input("Введите название задачи: ")  # str
                    if not title.strip():
                        print("Название не может быть пустым")
                    elif any(task["title"].strip().lower() == title.strip().lower() 
                             and task["category"].strip().lower() == category.strip().lower() 
                             for task in tasks):
                        print("Такое название уже существует")
                    else:
                        task["title"] = title
                        break

                # описание
                while True:
                    description = input("Введите описание: ")  # str
                    if not description.strip():
                        task["description"] = "Пусто"
                        break
                    task["description"] = description
                    break

                # дата начала
                while True:
                    date_start = input("Введите дату начала (ДД.ММ.ГГГГ): ")  # str
                    try:
                        datetime.strptime(date_start, "%d.%m.%Y")
                        task["date_start"] = date_start
                        break
                    except ValueError:
                        print("Ошибка: Введите существующую дату строго в формате ДД.ММ.ГГГГ")

                # срок выполнения
                while True:
                    try:
                        timeline = float(input("Введите срок выполнения в часах: "))  # float
                    except ValueError:
                        print("Ошибка: введите целое или дробное число")
                        continue
                    
                    if isfinite(timeline) and timeline >= 0:
                        task["timeline"] = timeline
                        break
                    print("Ошибка: Введите конечное неотрицательное число")

                # приоритет
                while True:
                    try:
                        priority = int(input("Введите приоритет задачи от 1 до 5: "))  # int
                    except ValueError:
                        print("Ошибка: введите целое число")
                        continue
                    
                    if 1 <= priority <= 5:
                        task["priority"] = priority
                        task["priority_name"] = (
                            "критический"
                            if priority == 5
                            else "средний" if priority > 2 else "низкий"
                        )
                        break
                    print("Ошибка: приоритет должен быть от 1 до 5")

                # сложность
                while True:
                    try:
                        complexity = int(input("Введите сложность задачи от 1 до 10: "))
                    except ValueError:
                        print("Ошибка: введите целое число")
                        continue
                    
                    if 1 <= complexity <= 10:
                        task["complexity"] = complexity
                        task["complexity_name"] = (
                            "очень сложная"
                            if complexity > 8
                            else (
                                "сложная"
                                if complexity > 6
                                else "нормальная" if complexity > 3 else "легкая"
                            )
                        )
                        break
                    print("Ошибка: сложность должна быть от 1 до 10")
                
                print("\nЗадача создана")
                tasks.append(task)
                save_data()

            #############################################
            
            case "2": # редактировать задачу
                print()
                for i in range(20):
                    print("-", end="")
                if not tasks:
                    print("\n\nСписок пуст")
                else:
                    print("\n\n===Редактирование===")
                    for num, task in enumerate(tasks, start=1):
                        print(f"\n# {num}: ")
                        print(f"Категория: {task['category']}")
                        print(f"Название: {task['title']}")
                        print(f"Описание: {task['description']}")
                        print(f"Дата начала: {task['date_start']}")
                        print(f"Срок выполнения: {task['timeline']}")
                        print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                        print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                        print(f"Статус: {task['status']}")
                    while True:
                        number_input = input("\nВведите номер для редактирования(Enter для выхода):").strip()
                        if not number_input:
                            break
                        try:
                            number = int(number_input)
                        except ValueError:
                            print("\nОшибка: Введите целое число")
                            continue
                        
                        if 1 <= number <= len(tasks):
                            selected_task = tasks[number - 1]
                            
                            print("\n1 Категория")
                            print("2. Название")
                            print("3. Описание")
                            print("4. Дата начала")
                            print("5. Срок выполнения")
                            print("6. Приоритет")
                            print("7. Сложность")
                            print("8. Статус")
                            print("\nЧто вы хотите поменять*")
                            redact_choice = input("Введите номер от 1 до 8(Enter для выхода): ")
                            
                            if not redact_choice:
                                break
                            
                            match redact_choice:
                                case "1": # категория
                                    new_category = input("\nВведите новую категорию: ").strip()
                                    
                                    if not new_category:
                                        print("Название не может быть пустым")
                                        continue
                                    
                                    if any(
                                        other is not selected_task
                                        and other["title"].strip().lower() == selected_task["title"].strip().lower()
                                        and other["category"].strip().lower() == new_category.lower()
                                        for other in tasks
                                    ):
                                        print("Задача с таким названием уже есть в этой категории")
                                        continue
                                    selected_task["category"] = new_category
                                    
                                case "2": # название
                                    new_title = input("\nВведите новое название: ").strip()

                                    if not new_title:
                                        print("Название не может быть пустым")
                                        continue
                                    
                                    if any(
                                        other is not selected_task
                                        and other["title"].strip().lower() == new_title.lower()
                                        and other["category"].strip().lower() == selected_task["category"].strip().lower()
                                        for other in tasks
                                    ):
                                        print("Такое название уже существует в этой категории")
                                        continue
                                    selected_task["title"] = new_title
                                    
                                case "3": # описание
                                    new_description = input("\nВведите новое описание: ").strip()
                                    selected_task["description"] = new_description or "Пусто"
                                    
                                case "4": # дата начала
                                    new_date = input("\nВведите дату начала (ДД.ММ.ГГГГ): ").strip()
                                    try:
                                        datetime.strptime(new_date, "%d.%m.%Y")
                                    except ValueError:
                                        print("Введите существующую дату в формате ДД.ММ.ГГГГ")
                                        continue
                                    selected_task["date_start"] = new_date
                                    
                                case "5": # срок выполнения
                                    try:
                                        new_timeline = float(input("\nВведите срок в часах: "))
                                    except ValueError:
                                        print("Введите целое или дробное число")
                                        continue

                                    if not isfinite(new_timeline) or new_timeline < 0:
                                        print("Введите конечное неотрицательное число")
                                        continue
                                    selected_task["timeline"] = new_timeline
                                                                
                                case "6": # приоритет
                                    try:
                                        new_priority = int(input("\nВведите приоритет от 1 до 5: "))
                                    except ValueError:
                                        print("Введите целое число")
                                        continue

                                    if not 1 <= new_priority <= 5:
                                        print("Приоритет должен быть от 1 до 5")
                                        continue

                                    selected_task["priority"] = new_priority
                                    selected_task["priority_name"] = (
                                        "критический" if new_priority == 5
                                        else "средний" if new_priority > 2
                                        else "низкий"
                                    )
                                    
                                case "7": # сложность
                                    try:
                                        new_complexity = int(input("\nВведите сложность от 1 до 10: "))
                                    except ValueError:
                                        print("Введите целое число")
                                        continue

                                    if not 1 <= new_complexity <= 10:
                                        print("Сложность должна быть от 1 до 10")
                                        continue

                                    selected_task["complexity"] = new_complexity
                                    selected_task["complexity_name"] = (
                                        "очень сложная" if new_complexity > 8
                                        else "сложная" if new_complexity > 6
                                        else "нормальная" if new_complexity > 3
                                        else "легкая"
                                    )
                                    
                                case "8": # статус
                                    statuses = {
                                        "1": "Бэклог",
                                        "2": "К выполнению",
                                        "3": "В разработке",
                                        "4": "На проверке",
                                        "5": "Готово",
                                    }

                                    for key, status in statuses.items():
                                        print(f"{key}. {status}")

                                    status_choice = input("Выберите статус: ").strip()

                                    if status_choice not in statuses:
                                        print("Неизвестный статус")
                                        continue

                                    selected_task["status"] = statuses[status_choice]
                                    selected_task["completed"] = selected_task["status"] == "Готово"
                                    
                                case _:
                                    print("\nОшибка: Не корректная команда")
                                    continue  
                            save_data()
                            print("\nИзменения сохранены")                                                                    
                        else:
                            print("\nОшибка: Такого номера несуществует")
            
            #############################################

            case "3":  # показать все задачи
                print()
                for i in range(20):
                    print("-", end="")
                    
                print("\n\n===Список задач===")
                if not tasks:
                    print("Ничего не найдено")
                    continue
                i = 1
                for task in tasks:
                    print(f"\n# {i}.")
                    i += 1
                    print(f"Категория: {task['category']}")
                    print(f"Название: {task['title']}")
                    print(f"Описание: {task['description']}")
                    print(f"Дата начала: {task['date_start']}")
                    print(f"Срок выполнения: {task['timeline']}")
                    print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                    print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                    print(f"Статус: {task['status']}")
                    if task["priority"] == 5 and task["timeline"] < 5:
                        print("!!!Критически важная задача!!!")
                i = 1
                
            #############################################
            
            case "4": # показать категории
                print()
                for i in range(20):
                    print("-", end="")
                print("\n\n===Список категорий===")
                
                categories = set()
                for task in tasks:
                    categories.add(task["category"])
                
                if not categories:
                    print("\nНичего не найдено")
                    continue
                
                for category in categories:
                    print(category)             
                
            #############################################

            case "5":  # поиск задачи
                print()
                for i in range(20):
                    print("-", end="")

                while True:
                    print("\n\n===Поиск задачи===")
                    search = input("\nВведите название, описание или номер задачи (Enter для выхода): ").strip().lower()
                    
                    if not search:
                        break
                    
                    found = False
                    # поиск по номеру
                    if search.isdecimal():
                        num = int(search)
                        if 1 <= num <= len(tasks):
                            task = tasks[num - 1]
                            
                            print(f"\n# {num}: ")
                            print(f"Категория: {task['category']}")
                            print(f"Название: {task['title']}")
                            print(f"Описание: {task['description']}")
                            print(f"Дата начала: {task['date_start']}")
                            print(f"Срок выполнения: {task['timeline']}")
                            print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                            print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                            print(f"Статус: {task['status']}")
                            found = True
                    # поиск по названию или описании
                    else:
                        for num, task in enumerate(tasks, start=1):
                            if (search in task["title"].lower().strip() or
                                search in task["description"].lower().strip()):
                                
                                print(f"\n# {num}: ")
                                print(f"Категория: {task['category']}")
                                print(f"Название: {task['title']}")
                                print(f"Описание: {task['description']}")
                                print(f"Дата начала: {task['date_start']}")
                                print(f"Срок выполнения: {task['timeline']}")
                                print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                print(f"Статус: {task['status']}")
                                found = True
                    if not found:
                        print("\nНичего не найдено")          

            #############################################
            
            case "6": # фильтрация
                print()
                for i in range(20):
                    print("-", end="")
                print("\n\n===Фильтрация===\n")
                print("1. Показать по статусу")
                print("2. Показать по категории")
                print("3. Показать приоритету")
                print("4. Показать по сложности")
                filter_choice = input("\nВведите от 1 до 4 (Enter для выхода): ")
                if not filter_choice:
                    continue
                
                match filter_choice:
                    case "1":
                        while True:
                            print("\n1. Бэклог")
                            print("2. К выполнению")
                            print("3. В разработке")
                            print("4. На проверке")
                            print("5. Готово")
                            status_choice = input("\nВведите от 1 до 5 (Enter для выхода): ")
                            if not status_choice:
                                break
                            match status_choice:
                                case "1":
                                    found = False
                                    for num, task in enumerate(tasks, start=1):
                                        if task["status"].lower() == "бэклог":
                                            print(f"\n# {num}: ")
                                            print(f"Категория: {task['category']}")
                                            print(f"Название: {task['title']}")
                                            print(f"Описание: {task['description']}")
                                            print(f"Дата начала: {task['date_start']}")
                                            print(f"Срок выполнения: {task['timeline']}")
                                            print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                            print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                            print(f"Статус: {task['status']}")
                                            found = True 
                                    if not found:
                                        print("\nНичего не найдено")                                         
                                case "2":
                                    found = False
                                    for num, task in enumerate(tasks, start=1):
                                        if task["status"].lower() == "к выполнению":
                                            print(f"\n# {num}: ")
                                            print(f"Категория: {task['category']}")
                                            print(f"Название: {task['title']}")
                                            print(f"Описание: {task['description']}")
                                            print(f"Дата начала: {task['date_start']}")
                                            print(f"Срок выполнения: {task['timeline']}")
                                            print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                            print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                            print(f"Статус: {task['status']}")
                                            found = True
                                    if not found:
                                        print("\nНичего не найдено")  
                                case "3":
                                    found = False
                                    for num, task in enumerate(tasks, start=1):
                                        if task["status"].lower() == "в разработке":
                                            print(f"\n# {num}: ")
                                            print(f"Категория: {task['category']}")
                                            print(f"Название: {task['title']}")
                                            print(f"Описание: {task['description']}")
                                            print(f"Дата начала: {task['date_start']}")
                                            print(f"Срок выполнения: {task['timeline']}")
                                            print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                            print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                            print(f"Статус: {task['status']}")
                                            found = True
                                    if not found:
                                        print("\nНичего не найдено")  
                                case "4":
                                    found = False
                                    for num, task in enumerate(tasks, start=1):
                                        if task["status"].lower() == "на проверке":
                                            print(f"\n# {num}: ")
                                            print(f"Категория: {task['category']}")
                                            print(f"Название: {task['title']}")
                                            print(f"Описание: {task['description']}")
                                            print(f"Дата начала: {task['date_start']}")
                                            print(f"Срок выполнения: {task['timeline']}")
                                            print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                            print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                            print(f"Статус: {task['status']}")
                                            found = True
                                    if not found:
                                        print("\nНичего не найдено")                         
                                case "5":
                                    found = False
                                    for num, task in enumerate(tasks, start=1):
                                        if task["status"].lower() == "готово":
                                            print(f"\n# {num}: ")
                                            print(f"Категория: {task['category']}")
                                            print(f"Название: {task['title']}")
                                            print(f"Описание: {task['description']}")
                                            print(f"Дата начала: {task['date_start']}")
                                            print(f"Срок выполнения: {task['timeline']}")
                                            print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                            print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                            print(f"Статус: {task['status']}")
                                            found = True
                                    if not found:
                                        print("\nНичего не найдено")  
                                case _:
                                    print("\nНе известная команда")                                                   
                    case "2":
                        found = False
                        search = input("\nВведите категорию (Enter для выхода):").strip().lower()
                        if not search:
                            continue
                        for num, task in enumerate(tasks, start=1):
                            if search in task["category"].lower().strip():
                                print(f"\n# {num}: ")
                                print(f"Категория: {task['category']}")
                                print(f"Название: {task['title']}")
                                print(f"Описание: {task['description']}")
                                print(f"Дата начала: {task['date_start']}")
                                print(f"Срок выполнения: {task['timeline']}")
                                print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                print(f"Статус: {task['status']}")
                                found = True
                        if not found:
                            print("Ничего не найдено")
                    case "3":
                        search = input("\nВведите приоритет от 1 до 5(Enter для выхода): ")
                        if not search:
                            continue
                        found = False
                        if search.isdecimal() and 1 <= int(search) <= 5:
                            priority = int(search)
                            for num, task in enumerate(tasks, start=1):
                                if priority == task["priority"]:
                                    print(f"\n# {num}: ")
                                    print(f"Категория: {task['category']}")
                                    print(f"Название: {task['title']}")
                                    print(f"Описание: {task['description']}")
                                    print(f"Дата начала: {task['date_start']}")
                                    print(f"Срок выполнения: {task['timeline']}")
                                    print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                    print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                    print(f"Статус: {task['status']}")
                                    found = True
                            if not found:
                                print("Ничего не найдено")  
                        else:
                            print("Не корректная команда")                                    
                            
                    case "4":
                        search = input("\nВведите сложность от 1 до 10(Enter для выхода): ")
                        if not search:
                            continue
                        found = False
                        if search.isdecimal() and 1 <= int(search) <= 10:
                            complexity = int(search)
                            for num, task in enumerate(tasks, start=1):
                                if complexity == task["complexity"]:
                                    print(f"\n# {num}: ")
                                    print(f"Категория: {task['category']}")
                                    print(f"Название: {task['title']}")
                                    print(f"Описание: {task['description']}")
                                    print(f"Дата начала: {task['date_start']}")
                                    print(f"Срок выполнения: {task['timeline']}")
                                    print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                    print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                    print(f"Статус: {task['status']}")
                                    found = True
                            if not found:
                                print("Ничего не найдено")
                        else:
                            print("Ошибка: Не корректная команда") 
                    case _:
                        print("\nОшибка: Не корректная команда")
            
            #############################################

            case "7":  # статистика
                print()
                for i in range(20):
                    print("-", end="")
                print("\n\n===Статистика===")
                
                statuses = {
                    "Бэклог": 0,
                    "К выполнению": 0,
                    "В разработке": 0,
                    "На проверке": 0,
                    "Готово": 0,
                }
                categories = {}
                
                for task in tasks:
                    status = task["status"]
                    category = task["category"].strip()
                    
                    if status in statuses:
                        statuses[status] += 1
                    if category in categories:
                        categories[category] += 1
                    else: 
                        categories[category] = 1
                
                if not tasks:
                    print("\nКоличество задач: Пусто")
                else:
                    print(f"\nКоличество задач: {len(tasks)}")
                print("Статус:")
                for status, count in statuses.items():
                    print(f"{status}: {count}")
                print("Категории:")
                if categories:
                    for category, count in categories.items():
                        print(f"{category}: {count}")
                else:
                    print("Пусто")

            #############################################

            case "8":  # удалить
                print()
                for i in range(20):
                    print("-", end="")
                if not tasks:
                    print("\n\nСписок пуст")
                else:
                    while True:
                        print("\n\n===Удалить===")
                        print("\n1. Удалить все")
                        print("\n2. Удалить выбранную задачу")
                        delete_choice = input("Введите от 1 до 2(Enter для выхода)")
                        
                        if not delete_choice:
                            break
                        
                        match delete_choice:
                            case "1":
                                tasks.clear()
                                save_data()
                                print("\nСписок очищен")
                                break
                            case "2":
                                for num, task in enumerate(tasks, start=1):
                                    print(f"\n# {num}: ")
                                    print(f"Категория: {task['category']}")
                                    print(f"Название: {task['title']}")
                                    print(f"Описание: {task['description']}")
                                    print(f"Дата начала: {task['date_start']}")
                                    print(f"Срок выполнения: {task['timeline']}")
                                    print(f"Приоритет: {task['priority']} ({task['priority_name']})")
                                    print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
                                    print(f"Статус: {task['status']}")
                                try:
                                    number = int(input("\nВведите номер для удаления:"))
                                except ValueError:
                                    print("Ошибка: Введите целое число")
                                    continue
                                if 1 <= number <= len(tasks):
                                    deleted = tasks.pop(number - 1)
                                    print(f"Удалено: {deleted}")
                                else:
                                    print("Ошибка: Такого номера несуществует")
                            case _:
                                print("\nОшибка: Не известная команда")
                        save_data()
                    

            #############################################

            case "9":  # Сохранить
                save_data()
                print("\nСохранено")

            #############################################

            case "0":  # выход
                save_data()
                break

            case _:
                print("\nОшибка: Не корректная команда")


if __name__ == "__main__":
    main()
