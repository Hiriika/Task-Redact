"""Вывод задачи, пробел, поиск задачи по параметру, проверка названия и категории, чтение переменных"""
from datetime import datetime
from math import isfinite
from models import TASK_TYPES

def white_space():
    print("\n" + "-" * 20, end="")

def show_filtered_tasks(tasks, matches):
    found = False
    for num, task in enumerate(tasks, start=1):
        if matches(task):
            show_task(num, task)
            found = True
    if not found:
        print("\nНичего не найдено")

def show_task(num, task):
    print(f"\n# {num}: ")
    print(f"Категория: {task.category}")
    print(f"Название: {task.title}")
    print(f"Описание: {task.description}")
    print(f"Дата начала: {task.date_start}")
    print(f"Срок выполнения: {task.timeline}")
    print(f"Приоритет: {task.priority} ({task.priority_name})")
    print(f"Сложность: {task.complexity} ({task.complexity_name})")
    print(f"Статус: {task.status}")
    print(task.get_details())

def task_exist(tasks, title, category, exclude=None):
    title = title.strip().lower()
    category = category.strip().lower()
    return any(
        task is not exclude
        and task.title.strip().lower() == title
        and task.category.strip().lower() == category
        for task in tasks
    )

def choose_task_type():
    print()
    options = {}
    for number, (task_type, (_, label)) in enumerate(TASK_TYPES.items(), start=1):
        print(f"{number}. {label}")
        options[str(number)] = task_type

    while True:
        choice = input("\nВыберите тип задачи (Enter для выхода): ").strip()
        if not choice:
            return None
        if choice in options:
            return options[choice]
        print("Ошибка: Неизвестный тип задачи")
    
def read_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Ошибка: Введите целое число")
            continue
        if value > 0:
            return value
        print("Ошибка: число должно быть больше нуля")

def read_response_hours():
    return read_positive_int("Сколько часов есть на реакцию? ")

def read_repeat_days():
    return read_positive_int("Через сколько дней повторять задачу? ")

def read_start_time():
    while True:
        value = input("Введите время начала (ЧЧ:ММ): ").strip()
        try:
            time = datetime.strptime(value, "%H:%M")
        except ValueError:
            print("Ошибка: Введите существующее время в формате ЧЧ:ММ")
            continue
        return time.strftime("%H:%M")

def read_repeat_limit():
    while True:
        value = input("Сколько раз повторять? (Enter для бессрочно): ").strip()
        if not value:
            return None
        try:
            limit = int(value)
        except ValueError:
            print("Ошибка: Введите целое число")
            continue
        if limit >= 0:
            return limit
        print("Ошибка: Лимит не может быть отрицательным")

def read_date():
    while True:
        value = input("Введите дату начала (ДД.ММ.ГГГГ): ")  # str
        try:
            date = datetime.strptime(value, "%d.%m.%Y")
        except ValueError:
            print("Ошибка: Введите существующую дату строго в формате ДД.ММ.ГГГГ")
            continue
        return date.strftime("%d.%m.%Y")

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

def read_status(statuses):
    while True:
        print()
        for number, status in enumerate(statuses, start=1):
            print(f"{number}. {status}")
        choice = input("Выберите статус (Enter для выхода): ").strip()
        if not choice:
            return None
        try:
            number = int(choice)
        except ValueError:
            print("Ошибка: введите номер статуса")
            continue
        if 1 <= number <= len(statuses):
            return statuses[number - 1]
        print("Ошибка: такого статуса нет")    
        