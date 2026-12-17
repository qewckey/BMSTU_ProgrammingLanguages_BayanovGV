from timeit import repeat
from statistics import mean
from lexer import tokenize
from parser import parse
from compiler import Compiler
from vm import run
from interpreter import interpret


def direct():
    i = 0
    s = 0
    while i < 1000:
        s = s + i
        i = i + 1
    return s


source = "i=0; s=0; while i<1000 {s=s+i; i=i+1}"
tree = parse(tokenize(source))
code = Compiler().compile(tree)
assert direct() == interpret(tree)["s"] == run(code)["s"] == 499500
print(source)
print(f"Инструкций: {len(code.code)}. Время одного запуска, мс")
for name, fn in [("CPython", direct), ("AST", lambda: interpret(tree)),
                 ("VM", lambda: run(code))]:
    times = [t * 1000/10 for t in repeat(fn, number=10, repeat=5)]
    print(name, *(f"{t:.4f}" for t in times), "среднее", f"{mean(times):.4f}")
