"""Проверка корректности ключа."""
from lab2.constants import KEY_LENGTH


def validate_key(key):
    if len(key) != KEY_LENGTH:
        return False
    if not (key[0].isdigit() and key[1].isdigit()):
        return False
    if not (key[2].isalpha() and key[2].isupper()):
        return False
    if not (key[3].isalpha() and key[3].isupper()):
        return False
    if not (key[4].isdigit() and key[5].isdigit()):
        return False
    return True
