#менеджер задач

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

#V 0.2
print("===TASK REDACT V0.3===")
print("Автор: Тулупов Кирилл")

user_name = input("Введите ваше имя: ")
print (f"Здравствуйте,  {user_name}!")
print ("1. Создать задачу")
print ("2. Просмотр задач")
print ("3. Редактировать")
print ("4. Удалить задачу")

title = input("Введите название задачи: ") #str
category = input("Введите категорию: ") #str
description = input("Введите описание: ") #str
data_start =  input("Введите дату начала: ") #str
timeline = float(input("Введите срок выполнения:")) #float
completed = False #bool
priority = int(input("Введите приоритет задачи от 1 до 5: ")) #int
if priority < 1 or priority > 5:
    print("Ошибка: приоритет должен быть от 1 до 5")
complexity = int(input("Введите сложность задачи от 1 до 10: "))
if complexity < 1 or complexity > 10:
    print("Ошибка: сложность должна быть от 1 до 10")

cost = priority * complexity * 2
significance = priority * timeline

if priority == 5:
    priority_name = "критический"
elif priority >= 3:
    priority_name = "средний"
else:
    priority_name = "низкий"

if complexity > 8:
    complexity_name =  "очень сложная"
elif complexity >= 7:
    complexity_name =  "сложная"
elif complexity >= 4:
    complexity_name =  "нормальная"
else:
    complexity_name =  "легкая"

if not completed:
    completed_name = "не выполнен"
else:
    completed_name = "выполнен"


print()
print("===НОВАЯ ЗАДАЧА===")
print(f"Название: {title}")
print(f"Категория: {category}")
print(f"Описание: {description}")
print(f"Дата создания: {data_start}")
print(f"Срок выполнения(в часах): {timeline}")
print(f"Статус выполнения: {completed_name}")
print(f"Приоритет: {priority} ({priority_name})")
print(f"Сложность: {complexity} ({complexity_name})")
print(f"Стоимость работы: {cost}")
print(f"Важность задачи: {significance}")

if priority == 5 and timeline < 5:
    print("Критически важная задача")



