from random import randint


def create_array(n, m):
    array = []
    for i in range(n):
        array.append([])
        for j in range(m):
            array[i].append(randint(-10, 10))
    return array


def row_sums(array):
    sums = []
    for i in range(len(array)):
        flag = False
        s = 0
        for j in range(len(array[i])):
            s = s + array[i][j]
            if array[i][j] < 0:
                flag = True
        if flag:
            sums.append((i + 1, s))
    return sums


def saddles(array):
    points = []
    for i in range(len(array)):
        amin = array[i][0]
        for j in range(len(array[i])):
            if array[i][j] < amin:
                amin = array[i][j]
        for j in range(len(array[i])):
            if array[i][j] == amin:
                flag = True
                for k in range(len(array)):
                    if array[k][j] > amin:
                        flag = False
                        break
                if flag:
                    points.append((i + 1, j + 1))
    return points


n = int(input("Введите число строк N = "))
m = int(input("Введите число столбцов M = "))
if n <= 0 or m <= 0:
    print("Размеры должны быть положительными")
else:
    array = create_array(n, m)
    for row in array:
        for x in row:
            print("{0:4}".format(x), end="")
        print()

    total = 0
    for i, s in row_sums(array):
        print("Строка {0}, сумма = {1}".format(i, s))
        total = total + s
    print("Общая сумма =", total)
    points = saddles(array)
    if points:
        print("Седловые точки:", points)
    else:
        print("Седловых точек нет")
