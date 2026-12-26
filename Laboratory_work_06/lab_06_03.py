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


file = open("input3.txt", "r", encoding="utf-8-sig")
file_output = open("output3.txt", "w", encoding="utf-8")
n, m = map(int, file.readline().split())
array = []
flag = True
for line in file:
    if line.strip() != "":
        row = []
        for x in line.split():
            row.append(int(x))
        if len(row) != m:
            flag = False
        array.append(row)

if n <= 0 or m <= 0 or len(array) != n or not flag:
    print("Размеры не совпадают", file=file_output)
else:
    for row in array:
        for x in row:
            print("{0:4}".format(x), end="", file=file_output)
        print(file=file_output)

    total = 0
    for i, s in row_sums(array):
        print("Строка {0}, сумма = {1}".format(i, s), file=file_output)
        total = total + s
    print("Общая сумма =", total, file=file_output)
    points = saddles(array)
    if points:
        print("Седловые точки:", points, file=file_output)
    else:
        print("Седловых точек нет", file=file_output)

file.close()
file_output.close()
