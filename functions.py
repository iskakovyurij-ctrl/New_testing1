"""Функции из домашних заданий модуля «Основы Python»."""


def calculator(a, b, op):
    """
    Задание 1. Простой калькулятор.

    :param a: первое число
    :param b: второе число
    :param op: операция из {'+', '-', '*', '/'}
    :return: результат операции
    :raises ValueError: при неизвестной операции
    :raises ZeroDivisionError: при делении на ноль
    """
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b
    raise ValueError(f"Неизвестная операция: {op}")


def count_letters(text):
    """
    Задание 2. Подсчёт гласных и согласных (русский алфавит).

    :param text: строка
    :return: кортеж (гласные, согласные)
    """
    vowels_set = set("аеёиоуыэюя")
    consonants_set = set("бвгджзйклмнпрстфхцчшщ")

    vowels = 0
    consonants = 0

    for ch in text.lower():
        if ch in vowels_set:
            vowels += 1
        elif ch in consonants_set:
            consonants += 1

    return vowels, consonants


def find_duplicates(items):
    """
    Задание 3. Поиск дубликатов в списке.

    Возвращает список уникальных элементов, встречающихся более одного раза,
    в порядке первого появления дубликата.

    :param items: список
    :return: список дубликатов
    """
    seen = set()
    duplicates = []
    for item in items:
        if item in seen and item not in duplicates:
            duplicates.append(item)
        seen.add(item)
    return duplicates
