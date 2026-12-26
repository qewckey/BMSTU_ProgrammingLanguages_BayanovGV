file = open("input2.txt", "r", encoding="utf-8-sig")
file_output = open("output2.txt", "w", encoding="utf-8")
for line in file:
    if line.strip() == "":
        continue
    arr = []
    for x in line.split():
        arr.append(float(x))
    n = len(arr)
    if n > 30:
        file_output.write("Слишком много элементов\n")
        continue
    print("До:", arr, file=file_output)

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

    print("Минимум = {0:g}, сумма = {1:g}".format(amin, asum), file=file_output)
    print("После:", arr, file=file_output)


file.close()
file_output.close()
