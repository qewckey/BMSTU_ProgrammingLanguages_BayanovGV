from math import sqrt

xb = float(input("Введите Xbeg = "))
xe = float(input("Введите Xend = "))
dx = float(input("Введите Dx = "))

if not -8 <= xb <= xe <= 10 or dx <= 0:
    print("Проверьте границы и шаг")
else:
    print("Значения функции по графику")
    print("+----------+------------+")
    print("|     X    |      Y     |")
    print("+----------+------------+")
    xt = xb
    i = 0
    while i <= (xe - xb) / dx + 1e-12:
        if xt < -5:
            y = -3
        elif xt < -3:
            y = 1.5 * (xt + 3)
        elif xt <= 3:
            y = sqrt(9 - xt**2)
        elif xt < 8:
            y = 0.6 * (xt - 3)
        else:
            y = 3
        print("|{0:9.3f} |{1:11.5f} |".format(xt, y))
        i = i + 1
        xt = xb + i * dx
        if xt > xe:
            xt = xe
    print("+----------+------------+")
