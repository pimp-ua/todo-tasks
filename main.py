print("========== Добро пожаловать в менеджер задач в терминале ==========")

try:
    with open("tasks.txt", "r", encoding="utf-8") as file:
        tasks = [line.strip() for line in file.readlines()]
except FileNotFoundError:
    tasks = []


def save_tasks():
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


def get_task():
    print("Ваш список задач:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")


while True:

    print("""
    [1] Добавить задачу
    [2] Показать все задачи
    [3] Удалить задачу
    [4] Выйти
    """)
    user_number = input("Выбери нужный пункт: ")
    if user_number == "1":
        print("===== Ты выбрал 'Добавить задачу' =====")
        user_tasks = input("Напиши задачу которую хочешь добавить: ")
        tasks.append(user_tasks)
        save_tasks()
        print(f"Вы добавили задачу в свой список: {user_tasks}")

    elif user_number == "2":
        print("===== Ты выбрал 'Показать все задачи' =====")
        if len(tasks) >= 1:
            get_task()
        else:
            print("Ваш список пуст")

    elif user_number == "3":
        while True:
            print("===== Ты выбрал 'Удалить задачу' =====")
            if len(tasks) >= 1:
                get_task()
                try:
                    del_user = int(
                        input("Напиши номер задачи которую хочешь удалить: ")
                    )
                    if 1 <= del_user <= len(tasks):
                        tasks.pop(del_user - 1)
                        print("Вы удалил задачу")
                        save_tasks()
                        break
                    else:
                        print("Ошибка: задачи с таким номером не существует.")
                except ValueError:
                    print("Ошибка: пожалуйста, введите число, а не буквы.")
            else:
                print("Ваш список пуст")

    elif user_number == "4":
        print("===== Ты выбрал 'Выйти' =====")
        print("===== ПОКА =====")
        break

    else:
        print("Вы ввели что-то не то")
