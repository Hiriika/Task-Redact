from datetime import datetime
from math import isfinite

# менеджер задач

# Для работы важно грамотно распределять задачи, вручную на бумаге или
# в текстовом файле отслеживать задачи очень сложно и не удобно.
# Программа должна автоматизировать процесс отслеживания задач и их
# редактирование.
#
# Продукт: менеджер задач
# Основная сущность: задачи
# Характеристики:
# 1. название
# 2. описание
# 3. дата начала
# 4. статус выполнения
# 5. статус приоритета
# 6. категория
# 7. срок выполнения


# V 0.6
def main():

    print("===TASK REDACT V0.6===")
    print("Автор: Тулупов Кирилл\n")

    menu = [
        "1. Создать задачу",
        "2. Показать все задачи",
        "3. Показать категории",
        "4. Поиск задачи",
        "5. Фильтрация",
        "6. Статистика",
        "7. Удалить",
        "8. Очистить список",
        "0. Завершить работу",
    ]

    tasks = []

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
        choice = input("\nВведите от 0 до 7: ")

        match choice:

            #############################################

            case "1":  # создать задачу
                print()
                for i in range(20):
                    print("-", end="")
                print("\n\n===Создание новой задачи===\n")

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
                    category = input("Введите категорию: ")  # str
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
                        task["date_start"] = datetime.strptime(
                            date_start, "%d.%m.%Y"
                        ).date()
                        break
                    except ValueError:
                        print(
                            "Ошибка: Введите существующую дату строго в формате ДД.ММ.ГГГГ"
                        )

                # срок выполнения
                while True:
                    try:
                        timeline = float(input("Введите срок выполнения в часах:"))  # float
                    except ValueError:
                        print("Ошибка: введите целое или дробное число")
                        continue
                    
                    if isfinite(timeline) and timeline >= 0:
                        task["timeline"] = timeline
                        break
                    print("Срок не может быть отрицательным")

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

                tasks.append(task)

            #############################################

            case "2":  # показать все задачи
                print()
                for i in range(20):
                    print("-", end="")
                    
                print("\n\n===Список задач===")
                if not tasks:
                    print("Ничего не найдено")
                    continue
                i = 1
                for task in tasks:
                    print(f"\n{i}. задача")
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
            
            case "3": # показать категории
                print()
                for i in range(20):
                    print("-", end="")
                print("\n\n===Список категорий===")
                
                categories = set()
                for task in tasks:
                    categories.add(task["category"])
                
                if not categories:
                    print("Ничего не найдено")
                    continue
                
                for category in categories:
                    print(category)             
                
            #############################################

            case "4":  # поиск задачи
                print()
                for i in range(20):
                    print("-", end="")

                while True:
                    print("\n\n===Поиск задачи===\n")
                    search = input("Введите название, описание или номер задачи (Enter для выхода): ").strip().lower()
                    
                    if not search:
                        break
                    
                    found = False
                    # поиск по номеру
                    if search.isdecimal():
                        num = int(search)
                        if 1 <= num <= len(tasks):
                            task = tasks[num - 1]
                            
                            print(f"\nНайдена задача № {num}: ")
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
                                
                                print(f"\nНайдена задача № {num}: ")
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

            #############################################
            
            case "5": # фильтрация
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
                                            print(f"\nНайдена задача № {num}: ")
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
                                case "2":
                                    found = False
                                    for num, task in enumerate(tasks, start=1):
                                        if task["status"].lower() == "к выполнению":
                                            print(f"\nНайдена задача № {num}: ")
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
                                    found = False
                                    for num, task in enumerate(tasks, start=1):
                                        if task["status"].lower() == "в разработке":
                                            print(f"\nНайдена задача № {num}: ")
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
                                case "4":
                                    found = False
                                    for num, task in enumerate(tasks, start=1):
                                        if task["status"].lower() == "на проверке":
                                            print(f"\nНайдена задача № {num}: ")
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
                                case "5":
                                    found = False
                                    for num, task in enumerate(tasks, start=1):
                                        if task["status"].lower() == "готово":
                                            print(f"\nНайдена задача № {num}: ")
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
                                case _:
                                    print("Не известная команда")                                                   
                    case "2":
                        found = False
                        search = input("\nВведите категорию (Enter для выхода):").strip().lower()
                        if not search:
                            continue
                        for num, task in enumerate(tasks, start=1):
                            if search in task["category"].lower().strip():
                                print(f"\nНайдена задача № {num}: ")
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
                                    print(f"\nНайдена задача № {num}: ")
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
                                    print(f"\nНайдена задача № {num}: ")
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
                    case _:
                        print("\nНеизвестная команда")
            
            #############################################

            case "6":  # статистика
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
                
                print(f"Количество задач: {len(tasks)}")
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

            case "7":  # удалить
                if not tasks:
                    print("Список пуст")
                else:
                    for i, task in enumerate(tasks, start=1):
                        print(f"{i}. {task}")
                    try:
                        number = int(input("Введите номер для удаления:"))
                    except ValueError:
                        print("Ошибка: Введите целое число")
                        continue
                    if 1 <= number <= len(tasks):
                        deleted = tasks.pop(number - 1)
                        print(f"Удалено: {deleted}")
                    else:
                        print("Такого номера нет")

            #############################################

            case "8":  # очистить список
                tasks.clear()
                print("Список очищен")

            #############################################

            case "0":  # выход
                break

            case _:
                print("Не известная команда")


if __name__ == "__main__":
    main()
