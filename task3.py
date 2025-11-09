def main():
    print("\n=== Задача 3. Обычный день на работе ===")

    total_tasks = 0
    wife_called = False
    already_answered = False

    print("Начался восьмичасовой рабочий день.\n")

    hour = 1
    while hour <= 8:
        print(f"{hour}-й час")

        try:
            tasks = int(input("Сколько задач решит Максим? "))
            total_tasks += tasks

            if not already_answered:
                call = input("Звонит жена. Взять трубку? (1 — да, 0 — нет): ")
                if call == "1":
                    wife_called = True
                    already_answered = True
            else:
                print("(Жена больше не звонит)")

            print()
            hour += 1

        except ValueError:
            print("Ошибка: введите целое число.")

    print(f"Рабочий день закончился. Всего выполнено задач: {total_tasks}")
    if wife_called:
        print("Нужно зайти в магазин.")