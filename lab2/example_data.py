"""Генерация ключей для анализа функции."""
import random
import string

from lab2.lab_code import add_element


def generate_keys(n):
    keys = set()
    while len(keys) < n:
        first_two_digits = f'{random.randint(0, 99):02d}'
        first_letter = random.choice(string.ascii_uppercase)
        second_letter = random.choice(string.ascii_uppercase)
        last_two_digits = f'{random.randint(0, 99):02d}'
        key = first_two_digits + first_letter + second_letter + last_two_digits
        keys.add(key)
    return list(keys)


keys = generate_keys(1000)
for key in keys:
    add_element(key)
