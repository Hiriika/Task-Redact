"""Добавление, просмотр, поиск, редактирование, удаление, фильтрация, статистика"""

from helpers import white_space, show_filtered_tasks, show_task, task_exist, read_date, read_timeline, read_int_in_range, read_status
from helpers import (
    read_response_hours,
    read_start_time,
    read_repeat_days,
    read_repeat_limit,
    choose_task_type
)
from storage import save_data
from algorithms import linear_search, find_first, sort_by_title, sort_by_priority
from models import Task, TASK_TYPES

FIELD_OPTIONS = {
    "response_hours": ("Время реакции в часах", read_response_hours),
    "start_time": ("Время начала", read_start_time),
    "repeat_days": ("Интервал повторения в днях", read_repeat_days),
    "repeat_limit": ("Лимит повторов", read_repeat_limit),
}



def add_task(tasks):
    white_space()
    print("\n\n===Создание новой задачи===")
    task_type = choose_task_type()
    if task_type is None:
        return
    task_class, _ = TASK_TYPES[task_type]
    
    # категория
    while True:
        category = input("\nВведите категорию: ")
        if not category.strip():
            print("Категория не может быть пустой")
        else:
            break

    # заголовок
    while True:
        title = input("Введите название задачи: ")
        if not title.strip():
            print("Название не может быть пустым")
        elif task_exist(tasks, title, category):
            print("Задача с таким названием уже есть в этой категории")
        else:
            break

    description = input("Введите описание: ").strip() or "Пусто"
    date_start = read_date()
    timeline = read_timeline()
    priority = read_int_in_range("Введите приоритет от 1 до 5: ", 1, 5)
    complexity = read_int_in_range("Введите сложность от 1 до 10: ", 1, 10)
    
    data = {
        "category": category,
        "title": title,
        "description": description,
        "date_start": date_start,
        "timeline": timeline,
        "priority": priority,
        "complexity": complexity, 
    }
    
    for field in task_class.extra_field:
        label, read_value = FIELD_OPTIONS[field]
        data[field] = read_value()
    try:
        task = task_class(**data)
    except ValueError as error:
        print(error)
        return
    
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
    
    while True:  
        number_input = input("\nВведите номер для редактирования(Enter для выхода): ").strip()
        if not number_input:
            return
        try:
            number = int(number_input)
        except ValueError:
            print("\nОшибка: Введите целое число")
            continue
        if 1 <= number <= len(tasks):
            number_input_index = number - 1
            selected_task = tasks[number_input_index]
            break
        print("\nОшибка: Такого номера несуществует")
        
    while True:

        print("\n1. Категория")
        print("2. Название")
        print("3. Описание")
        print("4. Дата начала")
        print("5. Срок выполнения")
        print("6. Приоритет")
        print("7. Сложность")
        print("8. Статус")
        
        extra_options = {}
        for number, field in enumerate(selected_task.extra_field, start=9):
            label, read_value = FIELD_OPTIONS[field]
            print(f"{number}. {label}")
            extra_options[str(number)] = field
        
        maximum = 8 + len(extra_options)
        choice = input(f"\nЧто вы хотите поменять? Введите от 1 до {maximum} (Enter для выхода): ").strip()
        
        if not choice:
            break
        
        match choice:
            case "1": # категория
                new_category = input("Введите новую категорию: ").strip()  
                if not new_category:
                    print("Категория не может быть пустой")
                    continue 
                if task_exist(tasks, selected_task.title, new_category, exclude=selected_task):
                    print("Задача с таким названием уже есть в этой категории")
                    continue
                selected_task.category = new_category
                
            case "2": # название
                new_title = input("Введите новое название: ").strip()
                if not new_title:
                    print("Название не может быть пустым")
                    continue
                if task_exist(tasks, new_title, selected_task.category, exclude=selected_task):
                    print("Задача с таким названием уже есть в этой категории")
                    continue
                selected_task.title = new_title
                
            case "3": # описание
                new_description = input("Введите новое описание: ").strip()
                selected_task.description = new_description or "Пусто"
                
            case "4": # дата начала
                if not selected_task.change_date_start(read_date()):
                    print("Ошибка: недопустимая дата начала")
                    continue
                
            case "5": # срок выполнения
                if not selected_task.change_timeline(read_timeline()):
                    print("Ошибка: недопустимый срок выполнения")
                    continue
                                            
            case "6": # приоритет
                priority = read_int_in_range("Введите приоритет от 1 до 5: ", 1, 5)
                if not selected_task.change_priority(priority):
                    print("Ошибка: недопустимый приоритет")
                    continue
                
            case "7": # сложность
                complexity = read_int_in_range("Введите сложность от 1 до 10: ", 1, 10)
                if not selected_task.change_complexity(complexity):
                    print("Ошибка: недопустимая сложность")
                    continue
                
            case "8": # статус
                status = read_status(STATUSES)
                if status is None:
                    continue
                if status == "Готово":
                    success = selected_task.complete()
                else:
                    success = selected_task.change_status(status)
                if not success:
                    print("Не удалось изменить статус задачи")
                    continue
            
            case _ if choice in extra_options:
                field = extra_options[choice]
                label, read_value = FIELD_OPTIONS[field]
                new_value = read_value()
                
                data = selected_task.to_dict()
                data[field] = new_value
                try:
                    updated_task = Task.from_dict(data)
                except ValueError as error:
                    print(error)
                    continue
                
                tasks[number_input_index] = updated_task
                selected_task = updated_task
                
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
        print("5. По типу")
        choice = input("\nВведите от 1 до 5 (Enter для выхода): ")
        if not choice:
            break
        
        match choice:
            # по статусу
            case "1":
                while True:
                    status = read_status(STATUSES)
                    if status is None:
                        break
                    show_filtered_tasks(tasks, lambda task: task.status == status)
                    
            # по категории                                                          
            case "2":
                while True:
                    search = input("\nВведите категорию (Enter для выхода):").strip().lower()
                    if not search:
                        break
                    show_filtered_tasks(tasks, lambda task: search in task.category.strip().lower())
                    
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
                    show_filtered_tasks(tasks, lambda task: getattr(task, field) == value)
            case "5":
                while True:
                    task_type = choose_task_type()
                    if task_type is None:
                        break
                    show_filtered_tasks(tasks, lambda task: task.task_type == task_type)
                        
            case _:
                print("\nОшибка: Не корректная команда")

def show_statistics(tasks, STATUSES):
    white_space()
    print("\n\n===Статистика===")
    
    statuses = dict.fromkeys(STATUSES, 0)
    type_counts = dict.fromkeys(TASK_TYPES, 0)
    categories = {}
    
    for task in tasks:
        status = task.status
        type_counts[task.task_type] += 1
        category = task.category.strip().lower()
        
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
    print("\n---Типы задач:---")
    for task_type, count in type_counts.items():
        _, label = TASK_TYPES[task_type]
        print(f"{label}: {count}")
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
                    print(f"Удалена задача: \"{deleted.title}\" из категории: \"{deleted.category}\"")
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
            sorted_tasks = sort_by_priority(tasks)
            print("\n===Сортировка по приоритету===")
        case _:
            print("\nОшибка: Некорректная команда")
            return
        
    numbers = {id(task): num for num, task in enumerate(tasks, start=1)}
    for task in sorted_tasks:
        show_task(numbers[id(task)], task)



