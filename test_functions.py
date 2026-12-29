"""Unit-тесты для домашних заданий модуля «Основы Python»."""

import pytest

from functions import calculator, count_letters, find_duplicates


# ---------------------------------------------------------------------------
# Задание 1. Калькулятор
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "a, b, op, expected",
    [
        (2, 3, '+', 5),          # целые
        (-5, 5, '+', 0),         # отрицательное + положительное
        (0, 0, '+', 0),          # граничный случай
        (10, 3, '-', 7),         # вычитание
        (3, 10, '-', -7),        # отрицательный результат
        (4, 5, '*', 20),         # умножение
        (-2, -3, '*', 6),        # минус на минус
        (10, 2, '/', 5.0),       # деление нацело
        (7, 2, '/', 3.5),        # дробный результат
    ],
    ids=[
        "add_ints", "add_negative", "add_zeros",
        "sub_positive", "sub_negative",
        "mul_ints", "mul_negatives",
        "div_exact", "div_float",
    ],
)
def test_calculator_valid(a, b, op, expected):
    """Позитивные сценарии калькулятора."""
    assert calculator(a, b, op) == expected


@pytest.mark.parametrize(
    "a, b, op",
    [
        (1, 0, '/'),
        (0, 0, '/'),
        (-5, 0, '/'),
    ],
    ids=["one_div_zero", "zero_div_zero", "neg_div_zero"],
)
def test_calculator_zero_division(a, b, op):
    """Деление на ноль должно бросать ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        calculator(a, b, op)


@pytest.mark.parametrize(
    "op",
    ['%', '^', 'x', '', 'plus'],
    ids=["percent", "caret", "letter", "empty", "word"],
)
def test_calculator_invalid_operator(op):
    """Неизвестный оператор должен бросать ValueError."""
    with pytest.raises(ValueError):
        calculator(1, 1, op)


# ---------------------------------------------------------------------------
# Задание 2. Подсчёт гласных и согласных
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "text, expected",
    [
        ("Привет", (2, 4)),                # 'и','е' — гласные; 'п','р','в','т' — согласные
        ("Молоко", (3, 3)),                # 'о','о','о' | 'м','л','к'
        ("ёЁ", (2, 0)),                    # регистр и 'ё'
        ("12345", (0, 0)),                 # только цифры
        ("   !@#", (0, 0)),                # пробелы и символы
        ("", (0, 0)),                      # пустая строка
        ("АБВГД", (1, 4)),                 # все прописные
        ("съешь ещё этих мягких булок", (8, 13)),
    ],
    ids=[
        "word", "milk", "yo_upper_lower", "digits_only",
        "punctuation", "empty", "uppercase", "pangram_like",
    ],
)
def test_count_letters(text, expected):
    """Подсчёт гласных/согласных для разных входов."""
    assert count_letters(text) == expected


# ---------------------------------------------------------------------------
# Задание 3. Поиск дубликатов
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "items, expected",
    [
        ([1, 2, 3, 2, 1], [2, 1]),          # повторяются в порядке появления
        ([1, 1, 1], [1]),                   # один дубликат много раз
        ([1, 2, 3], []),                    # дубликатов нет
        ([], []),                           # пустой список
        (["a", "b", "a", "c", "b"], ["a", "b"]),
        ([0, -1, 0, -1, 2], [0, -1]),       # с нулём и отрицательными
    ],
    ids=[
        "ints_with_dups", "same_repeated", "no_dups",
        "empty", "strings", "zero_and_negative",
    ],
)
def test_find_duplicates(items, expected):
    """Поиск дубликатов на разных типах входных данных."""
    assert find_duplicates(items) == expected
