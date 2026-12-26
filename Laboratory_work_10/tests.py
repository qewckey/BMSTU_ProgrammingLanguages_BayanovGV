from lexer import tokenize, LexError
from main import print_token_table


good = [
    ("если если1", "KW ID"),
    ("_x = 0", "ID OP INT"),
    ("0xFE 0b10", "HEX BIN"),
    ("3.14 1e-5", "FLOAT FLOAT"),
    ("a<=b && b!=c", "ID OP ID OP ID OP ID"),
    ("/* x */ 2 // y", "INT"),
    ('"a\\nb"', "STR"),
    ('""""""', "TRIPLE"),
    ('"""a\n"b""c""" x', "TRIPLE ID"),
    ("(++x);", "SEP OP ID SEP SEP"),
    ("123abc", "INT ID"),
    ('"""x""" ""', "TRIPLE STR")
]
bad = [
    ('"""abc', 1, 1), ('"""abc"" текст', 1, 1),
    ('another""""', 1, 8), ('"""abc""""', 1, 10),
    ('"a\\q"', 1, 3), ("0x", 1, 3), ("1e+", 1, 4),
    ("/* текст", 1, 1), ("x\n $", 2, 2), ("0b102", 1, 5),
    ("1.", 1, 3), (".5", 1, 1), ("1e", 1, 3)
]
for source, expected in good:
    print("Вход:", repr(source))
    tokens = tokenize(source)
    print_token_table(tokens)
    assert [t.type for t in tokens] == expected.split() + ["EOF"]
    if "\n" in source:
        assert (tokens[1].line, tokens[1].col) == (2, 10)
for source, line, col in bad:
    print("Вход:", repr(source))
    try:
        tokenize(source)
    except LexError as e:
        print(e)
        assert (e.line, e.col) == (line, col)
    else:
        raise AssertionError(source)
print(f"Пройдено: {len(good)} положительных, {len(bad)} отрицательных")
