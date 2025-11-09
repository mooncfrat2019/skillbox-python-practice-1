def main():
    print("\n=== Задача 4. Вклады ===")

    try:
        X = float(input("Вклад в банке: "))
        P = float(input("Проценты: "))
        Y = float(input("Порог вклада: "))

        if X <= 0 or P <= 0 or Y <= 0:
            print("Все значения должны быть положительными.")
            return

        if X >= Y:
            print("Вклад уже достиг или превысил пороговое значение.")
            return

        years = 0
        current_amount = X

        print("\nРасчет роста вклада:")
        while current_amount < Y:
            years += 1
            interest = current_amount * P / 100
            current_amount += interest
            current_amount = int(current_amount * 100) / 100  # Отбрасываем дробную часть копеек

            print(f"{years} год. {current_amount - interest:.0f} + {P}% = {current_amount:.0f}")

        print(f"\nКол-во лет для достижения порога: {years}")

    except ValueError:
        print("Ошибка: введите числовые значения.")