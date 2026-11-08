import numpy as np

def inputs():
    rows_quantity = int(input("Введите количество строк в вашем массиве: "))
    columns_quantity = int(input("Введите количество столбцов в вашем массиве: "))
    data = str(input("По порядку слева направо для каждой строки"
                     f" введите {rows_quantity * columns_quantity} вещественных\n"
                     f"чисел (числа) для массива через "
                     "пробел. Для ввода дробей используйте точку.\n"
                     "Пример ввода: 1 2 3 0.1 0.2 0.3\nВвод: ")).split(" ")
    matrix = []
    row = []
    for index in range(rows_quantity * columns_quantity):
        if len(row) != columns_quantity:
            row.append(int(data[index]))
            if index == rows_quantity * columns_quantity - 1:
                matrix.append(row)
        else:
            matrix.append(row)
            row = [int(data[index])]
    return matrix, rows_quantity, columns_quantity

def main():
    print("ВАРИАНТ 6")
    raw_matrix, rows_quantity, columns_quantity = inputs()

    def choose_action():
        action = int(input())
        try:
            action = int(action)
        except ValueError:
            print("Введите число от 1 до 6")
            choose_action()
        return action

    print("ВЫБЕРИТЕ ДЕЙСТВИЕ:"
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
    action = choose_action()

    def func1():
        matrix = []
        for row_index in range(rows_quantity):
            row = []
            for raw_element in raw_matrix[row_index]:
                row.append(raw_element ** 2)
            matrix.append(row)
        np_matrix = np.array(matrix)
        print("Преобразованная матрица:\n"
              f"{np_matrix}\n"
              "Нажмите enter, чтобы вернуться назад")
        input()
        main()

    if action == 1:
        func1()

    #def func2():
    #    matrix = []
    #    max_sum = float("-inf")
    #    for row_index in range(rows_quantity):

    print(func1())

    return
main()
