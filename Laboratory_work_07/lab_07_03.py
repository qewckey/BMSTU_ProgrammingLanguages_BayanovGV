import turtle as tr
from plot import prepare, plot_function


def function(xt):
    eps = 0.001
    an = -xt
    y = an
    n = 1
    limit = eps
    if xt > 0:
        limit = eps * (1 - xt)

    while True:
        k = xt * n / (n + 1)
        an = an * k
        if abs(an) <= limit:
            break
        y = y + an
        n = n + 1
    return y


if __name__ == "__main__":
    prepare("Ряд для ln(1 − x), точность 0.001", -1, 0.99, -5, 1)
    plot_function(function, -1, 0.99, 1990)
    tr.mainloop()
