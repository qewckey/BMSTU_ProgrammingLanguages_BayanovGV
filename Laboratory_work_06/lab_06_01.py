from math import cos


def function_1(a):
    return cos(a) + cos(2*a) + cos(6*a) + cos(7*a)


def function_2(a):
    return 4*cos(a/2)*cos(5*a/2)*cos(4*a)


file = open("input1.txt", "r", encoding="utf-8-sig")
file_output = open("output1.txt", "w", encoding="utf-8")
for line in file:
    if line.strip() != "":
        a = float(line)
        z1 = function_1(a)
        z2 = function_2(a)
        file_output.write("{0:g} {1:.12f} {2:.12f}\n".format(a, z1, z2))


file.close()
file_output.close()
