import turtle as tr


def plot_axis(x1, y1, x2, y2):
    tr.up()
    tr.goto(x1, y1)
    tr.down()
    tr.goto(x2, y2)
    tr.up()


def plot_mark(x, y, text):
    tr.up()
    tr.goto(x, y)
    tr.write(text, align="center", font=("Arial", 12))


def prepare(title, xmin, xmax, ymin, ymax):
    tr.setup(0.83, 0.8)
    tr.title(title)
    dx = (xmax - xmin) / 8
    dy = (ymax - ymin) / 8
    tr.setworldcoordinates(xmin - dx, ymin - dy, xmax + dx, ymax + dy)
    tr.hideturtle()
    tr.tracer(0, 0)
    tr.color("navy")
    plot_mark((xmin + xmax)/2, ymax + dy/2, title)

    for i in range(9):
        x = xmin + i*dx
        y = ymin + i*dy
        tr.color("lightgrey")
        plot_axis(x, ymin, x, ymax)
        plot_axis(xmin, y, xmax, y)
        tr.color("navy")
        plot_mark(x, ymin - 0.4*dy, "{0:.3g}".format(x))
        plot_mark(xmin - 0.45*dx, y - 0.1*dy, "{0:.3g}".format(y))

    tr.width(2)
    plot_axis(xmin, 0, xmax, 0)
    plot_axis(0, ymin, 0, ymax)
    plot_mark(xmax + 0.2*dx, 0, "X")
    plot_mark(0, ymax + 0.1*dy, "Y")


def plot_function(function, xmin, xmax, n):
    tr.color("green")
    tr.width(3)
    tr.up()
    for i in range(n + 1):
        x = xmin + (xmax - xmin)*i/n
        y = function(x)
        tr.goto(x, y)
        tr.down()
    tr.update()
