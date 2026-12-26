from lexer import tokenize, LexError
from parser import parse
from compiler import Compiler
from vm import run
from disasm import disasm


def build(source):
    return Compiler().compile(parse(tokenize(source)))


if __name__ == "__main__":
    env = {}
    while True:
        try:
            source = input(">>> ")
            if not source.strip():
                break
            compiler = build(source)
            print(disasm(compiler))
            run(compiler, env=env)
        except EOFError:
            break
        except (LexError, SyntaxError, ArithmeticError, NameError,
                TypeError, KeyError, RuntimeError, ValueError) as error:
            print(type(error).__name__, error)
