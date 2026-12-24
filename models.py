"""Модуль для хранения классов и объектов"""
from datetime import datetime
from math import isfinite

STATUSES = (
    "Бэклог",
    "К выполнению",
    "В разработке",
    "На проверке",
    "Готово",
)

class Task: 
    def __init__(self, category, title, description, date_start, timeline, priority, complexity, 
                 priority_name=None, complexity_name=None, completed=False, status="Бэклог"):
        
        if not isinstance(category, str) or not category.strip():
            raise ValueError("Ошибка: Категория не может быть пустой")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Ошибка: Название не может быть пустым")
        if not isinstance(description, str):
            raise ValueError("Ошибка: Описание должно быть строкой")
        self.category = category.strip()
        self.title = title.strip()
        self.description = description.strip() or "Пусто"
        if not self.change_date_start(date_start):
            raise ValueError("Ошибка: Дата начала должна быть в формате ДД.ММ.ГГГГ")
        if not self.change_timeline(timeline):
            raise ValueError("Ошибка: Срок должен быть конечным неотрицательным числом")
        if not self.change_priority(priority):
            raise ValueError("Ошибка: Приоритет должен быть целым числом от 1 до 5")
        if not self.change_complexity(complexity):
            raise ValueError("Ошибка: Сложность должна быть целым числом от 1 до 10")
        if not self.change_status(status):
            raise ValueError(f"Ошибка: Неизвестный статус: {status}")
        
    def to_dict(self):
        return vars(self).copy()
    
    @classmethod 
    def from_dict(cls, data):
        return cls(**data)
    
    def change_priority(self, new_priority):
        if type(new_priority) is not int or not 1 <= new_priority <=5:
            return False
        self.priority = new_priority
        self.priority_name = self.get_priority_name()
        return True
    
    def get_priority_name(self):
        if self.priority == 5:
            return "критический"
        if self.priority >= 3:
            return "средний"
        return "низкий"
        
    def change_complexity(self, new_complexity):
        if type(new_complexity) is not int or not 1 <= new_complexity <= 10:
            return False
        self.complexity = new_complexity
        self.complexity_name = self.get_complexity_name()
        return True
    
    def get_complexity_name(self):
        if self.complexity >= 9:
            return "очень сложная"
        if self.complexity >= 7:
            return "сложная"
        if self.complexity >= 4:
            return "нормальная"
        return "легкая"
    
    def change_date_start(self, new_date):
        if not isinstance(new_date, str):
            return False
        new_date = new_date.strip()
        try:
            date = datetime.strptime(new_date, "%d.%m.%Y")
        except ValueError:
            return False
        self.date_start = date.strftime("%d.%m.%Y")
        return True
    
    def change_timeline(self, new_timeline):
        if type(new_timeline) not in (int, float):
            return False
        if new_timeline < 0:
            return False
        if isinstance(new_timeline, float) and not isfinite(new_timeline):
            return False
        self.timeline = new_timeline
        return True
    
    def change_status(self, new_status):
        if new_status not in STATUSES:
            return False
        self.status = new_status
        self.completed = new_status == "Готово"
        return True