import task1
import task2
import task3
import task4
import task5

def main():
    print("=== ПРОГРАММА ДЛЯ ВЫПОЛНЕНИЯ ЗАДАНИЙ ===\n")

    # Задание 1
    print("=" * 3)
    print("ЗАДАНИЕ 1: Кубы чисел")
    print("=" * 3)
    task1.main()

    # Задание 2
    print("\n" + "=" * 3)
    print("ЗАДАНИЕ 2: Слишком большие числа")
    print("=" * 3)
    task2.main()

    # Задание 3
    print("\n" + "=" * 3)
    print("ЗАДАНИЕ 3: Обычный день на работе")
    print("=" * 3)
    task3.main()

    # Задание 4
    print("\n" + "=" * 3)
    print("ЗАДАНИЕ 4: Вклады")
    print("=" * 3)
    task4.main()

    # Задание 5
    print("\n" + "=" * 3)
    print("ЗАДАНИЕ 5: Игра «Угадай число»")
    print("=" * 3)
    task5.main()

    print("\n" + "=" * 3)
    print("ВСЕ ЗАДАНИЯ ВЫПОЛНЕНЫ!")
    print("=" * 3)

if __name__ == "__main__":
    main()