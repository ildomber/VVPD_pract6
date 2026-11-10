"""Практическая работа #4, вариант 6"""
from random import randint
import numpy as np

PROGRAM = True

def make_arr_of_squares(raw_matx: list):
    """В двумерном массиве заменяет все элементы их квадратами"""
    print(np.power(raw_matx, 2))


def find_row_with_max_sum(raw_matx: list):
    """Находит строку с наибольшей суммой элементов"""
    np_array = np.array(raw_matx)
    rows_sum = np_array.sum(axis=1)
    max_row_index = rows_sum.argmax()
    print(np_array[max_row_index])


def find_diagonal_int_sum(raw_matx: list):
    """Находит сумму всех элементов двумерного массива
     целых чисел, расположенных на главной диагонали"""
    array = np.diag(raw_matx)
    print(sum(i for i in array if i.is_integer()))


def find_indexes_of_max_element(raw_matx: list):
    """Находит номер строки и столбца
    максимального элемента двумерного массива."""
    np_array = np.array(raw_matx)
    max_element = np_array.argmax()
    row = np.unravel_index(max_element, np_array.shape)[0]
    column = np.unravel_index(max_element, np_array.shape)[1]
    print(row, column)


def find_sum_of_positive_elements_in_rows_without_zeroes(raw_matx: list):
    """Составляет программу вычисления суммы
    тех положительных элементов двумерного
    массива А, которые стоят в строках, не
    содержащих нулевых элементов."""
    np_array = np.array(raw_matx)
    no_zeros = ~(np_array == 0).any(axis=1)
    filtered_rows = np_array[no_zeros]
    positive_sums = np.where(filtered_rows > 0, filtered_rows, 0).sum(axis=1)
    print(positive_sums)

def range_input():
    """Задаёт диапазон"""
    while True:

        start = input("Введите наименьшее возможное "
                      "значение в диапазоне: ")
        try:
            start = int(start)
        except ValueError:
            print("ОШИБКА: Введите число")
            continue

        end = input("Введите наибольшее возможное "
                    "значение в диапазоне: ")
        try:
            end = int(end)
        except ValueError:
            print("ОШИБКА: Введите число")
            continue
        if end < start:
            print("ОШИБКА: Задан неверный диапазон")
            continue
        break

    return start, end


def matrix_size_input():
    """ Вычисляет количество строк и
    столбцов двумерного массива"""
    while True:

        rows_quantity = input("Введите количество "
                              "строк в вашем массиве: ")
        try:
            rows_quantity = int(rows_quantity)
            break
        except ValueError:
            print("ОШИБКА: Введите число")

    while True:

        columns_quantity = input("Введите количество "
                                 "столбцов в вашем массиве: ")
        try:
            columns_quantity = int(columns_quantity)
            break
        except ValueError:
            print("ОШИБКА: Введите число")

    return rows_quantity, columns_quantity


def make_matrix(rows_q, columns_q, data):
    """Создаёт двумерный массив numpy"""
    data_index = 0
    matrix = [[0 for _ in range(columns_q)] for _ in range(rows_q)]
    for i in range(rows_q):
        for j in range(columns_q):
            matrix[i][j] = float(data[data_index])
            data_index += 1
    return matrix


def inputs():
    """Строит матрицу"""
    global PROGRAM
    while PROGRAM:

        rows_quantity, columns_quantity = matrix_size_input()

        while PROGRAM:

            print("------------------------------------------------------"
                  "\nВЫБЕРИТЕ СПОСОБ ЗАПОЛНЕНИЯ МАССИВА:"
                  "\n0. Вручную"
                  "\n1. Автоматически"
                  "\n2. Назад"
                  "\n3. Завершить программу\n"
                  "------------------------------------------------------")
            filling_method = input()

            try:
                filling_method = int(filling_method)
                if filling_method not in (0, 1, 2, 3):
                    raise ValueError
                break
            except ValueError:
                print("ОШИБКА: Введите число от 0 до 3")

        if filling_method == 0:
            datas = str(input("По порядку слева направо для каждой строки"
                             f" введите {rows_quantity * columns_quantity}"
                             " вещественных\n"
                             f"чисел (числа) для массива через "
                             "пробел. Для ввода дробей используйте точку.\n"
                             "Пример ввода: 1 2 3 0.1 "
                             "0.2 0.3\nВвод: ")).split(" ")
            return make_matrix(rows_quantity, columns_quantity, datas)

        if filling_method == 1:
            start, end = range_input()
            datas = [randint(start, end)
                     for _ in range(rows_quantity * columns_quantity)]
            random_matrix = make_matrix(rows_quantity, columns_quantity, datas)
            print("Ваша автоматически сгенерированная"
                  f" матрица:\n{np.array(random_matrix)}")
            return random_matrix

        if filling_method == 2:
            continue

        PROGRAM = False
    return None


PROGRAM = True
while PROGRAM:

    print("ВАРИАНТ 6")
    raw_matrix = inputs()

    while PROGRAM:

        print("------------------------------------------------------"
              "\nВЫБЕРИТЕ ДЕЙСТВИЕ:"
              "\n0. Просмотреть массив;"
              "\n1. Возвести все элементы матрицы в квадрат;"
              "\n2. Найти строку с наибольшей суммой элементов;"
              "\n3. Найти сумму всех элементов двумерного массива"
              " целых чисел, расположенных на главной диагонали;"
              "\n4. Найти номер строки и столбца максимального"
              " элемента двумерного массива;"
              "\n5. Вычисление суммы тех положительных"
              " элементов двумерного\nмассива, которые"
              " стоят в строках, не содержащих нулевых элементов;"
              "\n6. Назад"
              "\n7. Завершить программу\n"
              "------------------------------------------------------")

        while PROGRAM:

            action = input()
            try:
                action = int(action)
                if action not in (0, 1, 2, 3, 4, 5, 6, 7):
                    raise ValueError
            except ValueError:
                print("ОШИБКА: Введите число от 0 до 7")
            else:
                break

        if action == 0:
            print(np.array(raw_matrix))

        if action == 1:
            make_arr_of_squares(raw_matrix)

        if action == 2:
            find_row_with_max_sum(raw_matrix)

        if action == 3:
            find_diagonal_int_sum(raw_matrix)

        if action == 4:
            find_indexes_of_max_element(raw_matrix)

        if action == 5:
            find_sum_of_positive_elements_in_rows_without_zeroes(raw_matrix)

        if action == 6:
            break

        if action == 7:
            PROGRAM = False
