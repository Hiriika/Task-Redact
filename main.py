from datetime import datetime
from math import isfinite
import json
import sys

#########################################################

def save_data():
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
                not isinstance(tasks, dict) or not required_field.issubset(task)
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

def white_space():
    print()
    for i in range(20):
        print("-", end="")

def show_matching_tasks(matches):
    found = False
    for num, task in enumerate(tasks, start=1):
        if matches(task):
            show_task(num, task)
            found = True
    if not found:
        print("\nНичего не найдено")

def show_task(num, task):
    print(f"\n# {num}: ")
    print(f"Категория: {task['category']}")
    print(f"Название: {task['title']}")
    print(f"Описание: {task['description']}")
    print(f"Дата начала: {task['date_start']}")
    print(f"Срок выполнения: {task['timeline']}")
    print(f"Приоритет: {task['priority']} ({task['priority_name']})")
    print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
    print(f"Статус: {task['status']}")

def task_exist(title, category, exclude=None):
    title = title.strip().lower()
    category = category.strip().lower()
    return any(
        task is not exclude
        and task["title"].strip().lower() == title
        and task["category"].strip().lower() == category
        for task in tasks
    )

def read_date():
    while True:
        value = input("Введите дату начала (ДД.ММ.ГГГГ): ")  # str
        try:
            datetime.strptime(value, "%d.%m.%Y")
        except ValueError:
            print("Ошибка: Введите существующую дату строго в формате ДД.ММ.ГГГГ")
            continue
        return value

def read_timeline():
    while True:
        try:
            value = float(input("Введите срок выполнения в часах: "))  # float
        except ValueError:
            print("Ошибка: Введите целое или дробное число")
            continue
        
        if isfinite(value) and value >= 0:
            return value
        print("Ошибка: Введите конечное неотрицательное число")

def read_int_in_range(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Ошибка: Введите целое число")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Ошибка: Число должно быть от {minimum} до {maximum}")

def get_priority_name(priority):
    if priority == 5:
        return "критический"
    if priority >= 3:
        return "средний"
    return "низкий"

def get_complexity_name(complexity):
    if complexity >= 9:
        return "очень сложная"
    if complexity >= 7:
        return "сложная"
    if complexity >= 4:
        return "нормальная"
    return "легкая"

def add_task():
    white_space()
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
        category = input("\nВведите категорию: ")
        if not category.strip():
            print("Категория не может быть пустой")
        else:
            task["category"] = category
            break

    # заголовок
    while True:
        title = input("Введите название задачи: ")
        if not title.strip():
            print("Название не может быть пустым")
        elif task_exist(title, category):
            print("Задача с таким названием уже есть в этой категории")
        else:
            task["title"] = title
            break

    # описание
    task["description"] = input("Введите описание: ").strip() or "Пусто"

    # дата начала
    task["date_start"] = read_date()

    # срок выполнения
    task["timeline"] = read_timeline()

    # приоритет
    priority = read_int_in_range("Введите приоритет от 1 до 5", 1, 5)
    task["priority"] = priority
    task["priority_name"] = get_priority_name(priority)

    # сложность
    complexity = read_int_in_range("Введите сложность от 1 до 10", 1, 10)
    task["complexity"] = complexity
    task["complexity_name"] = get_complexity_name(complexity)
    
    tasks.append(task)
    save_data()

