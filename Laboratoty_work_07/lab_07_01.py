import turtle as tr
from math import sqrt
from plot import prepare, plot_function


def function(x):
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
    return y


if __name__ == "__main__":
    prepare("Кусочная функция на отрезке [−8, 10]", -8, 10, -4, 4)
    plot_function(function, -8, 10, 1800)
    tr.mainloop()
