import tkinter as tk
from tkinter import ttk, messagebox

from storage import load_data, save_data
from algorithms import linear_search, sort_by_title, sort_by_priority
from models import TASK_TYPES, STATUSES, Task, UrgentTask, ScheduledTask, RecurringTask



class TaskForm(tk.Toplevel):
    def __init__(self, app, task=None):
        super().__init__(app.window)
        
        self.app = app
        self.task = task
        
        if task is None:
            self.title("Создание задачи")
        else:
            self.title("Редактирование")
            
        self.type_var = tk.StringVar(value="Обычная")
        self.title_var = tk.StringVar()
        self.description_var = tk.StringVar()
        self.category_var = tk.StringVar()
        self.priority_var = tk.StringVar(value="1")
        self.complexity_var = tk.StringVar(value="1")
        self.status_var = tk.StringVar(value=STATUSES[0])
        self.date_start_var = tk.StringVar()
        self.timeline_var = tk.StringVar(value="0")
        
        self.completed_var = tk.BooleanVar(value=False)

        self.response_hours_var = tk.StringVar()
        self.start_time_var = tk.StringVar()
        self.repeat_days_var = tk.StringVar()
        self.repeat_limit_var = tk.StringVar()
        
        if task is not None:
            self.type_var.set(TASK_TYPES[task.task_type][1])
            self.title_var.set(task.title)
            self.description_var.set(task.description)
            self.category_var.set(task.category)
            self.priority_var.set(str(task.priority))
            self.complexity_var.set(str(task.complexity))
            self.status_var.set(task.status)
            self.date_start_var.set(task.date_start)
            self.timeline_var.set(str(task.timeline))
            self.completed_var.set(task.completed)
            
            if task.task_type == "urgent":
                self.response_hours_var.set(str(task.response_hours))

            elif task.task_type == "scheduled":
                self.start_time_var.set(task.start_time)

            elif task.task_type == "recurring":
                self.repeat_days_var.set(str(task.repeat_days))

                if task.repeat_limit is not None:
                    self.repeat_limit_var.set(str(task.repeat_limit))
        
        self.create_widgets()
        
    def create_widgets(self):
        ttk.Label(self, text="Тип задачи").grid(row=0, column=0, padx=10, pady=5)
        
        self.type_combo = ttk.Combobox(
            self, textvariable=self.type_var, 
            values=["Обычная", "Срочная", "Запланированная", "Повторяющаяся"], 
            state="readonly",width=30)
        self.type_combo.grid(row=0, column=1, padx=10, pady=5)
        
        self.type_combo.bind("<<ComboboxSelected>>", self.update_special_fields)
        
        if self.task is not None:
            self.type_combo.config(state="disabled")
            
        self.add_entry(1, "Название", self.title_var)
        self.add_entry(2, "Описание", self.description_var)
        self.add_entry(3, "Категория", self.category_var)
        self.add_entry(4, "Приоритет (1–5)", self.priority_var)
        self.add_entry(5, "Сложность (1–10)", self.complexity_var)
        
        ttk.Label(self, text="Статус").grid(row=6, column=0, padx=10, pady=5)
        
        self.status_combo = ttk.Combobox(self, textvariable=self.status_var, values=STATUSES, state="readonly", width=30)
        self.status_combo.grid(row=6, column=1, padx=10, pady=5)
        
        self.status_combo.bind("<<ComboboxSelected>>", self.update_completed)

        self.add_entry(7, "Дата начала (ДД.ММ.ГГГГ)", self.date_start_var)
        self.add_entry(8, "Срок выполнения, ч.", self.timeline_var)

        ttk.Checkbutton(self, text="Задача выполнена", variable=self.completed_var, command=self.update_status
                        ).grid(row=9, column=0, columnspan=2, pady=5)

        self.response_frame = ttk.Frame(self)
        self.response_frame.grid(row=10, column=0, columnspan=2)

        ttk.Label(self.response_frame, text="Время реакции, ч.").grid(row=0, column=0, padx=10, pady=5)

        ttk.Entry(self.response_frame,textvariable=self.response_hours_var,width=30
                    ).grid(row=0, column=1, padx=10, pady=5)

        self.scheduled_frame = ttk.Frame(self)
        self.scheduled_frame.grid(row=11, column=0, columnspan=2)

        ttk.Label(self.scheduled_frame, text="Время начала (ЧЧ:ММ)"
                    ).grid(row=0, column=0, padx=10, pady=5)

        ttk.Entry(self.scheduled_frame, textvariable=self.start_time_var, width=30
                    ).grid(row=0, column=1, padx=10, pady=5)

        self.recurring_frame = ttk.Frame(self)
        self.recurring_frame.grid(row=12, column=0, columnspan=2)

        ttk.Label(self.recurring_frame, text="Интервал в днях"
                    ).grid(row=0, column=0, padx=10, pady=5)

        ttk.Entry(self.recurring_frame, textvariable=self.repeat_days_var, width=30
                    ).grid(row=0, column=1, padx=10, pady=5)

        ttk.Label(self.recurring_frame, text="Лимит повторов"
                    ).grid(row=1, column=0, padx=10, pady=5)

        ttk.Entry(self.recurring_frame, textvariable=self.repeat_limit_var, width=30
                    ).grid(row=1, column=1, padx=10, pady=5)

        button_frame = ttk.Frame(self)
        button_frame.grid(row=13, column=0, columnspan=2, pady=15)

        ttk.Button(button_frame, text="Отмена", command=self.destroy
                    ).pack(side=tk.LEFT, padx=5)

        ttk.Button(button_frame, text="Сохранить", command=self.save_form
                    ).pack(side=tk.LEFT, padx=5)

        self.update_special_fields()
        
    def add_entry(self, row, text, variable):
        ttk.Label(self, text=text).grid(row=row, column=0, padx=10, pady=5)
        ttk.Entry(self, textvariable=variable, width=33).grid(row=row, column=1, padx=10, pady=5)
        
    def update_special_fields(self, event=None):
        task_type = self.type_var.get()

        self.response_frame.grid_remove()
        self.scheduled_frame.grid_remove()
        self.recurring_frame.grid_remove()

        if task_type == "Срочная":
            self.response_frame.grid()

        elif task_type == "Запланированная":
            self.scheduled_frame.grid()

        elif task_type == "Повторяющаяся":
            self.recurring_frame.grid()
    
    def update_completed(self, event=None):
        self.completed_var.set(self.status_var.get() == "Готово")
        
    def update_status(self):
        if self.completed_var.get():
            self.status_var.set("Готово")
        elif self.status_var.get() == "Готово":
            self.status_var.set("Бэклог")
            
    def save_form(self):
        title = self.title_var.get().strip()
        description = self.description_var.get().strip()
        category = self.category_var.get().strip()
        status = self.status_var.get()
        date_start = self.date_start_var.get().strip()
        task_type = self.type_var.get()

        if not title:
            messagebox.showerror("Ошибка", "Название не может быть пустым", parent=self )
            return

        if not category:
            messagebox.showerror("Ошибка", "Категория не может быть пустой", parent=self)
            return

        for task in self.app.tasks:
            if task is not self.task:
                if task.title.strip().lower() == title.lower():
                    messagebox.showerror("Ошибка", "Задача с таким названием уже существует", parent=self)
                    return

        try:
            priority = int(self.priority_var.get())
            complexity = int(self.complexity_var.get())
            timeline = float(
                self.timeline_var.get().replace(",", ".")
            )

            data = {
                "title": title,
                "description": description,
                "category": category,
                "priority": priority,
                "complexity": complexity,
                "status": status,
                "date_start": date_start,
                "timeline": timeline
            }

            if task_type == "Обычная":
                new_task = Task(**data)

            elif task_type == "Срочная":
                response_hours = int(self.response_hours_var.get())
                new_task = UrgentTask(**data,response_hours=response_hours)

            elif task_type == "Запланированная":
                new_task = ScheduledTask(**data,start_time=self.start_time_var.get().strip())

            elif task_type == "Повторяющаяся":
                repeat_days = int(self.repeat_days_var.get())
                repeat_limit_text = self.repeat_limit_var.get().strip()

                if repeat_limit_text:
                    repeat_limit = int(repeat_limit_text)
                else:
                    repeat_limit = None

                repeat_count = 0

                if self.task is not None:
                    repeat_count = self.task.repeat_count

                new_task = RecurringTask(**data,
                    repeat_days=repeat_days,
                    repeat_limit=repeat_limit,
                    repeat_count=repeat_count
                )

            else:
                raise ValueError("Выберите тип задачи")

        except ValueError as error:
            messagebox.showerror("Ошибка", str(error), parent=self)
            return

        if self.app.commit_change(self.task, new_task):
            self.destroy()



