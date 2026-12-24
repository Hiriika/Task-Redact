"""Добавление, просмотр, поиск, редактирование, удаление, фильтрация, статистика"""

from helpers import white_space, show_filtered_tasks, show_task, task_exist, read_date, read_timeline, read_int_in_range, get_priority_name, get_complexity_name
from storage import save_data
from algorithms import linear_search, find_first, sort_by_title, sort_by_priority, bubble_sort_priority

def add_task(tasks):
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
        elif task_exist(tasks, title, category):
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
    priority = read_int_in_range("Введите приоритет от 1 до 5: ", 1, 5)
    task["priority"] = priority
    task["priority_name"] = get_priority_name(priority)

    # сложность
    complexity = read_int_in_range("Введите сложность от 1 до 10: ", 1, 10)
    task["complexity"] = complexity
    task["complexity_name"] = get_complexity_name(complexity)
    
    tasks.append(task)
    save_data(tasks)

def edit_task(tasks, STATUSES):
    white_space()
    if not tasks:
        print("\n\nСписок пуст")
        return
    
    print("\n\n===Редактирование===")
    for num, task in enumerate(tasks, start=1):
        show_task(num, task)
        
    number_input = input("\nВведите номер для редактирования(Enter для выхода): ").strip()
    while True:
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
        
        print("\n1. Категория")
        print("2. Название")
        print("3. Описание")
        print("4. Дата начала")
        print("5. Срок выполнения")
        print("6. Приоритет")
        print("7. Сложность")
        print("8. Статус")

        print("\nЧто вы хотите поменять*")
        choice = input("Введите номер от 1 до 8 (Enter для выхода): ")
        
        if not choice:
            break
        
        match choice:
            case "1": # категория
                new_category = input("Введите новую категорию: ").strip()  
                if not new_category:
                    print("Название не может быть пустым")
                    continue 
                if task_exist(tasks, selected_task["title"], new_category, exclude=selected_task):
                    print("Задача с таким названием уже есть в этой категории")
                    continue
                selected_task["category"] = new_category
                
            case "2": # название
                new_title = input("Введите новое название: ").strip()
                if not new_title:
                    print("Название не может быть пустым")
                    continue
                if task_exist(tasks, new_title, selected_task["category"], exclude=selected_task):
                    print("Задача с таким названием уже есть в этой категории")
                    continue
                selected_task["title"] = new_title
                
            case "3": # описание
                new_description = input("Введите новое описание: ").strip()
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
                while True:
                    print()
                    for number, status in enumerate(STATUSES, start=1):
                        print(f"{number}. {status}")

                    choice = input("Выберите статус (Enter для выхода): ").strip()
                    if not choice:
                        break
                    
                    try:
                        number = int(choice)
                    except ValueError:
                        print("Ошибка: Введите номер статуса")
                        continue
                    
                    if not 1 <= number <= len(STATUSES):
                        print("Ошибка: Такого статуса нет")
                        continue
                    
                    status = STATUSES[number - 1]
                    selected_task["status"] = status
                    selected_task["completed"] = status == "Готово"
                
            case _:
                print("\nОшибка: Не корректная команда")
                continue  
        save_data(tasks)                                                                  

def show_all(tasks):
    white_space() 
    print("\n\n===Список задач===")
    if not tasks:
        print("Ничего не найдено")
        return
    for num, task in enumerate(tasks, start=1):
        show_task(num, task)

def find_task(tasks):
    white_space()
    while True:
        print("\n\n===Поиск задачи===")
        print("\n1. Найти первую подходящую задачу")
        print("2. Найти все подходящие задачи")
        
        choice = input("\nВыберите режим (Enter для выхода): ").strip()
        if not choice:
            return
        if choice not in ("1", "2"):
            print("Ошибка: такого режима нет")
            continue
        
        query = input("\nВведите название, описание или категорию: ").strip()
        if not query:
            continue
        
        if choice == "1":
            result, checks = find_first(tasks, query)
            if result is None:
                print("\nНичего не найдено")
            else:
                num, task = result
                show_task(num, task)
            print(f"\nПроверено элементов: {checks}")
        else:
            result, checks = linear_search(tasks, query)
            if not result:
                print("\nНичего не найдено")
            for num, task in result:
                show_task(num, task)
            print(f"\nНайдено: {len(result)}")
            print(f"Проверено элементов: {checks}")
            
