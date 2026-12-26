xb = float(input("Введите Xbeg = "))
xe = float(input("Введите Xend = "))
dx = float(input("Введите Dx = "))
eps = float(input("Введите Eps = "))

if not -1 <= xb <= xe < 1 or dx <= 0 or eps <= 0:
    print("Проверьте границы, шаг и точность")
else:
    print("Значения ln(1-x)")
    print("+----------+---------------+----------+")
    print("|     X    |       Y       |     N    |")
    print("+----------+---------------+----------+")
    xt = xb
    i = 0
    while i <= (xe - xb) / dx + 1e-12:
        an = -xt
        y = an
        n = 1
        limit = eps
        if xt > 0:
            limit = eps * (1 - xt)

        while n < 10000000:
            k = xt * n / (n + 1)
            an = an * k
            if abs(an) <= limit:
                break
            y = y + an
            n = n + 1
        if n == 10000000:
            print("Для заданной точности нужно больше членов")
            break
        print("|{0:9.4f} |{1:14.9f} |{2:9} |".format(xt, y, n))
        i = i + 1
        xt = xb + i * dx
        if xt > xe:
            xt = xe
    print("+----------+---------------+----------+")