def edit_task():
    white_space()
    if not tasks:
        print("\n\nСписок пуст")
        return
    
    print("\n\n===Редактирование===")
    for num, task in enumerate(tasks, start=1):
        show_task(num, task)
        
    while True:
        number_input = input("\nВведите номер для редактирования(Enter для выхода):").strip()
        
        if not number_input:
            break
        
        try:
            number = int(number_input)
        except ValueError:
            print("\nОшибка: Введите целое число")
            continue
        
        if not 1 <= number <= len(tasks):
            print("\nОшибка: Такого номера несуществует")
            continue
        
        selected_task = tasks[number - 1]
        
        print("""\n
            1 Категория
            2. Название")
            3. Описание")
            4. Дата начала")
            5. Срок выполнения")
            6. Приоритет")
            7. Сложность")
            8. Статус
        """)
        print("\nЧто вы хотите поменять*")
        choice = input("Введите номер от 1 до 8(Enter для выхода): ")
        
        if not choice:
            break
        
        match choice:
            case "1": # категория
                new_category = input("\nВведите новую категорию: ").strip()  
                if not new_category:
                    print("Название не может быть пустым")
                    continue 
                if task_exist(selected_task["title"], new_category, exclude=selected_task):
                    print("Задача с таким названием уже есть в этой категории")
                    continue
                selected_task["category"] = new_category
                
            case "2": # название
                new_title = input("\nВведите новое название: ").strip()
                if not new_title:
                    print("Название не может быть пустым")
                    continue
                if task_exist(new_title, selected_task["category"], exclude=selected_task):
                    print("Задача с таким названием уже есть в этой категории")
                    continue
                selected_task["title"] = new_title
                
            case "3": # описание
                new_description = input("\nВведите новое описание: ").strip()
                selected_task["description"] = new_description or "Пусто"
                
            case "4": # дата начала
                selected_task["date_start"] = read_date()
                
            case "5": # срок выполнения
                selected_task["timeline"] = read_timeline()
                                            
            case "6": # приоритет
                priority = read_int_in_range("Введите приоритет от 1 до 5: ", 1, 5)
                selected_task["priority"] = priority
                selected_task["priority_name"] = get_priority_name(priority)
                
            case "7": # сложность
                complexity = read_int_in_range("Введите сложность от 1 до 10: ", 1, 10)
                selected_task["complexity"] = complexity
                selected_task["complexity_name"] = get_complexity_name(complexity)
                
            case "8": # статус

                for number, status in enumerate(STATUSES, start=1):
                    print(f"{number}. {status}")

                choice = input("Выберите статус (Enter для выхода): ").strip()
                if not choice:
                    continue
                
                try:
                    number = int(choice)
                except ValueError:
                    print("Введите номер статуса")
                    continue
                
                if not 1 <= number <= len(STATUSES):
                    print("Такого статуса нет")
                    continue
                
                status = STATUSES[number - 1]
                selected_task["status"] = status
                selected_task["completed"] = status == "Готово"
                
            case _:
                print("\nОшибка: Не корректная команда")
                continue  
        save_data()                                                                  

def show_all():
    white_space() 
    print("\n\n===Список задач===")
    if not tasks:
        print("Ничего не найдено")
        return
    for num, task in enumerate(tasks, start=1):
        show_task(num, task)
        if task["priority"] == 5 and task["timeline"] < 5:
            print("!!!Критически важная задача!!!")

def find_task():
    white_space()
    while True:
        print("\n\n===Поиск задачи===")
        search = input("\nВведите название, описание или номер задачи (Enter для выхода): ").strip().lower()
        if not search:
            break
        # поиск по номеру
        if search.isdecimal():
            num = int(search)
            if 1 <= num <= len(tasks):
                task = tasks[num - 1]
                show_task(num, task)
            else:
                print("\nНичего не найдено")
        # поиск по названию или описании
        else:
            show_matching_tasks(lambda task: (search in task["title"].lower() or search in task["description"].lower()))

