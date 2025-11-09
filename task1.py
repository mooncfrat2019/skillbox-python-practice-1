def main():
    print("\n=== Задача 1. Кубы чисел ===")

    try:
        N = int(input("Введите число: "))

        if N <= 0:
            print("Число должно быть положительным.")
            return

        i = 1
        while i <= N:
            result = i ** 3
            print(f"{i} ** 3 = {result}")
            i += 1

    except ValueError:
        print("Ошибка: введите целое число.")