from math import atanh, isfinite
from tkinter import Tk, Canvas, Label, Entry, Button
from tkinter.messagebox import showwarning


def series(x, eps):
    an = 2/x
    y = an
    n = 1
    q = 1/x**2
    while n <= 2000000:
        an = an*q*n/(n + 2)
        if abs(an) <= eps*(1 - q):
            return y
        y = y + an
        n = n + 2


def GetData():
    global Xmin, Xmax, dx, eps, b
    try:
        x1 = float(fields[0].get())
        x2 = float(fields[1].get())
        step = float(fields[2].get())
        accuracy = float(fields[3].get())
        shift = float(fields[4].get())
    except ValueError:
        showwarning("Ошибка", "Введите числа")
        return False

    for value in (x1, x2, step, accuracy, shift):
        if not isfinite(value):
            showwarning("Ошибка", "Введите конечные числа")
            return False
    if x1 >= x2 or step <= 0 or accuracy <= 0 or (x2-x1)/step > 50000:
        showwarning("Ошибка", "Начало < конца, dx и eps > 0, до 50001 узла")
        return False
    Xmin, Xmax = x1, x2
    dx, eps, b = step, accuracy, shift
    return True


def Point(x, y):
    return 70 + (x-Xmin)*Kx, 55 + (Ymax-y)*Ky


def plotXY():
    cv.delete("all")
    cv.create_text(70, 20, anchor="w", text="y(x)  •  степенной ряд",
                   fill=blue, font=("Arial", 13))
    cv.create_text(70+w/2, 20, anchor="w", text="z(x) = Arth(x) + b",
                   fill=red, font=("Arial", 13))
    for i in range(9):
        x = Xmin+(Xmax-Xmin)*i/8
        y = Ymin+(Ymax-Ymin)*i/8
        px, py = Point(x, y)
        cv.create_line(px, 55, px, 55+h, fill="#dae1ee")
        cv.create_line(70, py, w+70, py, fill="#dae1ee")
        cv.create_text(px, h+74, text="{0:.4g}".format(x))
        cv.create_text(62, py, anchor="e", text="{0:.4g}".format(y))
    ox, oy = Point(max(Xmin, min(Xmax, 0)), max(Ymin, min(Ymax, 0)))
    cv.create_line(70, oy, 80+w, oy, arrow="last")
    cv.create_line(ox, 55+h, ox, 45, arrow="last")
    cv.create_text(90+w, oy, text="X")
    cv.create_text(ox+12, 45, text="Y")


def Fdraw(curve, color):
    points = []
    for x, y in curve:
        points.append(Point(x, y))
    if len(points) > 1:
        cv.create_line(points, fill=color, width=3, smooth=True)
    elif len(points) == 1:
        x, y = points[0]
        cv.create_oval(x-2, y-2, x+2, y+2, fill=color)


def Draw():
    global Ymin, Ymax, Kx, Ky
    if not GetData():
        return

    left = []
    middle = []
    right = []
    values = []
    n = int((Xmax-Xmin)/dx + 1e-10)
    for i in range(n + 1):
        x = Xmin + i*dx
        if abs(x) > 1:
            y = series(x, eps)
            if y is None:
                showwarning("Ошибка", "Увеличьте eps или отступите от ±1")
                cv.delete("all")
                return
            if x < -1:
                left.append((x, y))
            else:
                right.append((x, y))
        elif abs(x) < 1:
            y = atanh(x) + b
            middle.append((x, y))
        else:
            continue
        values.append(y)

    if len(values) == 0:
        showwarning("Ошибка", "Нет допустимых точек. Уменьшите шаг")
        cv.delete("all")
        return
    Ymin = min(values)
    Ymax = max(values)
    pad = (Ymax-Ymin)*0.07
    if pad == 0:
        pad = 1
    Ymin = Ymin - pad
    Ymax = Ymax + pad
    Kx = w/(Xmax-Xmin)
    Ky = h/(Ymax-Ymin)

    plotXY()
    Fdraw(left, blue)
    Fdraw(middle, red)
    Fdraw(right, blue)


def showXY(event):
    if cv.find_all():
        x = Xmin + (event.x-70)/Kx
        y = Ymax - (event.y-55)/Ky
        status.config(text="X = {0:.4f}    Y = {1:.4f}".format(x, y))


if __name__ == "__main__":
    root = Tk()
    root.title("Вариант 6. Графики функций")
    root.resizable(False, False)
    cv = Canvas(root, bg="white", width=root.winfo_screenwidth()*0.8,
                height=root.winfo_screenheight()*0.7)
    cv.grid(row=0, columnspan=7)
    fields = []
    names = ["Xнач", "Xкон", "dx", "eps", "b"]
    values = [-4, 4, 0.02, 0.0001, 1]
    for i in range(5):
        Label(root, text=names[i]).grid(row=1, column=i)
        entry = Entry(root, width=10)
        entry.grid(row=2, column=i, pady=8)
        entry.insert(0, str(values[i]))
        fields.append(entry)
    Button(root, text="Рисовать", command=Draw).grid(row=2, column=5)
    Button(root, text="Выход", command=root.destroy).grid(row=2, column=6)
    status = Label(root, text="Щёлкните на графике для вывода координат")
    status.grid(row=3, columnspan=7)
    root.update_idletasks()
    blue = "#075aab"
    red = "#be452b"
    w = cv.winfo_width() - 110
    h = cv.winfo_height() - 100
    cv.bind("<Button-1>", showXY)
    Draw()
    root.mainloop()
