"""Создание и работа с хеш-таблицей."""
from lab2.constants import SEGMENTS
from lab2.validator import validate_key


hash_table = [[] for _ in range(SEGMENTS)]
segment_access_count = [0 for _ in range(SEGMENTS)]


def hash_function(key):
    first_part = int(key[0:2])
    second_part = key[2:4]
    third_part = int(key[4:6])
    first_value = ord(second_part[0]) - 64
    second_value = ord(second_part[1]) - 64
    value_letters = (first_value - 1) * 26 + second_value
    hash_value = (
        (first_part * 1000 + int(value_letters)) * 10 + third_part
    ) % SEGMENTS
    return hash_value


def add_element(key, value=''):
    if not validate_key(key):
        print('Некорректный формат ключа.')
        return
    index = hash_function(key)
    if len(hash_table[index]) >= SEGMENTS:
        print('Расширение таблицы из-за переполнения')
        expand_table()
        index = hash_table(key)
    segment_access_count[index] += 1
    segment = hash_table[index]
    for item in segment:
        if item['key'] == key:
            print('Ключ уже существует.')
            return
    segment.append({'key': key, 'value': value})
    print(f'Элемент с ключом {key} добавлен в сегмент {index}.')


def view_table():
    print('Таблица:')
    for i, segment in enumerate(hash_table):
        if not segment:
            print(f'[{i}]: пусто')
        else:
            for item in segment:
                print(f'ключ: {item["key"]}, значение: {item["value"]}')


def find_by_key(key):
    if not validate_key(key):
        print('Некорректный формат ключа.')
        return None
    index = hash_function(key)
    segment_access_count[index] += 1
    segment = hash_table[index]
    for item in segment:
        if item['key'] == key:
            return item
    print('Ключ не найден.')
    return None


def find_by_segment(segment_index):
    if 0 <= segment_index < SEGMENTS:
        return hash_table[segment_index]
    else:
        print('Некорректный индекс сегмента.')
        return []


def delete_element(key):
    if not validate_key(key):
        print('Некорректный формат ключа.')
        return
    index = hash_function(key)
    segment_access_count[index] += 1
    segment = hash_table[index]
    for i, item in enumerate(segment):
        if item['key'] == key:
            del segment[i]
            print(f'Элемент с ключом {key} удален из сегмента {index}.')
            reassign_keys()
            return
    print('Ключ не найден.')


def reassign_keys(index):
    segment = hash_table[index]
    items = segment.copy()
    hash_table[index] = []
    for item in items:
        new_index = hash_function(item['key'])
        hash_table[new_index].append(item)


def expand_table():
    global hash_table, segment_access_count, SEGMENTS
    prev_segments = hash_table
    SEGMENTS = int(SEGMENTS * 1.5)
    new_hash_table = [[] for _ in range(SEGMENTS)]
    new_access_count = [0 for _ in range(SEGMENTS)]
    for segment in prev_segments:
        for item in segment:
            new_index = hash_function(item['key']) % SEGMENTS
            new_hash_table[new_index].append(item)
    hash_table = new_hash_table
    segment_access_count.clear()
    segment_access_count.extend(new_access_count)
    print(f'Таблица расширена. Новое количество сегментов: {SEGMENTS}')


def export_segments(file_name='segment_counts.txt'):
    with open(file_name, 'w') as f:
        f.write('Segment,AccessCount\n')
        for i, count in enumerate(segment_access_count):
            f.write(f'{i},{count}\n')
    print(f'Данные выгружены в файл {file_name}')
