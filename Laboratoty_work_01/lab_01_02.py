from math import cos


def function_1(a):
    return cos(a) + cos(2*a) + cos(6*a) + cos(7*a)


def function_2(a):
    return 4*cos(a/2)*cos(5*a/2)*cos(4*a)


if __name__ == "__main__":
    a = float(input("Введите угол в радианах: "))
    z1 = function_1(a)
    z2 = function_2(a)
    print("z1 = {0:.12f}".format(z1))
    print("z2 = {0:.12f}".format(z2))
