import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lexer import tokenize, LexError
from parser import Parser, ParseError


def parse(body):
    return Parser(tokenize("программа Т {\n" + body + "\n} конец")).parse_program()


def first(body):
    return parse(body).body[0]


def expr(s):
    return first("s = " + s + ";").expr


def error(body, kind, line, col):
    try:
        parse(body)
    except (LexError, ParseError) as e:
        print(e)
        return isinstance(e, kind) and (e.line, e.col) == (line, col)
    return False


checks = [
    parse("").kind == "Программа",
    first("x: цел;").init is None and first('s: строка="x";').init.value == "x",
    [expr(x).value for x in ("3.14", "0x1F", "0b1010", "1e-5")]
    == [3.14, 31, 10, 1e-5],
    expr("2+x*3").r.op == "*",
    expr("1-2-3").l.op == "-",
    expr("(2+3)*4").l.op == "+",
    expr("-x + !y").r.op == "!" and expr("-x").op == "-",
    expr("x!=3 && y>0 || 1==2").op == "||",
    len(first("если x<10 {} иначе {печать;}").els) == 1,
    first("пока i<5 {i+=1;}").body[0].op == "+=",
    not first("печать;").args and first("печать(x);").args[0].name == "x",
    first("возврат x*2;").expr.op == "*",
    [s.op for s in parse("s+=1; s-=2;").body] == ["+=", "-="],
    first('печать("привет\\n");').args[0].value == "привет\n",
    error(" $", LexError, 2, 2),
    error('s="абв;', LexError, 2, 3),
    error('s="а\\q";', LexError, 2, 5),
    error("x: целое = 2", ParseError, 3, 1),
    first('{печать("""a\nb""",2);}').body[0].args[0].value == "a\nb",
    first("возврат;").expr is None,
    first("# пояснение\ns = 0;").expr.value == 0,
    error("x=;", ParseError, 2, 3),
    error("x: нет;", ParseError, 2, 4)
]
for i, ok in enumerate(checks, 1):
    print(f"[{i:02}] {'PASS' if ok else 'FAIL'}")
print(f"Итог: {sum(checks)}/{len(checks)}")
sys.exit(0 if all(checks) else 1)
