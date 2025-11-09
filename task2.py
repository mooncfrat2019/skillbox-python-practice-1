def main():
    print("\n=== Задача 2. Слишком большие числа ===")

    try:
        number = int(input("Введите число: "))

        if number < 0:
            print("Число должно быть положительным.")
            return

        if number == 0:
            print("Кол-во цифр в числе: 1")
            return

        count = 0
        temp = number

        while temp > 0:
            count += 1
            temp = temp // 10

        print(f"Кол-во цифр в числе: {count}")

    except ValueError:
        print("Ошибка: введите целое число.")