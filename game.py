import random
import time
import os



def generate_numbers(length):
    return [random.randint(0, 9) for _ in range(length)]



def show_numbers(numbers):
    print("Memorize this:\n")
    print(" ".join(str(n) for n in numbers))
    time.sleep(3)
    os.system("cls" if os.name == "nt" else "clear")


def check_answer(numbers, user_input):
    try:
        guessed = list(map(int, user_input.strip().split()))
        return guessed == numbers
    except ValueError:
        return False