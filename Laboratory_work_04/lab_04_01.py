from random import randint

n = int(input("Число элементов массива (1..30) N = "))
if n < 1 or n > 30:
    print("Размер массива должен быть от 1 до 30")
else:
    print("Начальное состояние")
    arr = []
    for i in range(n):
        arr.append(randint(-50, 50) / 10)
        print("{0:5.1f}".format(arr[i]), end=" ")
    print()

    amin = arr[0]
    first = -1
    last = -1
    for i in range(n):
        if arr[i] < amin:
            amin = arr[i]
        if arr[i] > 0:
            if first == -1:
                first = i
            last = i

    asum = 0.0
    for i in range(first + 1, last):
        asum = asum + arr[i]

    j = n - 1
    for i in range(n - 1, -1, -1):
        if arr[i] != 0:
            arr[j] = arr[i]
            j = j - 1
    for i in range(j + 1):
        arr[i] = 0.0

    print("Минимальный элемент = {0:.1f}".format(amin))
    print("Сумма между положительными элементами = {0:.1f}".format(asum))
    print("Массив после перестановки")
    for i in range(n):
        print("{0:5.1f}".format(arr[i]), end=" ")
    print()
