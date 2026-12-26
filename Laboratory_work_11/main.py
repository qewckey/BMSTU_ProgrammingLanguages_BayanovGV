import sys
from lexer import tokenize, LexError
from parser import Parser, ParseError


def dump(node, indent=0):
    pad = "  " * indent
    k = node.kind

    if k == "Программа":
        print(f"{pad}Программа[{node.name}]")
        for stmt in node.body:
            dump(stmt, indent + 1)
    elif k == "Объявл":
        print(f"{pad}Объявл[{node.name} : {node.typ}]")
        if node.init is not None:
            dump(node.init, indent + 1)
    elif k == "Присв":
        print(f"{pad}Присв[{node.name} {node.op}]")
        dump(node.expr, indent + 1)
    elif k == "Если":
        print(pad + "Если")
        dump(node.cond, indent + 1)
        for stmt in node.then:
            dump(stmt, indent + 1)
        if node.els is not None:
            print(pad + "иначе")
            for stmt in node.els:
                dump(stmt, indent + 1)
    elif k == "Пока" or k == "Блок":
        print(pad + k)
        if k == "Пока":
            dump(node.cond, indent + 1)
        for stmt in node.body:
            dump(stmt, indent + 1)
    elif k == "Печать":
        print(pad + k)
        for arg in node.args:
            dump(arg, indent + 1)
    elif k == "Возврат":
        print(pad + k)
        if node.expr is not None:
            dump(node.expr, indent + 1)
    elif k == "БинОп":
        print(f"{pad}БинОп[{node.op}]")
        dump(node.l, indent + 1)
        dump(node.r, indent + 1)
    elif k == "УнОп":
        print(f"{pad}УнОп[{node.op}]")
        dump(node.operand, indent + 1)
    elif k == "Имя":
        print(f"{pad}Имя[{node.name}]")
    elif k == "Строка":
        text = node.value.replace("\n", "\\n")
        print(f"{pad}Строка[{text}]")
    elif k == "Число":
        print(f"{pad}Число[{node.value}]")


def main():
    path = "tests/example.src"
    if len(sys.argv) > 1:
        path = sys.argv[1]
    try:
        with open(path, encoding="utf-8-sig") as file:
            source = file.read()
    except (OSError, UnicodeError) as error:
        print(error)
        return 2

    try:
        tokens = tokenize(source)
        tree = Parser(tokens).parse_program()
    except (LexError, ParseError) as error:
        print(error)
        return 1
    print("разбор завершён без ошибок")
    dump(tree)
    return 0


if __name__ == "__main__":
    sys.exit(main())
