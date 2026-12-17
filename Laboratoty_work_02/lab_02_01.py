from math import sqrt

x = float(input("Введите значение X = "))

if -8 <= x <= 10:
    if x < -5:
        y = -3
    elif x < -3:
        y = 1.5 * (x + 3)
    elif x <= 3:
        y = sqrt(9 - x**2)
    elif x < 8:
        y = 0.6 * (x - 3)
    else:
        y = 3
    print("X = {0:.2f} Y = {1:.4f}".format(x, y))
else:
    print("X вне отрезка [-8, 10]")
