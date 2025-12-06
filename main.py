from lab2.lab_code import (
    add_element,
    delete_element,
    export_segments,
    find_by_key,
    find_by_segment,
    view_table
)


def main():
    while True:
        print('\nВыберите действие:')
        print('1. Добавить элемент')
        print('2. Просмотреть таблицу')
        print('3. Найти по ключу')
        print('4. Найти по сегменту')
        print('5. Удалить элемент')
        print('6. Экспортировать для гистограммы')
        print('7. Выход')
        choice = input('Введите номер действия: ')

        if choice == '1':
            key = input('Введите ключ в формате ццББцц: ')
            value = input('Введите значение: ')
            add_element(key, value)
        elif choice == '2':
            view_table()
        elif choice == '3':
            key = input('Введите ключ для поиска: ')
            item = find_by_key(key)
            if item:
                print(f'Найден элемент: {item}')
            else:
                print('Элемент не был найден.')
        elif choice == '4':
            try:
                segment = int(input('Введите номер сегмента от 0 до 1499: '))
                segment_data = find_by_segment(segment)
                print(
                    f'Содержимое сегмента {segment}: {segment_data}'
                )
            except ValueError:
                print('Некорректный ввод.')
        elif choice == '5':
            key = input('Введите ключ для удаления: ')
            delete_element(key)
        elif choice == '6':
            data = export_segments()
            print('Данные для гистограммы:\n', data)
        elif choice == '7':
            print('Выход.')
            break
        else:
            print('Попробуйте еще раз.')


if __name__ == '__main__':
    main()
