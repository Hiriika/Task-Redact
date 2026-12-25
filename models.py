"""Модуль для хранения классов и объектов"""
from datetime import datetime, timedelta
from math import isfinite

STATUSES = (
    "Бэклог",
    "К выполнению",
    "В разработке",
    "На проверке",
    "Готово",
)




class Task: 
    extra_field = ()
    def __init__(self, category, title, description, date_start, timeline, priority, complexity, 
                 priority_name=None, complexity_name=None, completed=False, status="Бэклог", task_type="regular"):
        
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
        self.task_type = task_type
        
    def to_dict(self):
        return vars(self).copy()
    
    @classmethod 
    def from_dict(cls, data):
        task_type = data.get("task_type", "regular")
        
        if task_type not in TASK_TYPES:
            raise ValueError(f"Ошибка: Неизвестный тип задачи: {task_type}")
        task_class, _ = TASK_TYPES[task_type]
        
        try:
            return task_class(**data)
        except TypeError as error:
            raise ValueError(f"Ошибка: Проверьте поля задачи типа {task_type}: {error}") from error
    
    def get_details(self):
        return "Тип: Обычная"
    
    def complete(self):
        return self.change_status("Готово")
               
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
    
    
    
class UrgentTask(Task): # срочные задачи
    extra_field = ("response_hours",)
    def __init__(self, *, response_hours, task_type="urgent", **kwargs):
        super().__init__(task_type=task_type, **kwargs) 
        
        if type(response_hours) is not int or response_hours <= 0:
            raise ValueError("Ошибка: Время реакции должно быть целым числом больше нуля")
        self.response_hours = response_hours
        
    def get_details(self):
        return f"Тип: Срочная\n{self.get_response_message()}"
    
    def get_response_message(self):
        return(f"Срочная задача! Начать обработку в течение {self.response_hours} ч.")



class ScheduledTask(Task): # запланированая задача
    extra_field = ("start_time",)
    def __init__(self, *, start_time, task_type="scheduled", **kwargs):
        super().__init__(task_type=task_type, **kwargs)
        
        if not isinstance(start_time, str):
            raise ValueError("Ошибка: Время начала должно быть строкой")
        
        try:
            time = datetime.strptime(start_time.strip(), "%H:%M")
        except ValueError:
            raise ValueError("Ошибка: Введите время начала в формате ЧЧ:ММ")
        
        self.start_time = time.strftime("%H:%M")
    
    def get_details(self):
        return f"Тип: Запланированная\n{self.get_plan_message()}"
    
    def get_plan_message(self):
        return(f"Запланирована на {self.date_start} в {self.start_time}")



class RecurringTask(Task): # повторяющиеся задачи
    extra_field = ("repeat_days", "repeat_limit",)
    def __init__(self, *, repeat_days, repeat_limit=None, repeat_count=0, task_type="recurring", **kwargs):
        super().__init__(task_type=task_type, **kwargs)
        
        if type(repeat_days) is not int or repeat_days <= 0:
            raise ValueError("Ошибка: Интервал повторения должен быть целым числом и больше нуля")
        
        if repeat_limit is not None:
            if type(repeat_limit) is not int or repeat_limit < 0:
                raise ValueError("Ошибка: Лимит повторения должен быть целым числом от нуля")
                
        if type(repeat_count) is not int or repeat_count < 0:
            raise ValueError("Ошибка: Счетчик повторов должен быть целым числом от нуля")
        
        if repeat_limit is not None and repeat_count > repeat_limit:
            raise ValueError("Ошибка: Счетчик повторов превышает лими")
        
        self.repeat_days = repeat_days
        self.repeat_limit = repeat_limit
        self.repeat_count = repeat_count
    
    def get_details(self):
        limit = "без ограничений" if self.repeat_limit is None else self.repeat_limit
        return (
            f"Тип: Повторяющаяся\n"
            f"Интервал в днях: {self.repeat_days}\n"
            f"Лимит повторов: {limit}\n"
            f"Назначено повторов: {self.repeat_count}"
        )
    
    def complete(self):
        if self.completed:
            return False
        if self.repeat_limit is not None and self.repeat_count >= self.repeat_limit:
            return super().complete()
        current_date = datetime.strptime(self.date_start, "%d.%m.%Y")
        try:
            next_date = current_date + timedelta(days=self.repeat_days)
        except OverflowError:
            return False
        
        self.date_start = next_date.strftime("%d.%m.%Y")
        self.repeat_count += 1
        self.change_status("Бэклог")
        return True


TASK_TYPES = {
    "regular": (Task, "Обычная"),
    "urgent": (UrgentTask, "Срочная"),
    "scheduled": (ScheduledTask, "Запланированная"),
    "recurring": (RecurringTask, "Повторяющаяся"),
}
