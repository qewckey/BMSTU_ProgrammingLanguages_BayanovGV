import turtle as tr
from random import uniform
from math import pi
from plot import prepare


def function(x, y, r):
    if (y >= 0 and (x - r)**2 + y**2 <= r**2) or (
            -r <= x <= 0 and -r <= y <= 0 and
            (x + r)**2 + (y + r)**2 >= r**2):
        flag = True
    else:
        flag = False
    return flag


if __name__ == "__main__":
    r = float(input("Радиус R = "))
    n = int(input("Число испытаний (1..10000) N = "))
    if r <= 0 or n < 1 or n > 10000:
        print("Проверьте радиус и число испытаний")
    else:
        prepare("Метод Монте-Карло. Попадания отмечены зелёным",
                -r, 2*r, -r, r)
        m = 0
        tr.up()
        for i in range(n):
            x = uniform(-r, 2*r)
            y = uniform(-r, r)
            tr.goto(x, y)
            if function(x, y, r):
                tr.dot(4, "green")
                m = m + 1
            else:
                tr.dot(4, "lightblue")

        s = 6*r**2*m/n
        s0 = (1 + pi/4)*r**2
        error = 100*abs(s - s0)/s0
        print("Попаданий: {0} из {1}".format(m, n))
        print("S = {0:.6f}, точная площадь = {1:.8f}".format(s, s0))
        print("Относительная ошибка = {0:.4f}%".format(error))
        tr.update()
        tr.mainloop()
