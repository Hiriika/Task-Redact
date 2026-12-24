"""Вывод задачи, пробел, поиск задачи по параметру, проверка названия и категории, чтение переменных"""
from datetime import datetime
from math import isfinite

def white_space():
    print()
    for i in range(20):
        print("-", end="")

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
    print(f"Категория: {task['category']}")
    print(f"Название: {task['title']}")
    print(f"Описание: {task['description']}")
    print(f"Дата начала: {task['date_start']}")
    print(f"Срок выполнения: {task['timeline']}")
    print(f"Приоритет: {task['priority']} ({task['priority_name']})")
    print(f"Сложность: {task['complexity']} ({task['complexity_name']})")
    print(f"Статус: {task['status']}")

def task_exist(tasks, title, category, exclude=None):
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

