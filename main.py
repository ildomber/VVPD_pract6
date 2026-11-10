import numpy as np

def make_arr_of_squares(raw_matrix: list):
    print(np.power(raw_matrix, 2))


def find_diagonal_int_sum(raw_matrix: list):
    array = np.diag(raw_matrix)
    print(sum(i for i in array if i.is_integer()))


def find_row_with_max_sum(raw_matrix: list):
    np_array = np.array(raw_matrix)
    rows_sum = np_array.sum(axis=1)
    max_row_index = rows_sum.argmax()
    print(np_array[max_row_index])


def find_indexes_of_max_element(raw_matrix: list):
    np_array = np.array(raw_matrix)
    max_element = np_array.argmax()
    row, column = np.unravel_index(max_element, np_array.shape)
    print(row, column)


def find_sum_of_positive_elements_in_rows_without_zeroes(raw_matrix: list):
    np_array = np.array(raw_matrix)
    no_zeros = ~(np_array == 0).any(axis=1)
    filtered_rows = np_array[no_zeros]
    positive_sums = np.where(filtered_rows > 0, filtered_rows, 0).sum(axis=1)
    print(positive_sums)


def inputs():
    rows_quantity = int(input("Введите количество строк в вашем массиве: "))
    columns_quantity = int(input("Введите количество столбцов в вашем массиве: "))
    data = str(input("По порядку слева направо для каждой строки"
                     f" введите {rows_quantity * columns_quantity} вещественных\n"
                     f"чисел (числа) для массива через "
                     "пробел. Для ввода дробей используйте точку.\n"
                     "Пример ввода: 1 2 3 0.1 0.2 0.3\nВвод: ")).split(" ")
    matrix = [[0 for _ in range(columns_quantity)] for _ in range(rows_quantity)]
    data_index = 0
    for i in range(rows_quantity):
        for j in range(columns_quantity):
            matrix[i][j] = float(data[data_index])
            data_index += 1

    return matrix

while True:

    print("ВАРИАНТ 6")
    raw_matrix = inputs()

    while True:

        print("ВЫБЕРИТЕ ДЕЙСТВИЕ:"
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
              "\n6. Назад")

        while True:

            action = input()
            try:
                action = int(action)
                if action not in (0, 1, 2, 3, 4, 5, 6):
                    raise ValueError
            except ValueError:
                print("Введите число от 0 до 6")
            else:
                break

        if action == 0:
            print(np.array(raw_matrix))

        if action == 1:
            make_arr_of_squares(raw_matrix)

        if action == 2:
            find_row_with_max_sum(raw_matrix)

        if action == 3:
            make_arr_of_squares(raw_matrix)

        if action == 4:
            find_indexes_of_max_element(raw_matrix)

        if action == 5:
            find_sum_of_positive_elements_in_rows_without_zeroes(raw_matrix)

        if action == 6:
            break
