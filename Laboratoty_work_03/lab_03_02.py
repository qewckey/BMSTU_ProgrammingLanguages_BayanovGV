from random import uniform

r = float(input("Введите R = "))
if r <= 0:
    print("Радиус должен быть положительным")
else:
    print("     X        Y     Res")
    print("------------------------")
    for n in range(10):
        x = uniform(-r, 2*r)
        y = uniform(-r, r)
        if (y >= 0 and (x - r)**2 + y**2 <= r**2) or (
                -r <= x <= 0 and -r <= y <= 0 and
                (x + r)**2 + (y + r)**2 >= r**2):
            flag = True
        else:
            flag = False
        print("{0:8.4f} {1:8.4f}".format(x, y), end="   ")
        if flag:
            print("Yes")
        else:
            print("No")