def filter_task():
    white_space()
    print("\n\n===Фильтрация===\n")
    print("""
        1. Показать по статусу
        2. Показать по категории
        3. Показать приоритету
        4. Показать по сложности 
    """)
    choice = input("\nВведите от 1 до 4 (Enter для выхода): ")
    if not choice:
        return
    
    match choice:
        # по статусу
        case "1":
            while True:
                for num, status in enumerate(STATUSES, start=1):
                    print(f"{num}. {status}")
                    
                choice = input("\nВыберите статус (Enter для выхода): ").strip()
                if not choice:
                    break
                
                try:
                    number = int(choice)
                except ValueError:
                    print("\nВведите номер статуса")
                    continue
                
                if not 1 <= number <= len(STATUSES):
                    print("\nТакого статуса нет")
                    continue
                
                status = STATUSES[number - 1]
                show_matching_tasks(lambda task: task["status"].lower() == status.lower())
                 
        # по категории                                                          
        case "2":
            while True:
                search = input("\nВведите категорию (Enter для выхода):").strip().lower()
                if not search:
                    break
                show_matching_tasks(lambda task: search in task["category"].strip().lower())
                
        # по приоритету и сложности
        case "3" | "4":
            if choice == "3":
                field = "priority"
                label = "приоритет"
                maximum = 5
            else:
                field = "complexity"
                label = "сложность"
                maximum = 10
            while True:
                search = input(f"Введите {label} от 1 до {maximum} (Enter для выхода): ").strip()
                if not search:
                    break
                try:
                    value = int(search)
                except ValueError:
                    print("Ошибка: Введите целое число")
                    continue
                if not 1 <= value <= maximum:
                    print(f"Ошибка: Число должно быть от 1 до {maximum}")
                    continue
                show_matching_tasks(lambda task: task[field] == value)
                    
        case _:
            print("\nОшибка: Не корректная команда")

def show_statistics():
    white_space()
    print("\n\n===Статистика===")
    
    statuses = dict.fromkeys(STATUSES, 0)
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

def delete_task():
    white_space()
    if not tasks:
        print("\n\nСписок пуст")
    else:
        while True:
            print("\n\n===Удалить===")
            print("""\n
                1. Удалить все
                2. Удалить выбранную задачу
                """)
            choice = input("Введите от 1 до 2(Enter для выхода)")
            
            if not choice:
                break
            
            match choice:
                case "1":
                    tasks.clear()
                    save_data()
                    print("\nСписок очищен")
                    break
                case "2":
                    for num, task in enumerate(tasks, start=1):
                        show_task(num, task)
                    try:
                        number = int(input("\nВведите номер для удаления:"))
                    except ValueError:
                        print("Ошибка: Введите целое число")
                        continue
                    
                    if not 1 <= number <= len(tasks):
                        print("Ошибка: Такого номера несуществует")
                        continue
                    
                    deleted = tasks.pop(number - 1)
                    save_data()
                    print(f"Удалена задача: \"{deleted["title"]}\" из категории: \"{deleted["category"]}\"")
                    
                case _:
                    print("\nОшибка: Не известная команда")

#########################################################

tasks = load_data()
STATUSES = (
    "Бэклог",
    "К выполнению",
    "В разработке",
    "На проверке",
    "Готово"
)

#########################################################

def main():

    print("===TASK REDACT V0.7===")
    print("Автор: Тулупов Кирилл\n")

    user_name = input("Введите ваше имя: ")
    print(f"Здравствуйте,  {user_name}!")

    while True:
        white_space()
        print("""\n\n
            1. Создать
            2. Редактировать
            3. Показать все
            4. Поиск
            5. Фильтр
            6. Статистика
            7. Удалить
            8. Сохранить
            0. Выход
        """)
        choice = input("\nВведите от 0 до 8: ")

        match choice:

            case "1":  # создать задачу
                add_task()    
            case "2": # редактировать задачу
                edit_task()
            case "3":  # показать все задачи
                show_all()
            case "4":  # поиск задачи
                find_task()         
            case "5": # фильтрация
                filter_task()            
            case "6":  # статистика
                show_statistics()
            case "7":  # удалить
                delete_task()              
            case "8":  # Сохранить
                save_data()                
            case "0":  # выход
                save_data()
                break
            case _:
                print("\nОшибка: Не корректная команда")

if __name__ == "__main__":
    main()
