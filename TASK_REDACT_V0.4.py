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

#V 0.4
print("===TASK REDACT V0.4===")
print("Автор: Тулупов Кирилл\n")

menu = [
    "1. Создать задачу",
    "2. Просмотр задач",
    "3. Статистика",
    "4. Завершить работу",
]
created_count = 0

title = ""
category = ""
description = ""
data_start = "20.11.2026"

user_name = input("Введите ваше имя: ")
print (f"Здравствуйте,  {user_name}!")
while True: 
    print ()
    for i in range(20):
        print("-", end="")
    print ("\n")
    for item in menu:
        print (item)
    choice = input("Введите от 1 до 4: ")
    
    match choice:
        case "1":
            print ()
            for i in range(20):
                print("-", end="")
            print ("\n\n===Создание новой задачи===")
            title = input("Введите название задачи: ") #str
            category = input("Введите категорию: ") #str
            description = input("Введите описание: ") #str
            data_start =  input("Введите дату начала: ") #str
            completed = False #bool
            while True:
                timeline = float(input("Введите срок выполнения:")) #float
                if timeline >= 0:
                    break
                print ("Срок не может быть отрицательным")
            while True:
                priority = int(input("Введите приоритет задачи от 1 до 5: ")) #int
                if priority >= 1 and priority <= 5:
                    break
                print("Ошибка: приоритет должен быть от 1 до 5")
            while True:
                complexity = int(input("Введите сложность задачи от 1 до 10: "))
                if complexity >= 1 or complexity <= 10:
                    break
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
            created_count += 1

        case "2":
            print ()
            for i in range(20):
                print("-", end="")
            print("\n\n===НОВАЯ ЗАДАЧА===")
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
                print("!!!Критически важная задача!!!")
        case "3": 
            print (f"Количество задач: {created_count}")
        case "4":
            break
        case _:
            print("Не известная команда")
    














