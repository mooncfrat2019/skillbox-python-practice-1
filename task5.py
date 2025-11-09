import random

def main():
    print("\n=== Задача 5. Игра «Угадай число» ===")

    print("Загадываю число от 1 до 10...")
    secret_number = random.randint(1, 10)

    attempts = 0
    guessed = False

    while not guessed:
        try:
            guess = int(input("Введите число: "))
            attempts += 1

            if guess < secret_number:
                print("Число меньше, чем нужно. Попробуйте ещё раз!")
            elif guess > secret_number:
                print("Число больше, чем нужно. Попробуйте ещё раз!")
            else:
                guessed = True
                print(f"\nВы угадали! Число попыток: {attempts}")

        except ValueError:
            print("Ошибка: введите целое число.")