class TaskManagerGUI:
    def __init__(self, window):
        self.window = window
        self.window.title("TASK REDACT 1.4")
        window.geometry("800x500")
        
        self.tasks = []
        self.visible_tasks = []
        
        self.type_var = tk.StringVar(value="Все типы")
        self.search_query = ""
        self.sort_mode = "none"
        
        self.create_widgets()
        self.reload_tasks()
        
    def create_widgets(self):
        top_frame = ttk.Frame(self.window)
        top_frame.pack(fill=tk.X, padx=12, pady=10)
        
        ttk.Button(top_frame, text="Добавить", command=self.add_task).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="Редактировать", command=self.edit_task).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="Удалить", command=self.delete_task).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="Обновить", command=self.reload_tasks).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="Статистика", command=self.show_statistics).pack(side=tk.LEFT, padx=3)
        ttk.Button(top_frame, text="Выход", command=self.close_window).pack(side=tk.RIGHT, padx=3)
        
        search_frame = ttk.Frame(self.window)
        search_frame.pack(fill=tk.X, padx=12, pady=5)

        ttk.Label(search_frame, text="Поиск").pack(side=tk.LEFT, padx=3)

        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.pack(side=tk.LEFT, padx=3)

        ttk.Button(search_frame, text="Найти", command=self.apply_search).pack(side=tk.LEFT, padx=3)

        filter_frame = ttk.Frame(self.window)
        filter_frame.pack(fill=tk.X, padx=12, pady=5)

        ttk.Button(filter_frame, text="Все задачи",command=self.show_all).pack(side=tk.LEFT, padx=3)
        ttk.Button(filter_frame, text="По названию", command=self.show_sorted_by_title).pack(side=tk.LEFT, padx=3)
        ttk.Button(filter_frame, text="По приоритету", command=self.show_sorted_by_priority).pack(side=tk.LEFT, padx=3)
        
        self.type_combo = ttk.Combobox(
            filter_frame, textvariable=self.type_var, 
            values=["Все типы", "Обычная", "Срочная", "Запланированная", "Повторяющаяся"], 
            state="readonly", width=18)

        self.type_combo.pack(side=tk.LEFT, padx=3)

        self.type_combo.bind("<<ComboboxSelected>>", self.refresh_view)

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

        self.details = tk.Text(details_frame, width=40, height=15, wrap=tk.WORD)
        self.details.pack(fill=tk.BOTH, expand=True)
        
    def reload_tasks(self):
        self.tasks = load_data()
        self.refresh_view()

    def show_all(self):
        self.type_var.set("Все типы")
        self.search_entry.delete(0, tk.END)
        self.search_query = ""
        self.sort_mode = "none"
        self.refresh_view()

    def show_sorted_by_title(self):
        self.sort_mode = "title"
        self.refresh_view()

    def show_sorted_by_priority(self):
        self.sort_mode = "priority"
        self.refresh_view()
    
    def apply_search(self):
        self.search_query = self.search_entry.get().strip()
        self.refresh_view()
        
    def refresh_view(self, event=None, selected=None):
        items = list(self.tasks)
        selected_type = self.type_var.get()
        heading = selected_type

        if self.search_query:
            found, checks = linear_search(items, self.search_query)
            items = [task for number, task in found]
            heading = f"Поиск: {checks} проверок"

        if selected_type != "Все типы":
            items = [task for task in items if TASK_TYPES[task.task_type][1] == selected_type]

        if self.sort_mode == "title":
            items = sort_by_title(items)
            heading = f"{heading} | По названию"

        elif self.sort_mode == "priority":
            items = sort_by_priority(items)
            heading = f"{heading} | По приоритету"

        self.show_list(items, heading)

        if selected is not None and selected in self.visible_tasks:
            index = self.visible_tasks.index(selected)
            self.task_list.selection_set(index)
            self.task_list.see(index)
            self.show_task_details(selected)
    
    def show_list(self, items, heading):
        self.visible_tasks = list(items)
        self.task_list.delete(0, tk.END)
        self.set_details("")

        for number, task in enumerate(self.visible_tasks, start=1):
            type_name = TASK_TYPES[task.task_type][1]

            text = (f"{number}. {task.title} | {type_name}")

            self.task_list.insert(tk.END, text)

        if not self.visible_tasks:
            self.set_details("Нет задач для отображения.")

        self.status_label.config(
            text=(
                f"{heading} | "
                f"Показано: {len(self.visible_tasks)} "
                f"из {len(self.tasks)}"
            )
        )
        
    def selected_task(self):
        selection = self.task_list.curselection()

        if not selection:
            return None

        index = selection[0]
        return self.visible_tasks[index]

    def on_task_select(self, event):
        task = self.selected_task()

        if task is not None:
            self.show_task_details(task)

    def add_task(self):
        TaskForm(self)

    def edit_task(self):
        task = self.selected_task()

        if task is None:
            messagebox.showerror(
                "Ошибка",
                "Сначала выберите задачу"
            )
            return

        TaskForm(self, task)

    def commit_change(self, old_task, new_task):
        new_tasks = list(self.tasks)

        if old_task is None:
            new_tasks.append(new_task)

        else:
            if old_task not in new_tasks:
                messagebox.showerror(
                    "Ошибка",
                    "Редактируемая задача отсутствует в списке"
                )
                return False

            index = new_tasks.index(old_task)
            new_tasks[index] = new_task

        try:
            result = save_data(new_tasks)

        except (OSError, ValueError, TypeError) as error:
            messagebox.showerror(
                "Ошибка сохранения",
                str(error)
            )
            return False

        if result is False:
            messagebox.showerror(
                "Ошибка сохранения",
                "Не удалось сохранить данные"
            )
            return False

        self.tasks = new_tasks
        self.refresh_view(selected=new_task)

        return True

    def delete_task(self):
        task = self.selected_task()

        if task is None:
            messagebox.showerror(
                "Ошибка",
                "Сначала выберите задачу"
            )
            return

        answer = messagebox.askyesno(
            "Подтверждение",
            f"Удалить задачу «{task.title}»?"
        )

        if not answer:
            return

        new_tasks = list(self.tasks)
        new_tasks.remove(task)

        try:
            result = save_data(new_tasks)

        except (OSError, ValueError, TypeError) as error:
            messagebox.showerror(
                "Ошибка сохранения",
                str(error)
            )
            return

        if result is False:
            messagebox.showerror(
                "Ошибка сохранения",
                "Не удалось сохранить данные"
            )
            return

        self.tasks = new_tasks
        self.refresh_view()

    def show_statistics(self):
        counts = {
            "regular": 0,
            "urgent": 0,
            "scheduled": 0,
            "recurring": 0
        }

        for task in self.tasks:
            counts[task.task_type] += 1

        text = (
            f"Всего задач: {len(self.tasks)}\n"
            f"Обычных: {counts['regular']}\n"
            f"Срочных: {counts['urgent']}\n"
            f"Запланированных: {counts['scheduled']}\n"
            f"Повторяющихся: {counts['recurring']}"
        )

        messagebox.showinfo("Статистика", text)

    def show_task_details(self, task):
        text = (
            f"Категория: {task.category}\n"
            f"Название: {task.title}\n"
            f"Описание: {task.description}\n"
            f"Приоритет: {task.priority}\n"
            f"Сложность: {task.complexity}\n"
            f"Статус: {task.status}\n"
            f"Выполнена: {task.completed}\n"
            f"Дата начала: {task.date_start}\n"
            f"Срок выполнения: {task.timeline} ч.\n"
            f"{task.get_details()}\n"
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