def filter_task(tasks, STATUSES):
    while True:
        white_space()
        print("\n\n===Фильтрация===\n")
        print("1. Показать по статусу")
        print("2. Показать по категории")
        print("3. Показать приоритету")
        print("4. Показать по сложности") 
        choice = input("\nВведите от 1 до 4 (Enter для выхода): ")
        if not choice:
            break
        
        match choice:
            # по статусу
            case "1":
                while True:
                    print()
                    for num, status in enumerate(STATUSES, start=1):
                        print(f"{num}. {status}")
                        
                    choice = input("\nВыберите статус (Enter для выхода): ").strip()
                    if not choice:
                        break
                    
                    try:
                        number = int(choice)
                    except ValueError:
                        print("\nОшибка: Введите номер статуса")
                        continue
                    
                    if not 1 <= number <= len(STATUSES):
                        print("\nОшибка: Такого статуса нет")
                        continue
                    
                    status = STATUSES[number - 1]
                    show_filtered_tasks(tasks, lambda task: task["status"].lower() == status.lower())
                    
            # по категории                                                          
            case "2":
                while True:
                    search = input("\nВведите категорию (Enter для выхода):").strip().lower()
                    if not search:
                        break
                    show_filtered_tasks(tasks, lambda task: search in task["category"].strip().lower())
                    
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
                    search = input(f"\nВведите {label} от 1 до {maximum} (Enter для выхода): ").strip()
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
                    show_filtered_tasks(tasks, lambda task: task[field] == value)
                        
            case _:
                print("\nОшибка: Не корректная команда")

def show_statistics(tasks, STATUSES):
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
        print("\n---Количество задач: Пусто---")
    else:
        print(f"\n---Количество задач: {len(tasks)}---")
    print("\n---Статус:---")
    for status, count in statuses.items():
        print(f"{status}: {count}")
    print("\n---Категории:---")
    if categories:
        for category, count in categories.items():
            print(f"{category}: {count}")
    else:
        print("Пусто")

def delete_task(tasks):
    white_space()
    if not tasks:
        print("\n\nСписок пуст")
    else:
        while True:
            print("\n\n===Удалить===")
            print("\n1. Удалить все")
            print("2. Удалить выбранную задачу")
            choice = input("Введите от 1 до 2 (Enter для выхода): ")
            
            if not choice:
                break
            
            match choice:
                case "1":
                    tasks.clear()
                    save_data(tasks)
                    print("\nСписок очищен")
                    break
                case "2":
                    for num, task in enumerate(tasks, start=1):
                        show_task(num, task)
                    try:
                        number = int(input("\nВведите номер для удаления: "))
                    except ValueError:
                        print("Ошибка: Введите целое число")
                        continue
                    
                    if not 1 <= number <= len(tasks):
                        print("Ошибка: Такого номера несуществует")
                        continue
                    
                    deleted = tasks.pop(number - 1)
                    print(f"Удалена задача: \"{deleted["title"]}\" из категории: \"{deleted["category"]}\"")
                    save_data(tasks)
                    
                case _:
                    print("\nОшибка: Не известная команда")

def sort_tasks(tasks):
    white_space()
    print("\n\n===Сортировка===")
    if not tasks:
        print("\nСписок пуст")
        return

    print("\n1. По названию (А–Я)")
    print("2. По приоритету (от 5 до 1)")
    choice = input("\nВведите от 1 до 2 (Enter для выхода): ").strip()
    match choice:
        case "":
            return
        case "1":
            sorted_tasks = sort_by_title(tasks)
            print("\n===Сортировка по названию===")
        case "2":
            sorted_tasks, comparisons, swaps = bubble_sort_priority(tasks)
            print("\n===Сортировка по приоритету===")
        case _:
            print("\nОшибка: Некорректная команда")
            return
        
    numbers = {id(task): num for num, task in enumerate(tasks, start=1)}
    for task in sorted_tasks:
        show_task(numbers[id(task)], task)

    if choice == "2":
        print(f"\nСравнений: {comparisons}")
        print(f"Перестановок: {swaps}")

def compare_sorting(tasks):
    white_space()
    print("\n\n===Сравнение алгоритмов===")
    if not tasks:
        print("Список пуст")
        return

    built_in = sort_by_priority(tasks)
    bubble, comparisons, swaps = bubble_sort_priority(tasks)

    for name, result in (("sorted()", built_in), ("Bubble Sort", bubble)):
        print(f"\nРезультат {name}:")
        for task in result:
            print(f"{task['title']} (приоритет: {task['priority']})")

    print(f"\nСравнений Bubble Sort: {comparisons}")
    print(f"Перестановок Bubble Sort: {swaps}")
    if built_in == bubble:
        print("Результаты совпадают")
    else:
        print("Результаты отличаются")
