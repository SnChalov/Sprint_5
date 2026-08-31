import random


def generate_email():
    number = random.randint(100, 999)
    return f"ChalovFedor53{number}@yandex.ru"


def generate_password():
    return f"StrongBurger{random.randint(1000, 9999)}"
    