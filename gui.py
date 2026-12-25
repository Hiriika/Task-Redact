import tkinter as tk
from tkinter import ttk

from storage import load_data
from algorithms import sort_by_title, sort_by_priority
from models import TASK_TYPES

class TaskManagerGUI:
    def __init__(self, window):
        self.window = window
        self.window.title("TASK REDACT 1.3")
        window.geometry("800x500")
        
        self.tasks = []
        self.visible_tasks = []
        
        self.create_widgets()
        self.reload_tasks()
        
    def create_widgets(self):
        top_frame = ttk.Frame(self.window)
        top_frame.pack(fill=tk.X, padx=12, pady=10)
        
        ttk.Button(top_frame, text="Обновить", command=self.reload_tasks).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="Все задачи", command=self.show_all).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="По названию", command=self.show_sorted_by_title).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="По приоритету", command=self.show_sorted_by_priority).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="Срочные", command=self.show_urgent_tasks).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="Выход", command=self.close_window).pack(side=tk.RIGHT, padx=3)
        
        self.status_label = ttk.Label(self.window, text="")
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X, padx=12, pady=8)
        
        content_frame = ttk.Frame(self.window)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=10)
        
        list_frame = ttk.LabelFrame(content_frame, text="Список задач", padding=8)
        list_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.task_list = tk.Listbox(list_frame, width=45, height=12, yscrollcommand=scrollbar.set)
        self.task_list.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_list.yview)
        self.task_list.bind("<<ListboxSelect>>", self.on_task_select)
        
        details_frame = ttk.LabelFrame(content_frame, text="Подробная информация", padding=8)
        details_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.details = tk.Text(details_frame,width=40,height=15,wrap=tk.WORD)
        self.details.pack(fill=tk.BOTH, expand=True)
        
    def reload_tasks(self):
        self.tasks = load_data()
        self.show_all()
        
    def show_all(self):
        self.show_list(self.tasks, "Все задачи")
        
    def show_sorted_by_title(self):
        sorted_tasks = sort_by_title(self.tasks)
        self.show_list(sorted_tasks, "Сортировка по названию")
        
    def show_sorted_by_priority(self):
        sorted_tasks = sort_by_priority(self.tasks)
        self.show_list(sorted_tasks, "Сортировка по приоритету")
        
    def show_urgent_tasks(self):
        urgent_tasks = [task for task in self.tasks if task.task_type == "urgent"]
        self.show_list(urgent_tasks, "Срочные задачи")
        
    def show_list(self, items, heading):
        self.visible_tasks = list(items)
        self.task_list.delete(0, tk.END)
        self.set_details("")

        for number, task in enumerate(self.visible_tasks, start=1):
            type_name = TASK_TYPES[task.task_type][1]
            text = f"{number}. {task.title} | {type_name}"
            self.task_list.insert(tk.END, text)

        if not self.visible_tasks:
            self.set_details("Нет задач для отображения.")

        self.status_label.config(
            text=f"{heading} | Показано: {len(self.visible_tasks)} из {len(self.tasks)}"
        )
    
    def on_task_select(self, event):
        selection = self.task_list.curselection()
        if not selection:
            return

        index = selection[0]
        task = self.visible_tasks[index]
        self.show_task_details(task)
        
    def show_task_details(self, task):
        text = (
            f"Категория: {task.category}\n"
            f"Название: {task.title}\n"
            f"Описание: {task.description}\n"
            f"Приоритет: {task.priority}\n"
            f"Сложность: {task.complexity}\n"
            f"Статус: {task.status}\n"
            f"Дата начала: {task.date_start}\n"
            f"Срок выполнения: {task.timeline} ч.\n"
            f"{task.get_details()}\n\n"
        )
        self.set_details(text)
    
    def set_details(self, text):
        self.details.delete("1.0", tk.END)
        self.details.insert(tk.END, text)
    
    def close_window(self):
        self.window.destroy()

window = tk.Tk()
app = TaskManagerGUI(window)
window.mainloop()
