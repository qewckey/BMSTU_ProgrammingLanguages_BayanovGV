print("Введите координаты точки и радиус")
x = float(input("X = "))
y = float(input("Y = "))
r = float(input("R = "))

if r <= 0:
    print("Радиус должен быть положительным")
else:
    if (y >= 0 and (x - r)**2 + y**2 <= r**2) or (
            -r <= x <= 0 and -r <= y <= 0 and
            (x + r)**2 + (y + r)**2 >= r**2):
        flag = True
    else:
        flag = False

    print("Точка X={0:6.2f} Y={1:6.2f}".format(x, y), end=" ")
    if flag:
        print("попадает в область.")
    else:
        print("не попадает в область.")
