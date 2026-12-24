"""Запуск программы, главное меню, выбор действий"""
from storage import load_data, save_data
from operations import add_task, edit_task, show_all, find_task, filter_task, show_statistics, delete_task, sort_tasks, compare_sorting
from helpers import white_space

tasks = load_data()
STATUSES = (
    "Бэклог",
    "К выполнению",
    "В разработке",
    "На проверке",
    "Готово"
)

#########################################################

def main():

    print("===TASK REDACT V-1.0===")
    print("Автор: Тулупов Кирилл\n")

    user_name = input("Введите ваше имя: ")
    print(f"Здравствуйте,  {user_name}!")

    while True:
        white_space()
        print("\n\n1. Создать")
        print("2. Редактировать")
        print("3. Показать все")
        print("4. Поиск")
        print("5. Фильтр")
        print("6. Статистика")
        print("7. Удалить")
        print("8. Сохранить")
        print("9. Сортировка")
        print("10. Сравнение алгоритмов")
        print("0. Выход")
        
        choice = input("\nВведите от 0 до 10: ")

        match choice:

            case "1":  # создать задачу
                add_task(tasks)    
            case "2": # редактировать задачу
                edit_task(tasks, STATUSES)
            case "3":  # показать все задачи
                show_all(tasks)
            case "4":  # поиск задачи
                find_task(tasks)         
            case "5": # фильтрация
                filter_task(tasks, STATUSES)            
            case "6":  # статистика
                show_statistics(tasks, STATUSES)
            case "7":  # удалить
                delete_task(tasks)              
            case "8":  # Сохранить
                save_data(tasks)                
            case "9":
                sort_tasks(tasks)
            case "10":
                compare_sorting(tasks)
            case "0":  # выход
                save_data(tasks)
                break
            case _:
                print("\nОшибка: Не корректная команда")

if __name__ == "__main__":
    main()
