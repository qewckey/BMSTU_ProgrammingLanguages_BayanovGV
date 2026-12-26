import sys
from pathlib import Path
from lexer import Lexer, LexError


def print_token_table(tokens):
    print("   №  Тип      Строка Столбец Значение")
    print("-" * 50)
    for number, token in enumerate(tokens, 1):
        print(f"{number:4}  {token.type:8} {token.line:5} "
              f"{token.col:7} {token.value!r}")


if __name__ == "__main__":
    source_path = Path("programm.bmstu")
    if len(sys.argv) > 1:
        source_path = Path(sys.argv[1])
    try:
        source = source_path.read_text(encoding="utf-8-sig")
        tokens = Lexer(source).tokenize()
        print_token_table(tokens)
    except (OSError, UnicodeError, LexError) as error:
        print(error)
        sys.exit(1)
