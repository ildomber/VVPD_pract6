import numpy as np

def make_arr_of_squares(raw_matrix: list):
    print(np.power(raw_matrix, 2))


def find_diagonal_int_sum(raw_matrix: list):
    array = np.diag(raw_matrix)
    print(sum(i for i in array if i.is_integer()))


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

        if action == 3:
            find_diagonal_int_sum(raw_matrix)

        if action == 6:
            break
