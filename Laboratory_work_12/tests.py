from random import Random
from unittest import TestCase, main
from compiler import Compiler, Instruction
from lexer import tokenize
from parser import parse
from interpreter import interpret
from main import build
from vm import run


class Tests(TestCase):
    def compare(self, source, expected=None):
        tree = parse(tokenize(source))
        code = Compiler().compile(tree)
        a, b = [], []
        self.assertEqual(interpret(tree, a.append), run(code, b.append))
        self.assertEqual(a, b)
        if expected is not None:
            self.assertEqual(b, expected)
        for i, instr in enumerate(code.code):
            if instr.op in ("JUMP_FWD", "JUMP_IF_FALSE"):
                self.assertTrue(i < instr.arg < len(code.code))
            if instr.op == "LOOP":
                self.assertTrue(0 <= instr.arg < i)

    def test_reference(self):
        code = build("x=3; print(x*x+1)")
        self.assertEqual(code.consts, [3, 1])
        self.assertEqual(code.names, {"x": 0})
        self.assertEqual(code.code, [
            Instruction("LOAD_CONST", 0), Instruction("STORE_VAR", 0),
            Instruction("LOAD_VAR", 0), Instruction("LOAD_VAR", 0),
            Instruction("MUL"), Instruction("LOAD_CONST", 1),
            Instruction("ADD"), Instruction("PRINT"), Instruction("HALT")])

    def test_math(self):
        self.compare("x=12; y=x-3; z=y/3; print(-z)", [-3])
        self.compare("print(1.0); print(1); print(0*2)", [1.0, 1, 0])
        for op in ("==", "<", ">", "!=", ">=", "<="):
            self.compare(f"print(2{op}3)")

    def test_patches(self):
        self.compare("i=0; while i<2 { j=0; while j<2 {"
                     "if i==j {print(1)} else {print(0)} j=j+1} i=i+1}",
                     [1, 0, 0, 1])
        self.compare("while 0 {print(0)} if 0 {print(1)}", [])

    def test_dictionary(self):
        self.compare('d={"x":0,"x":{1:42}};print(d["x"][1]);print({})',
                     [42, {}])
        self.compare('a=2;print({a+1:a*a}[3])', [4])

    def test_errors(self):
        for source, exc in [("print(1/0)", ZeroDivisionError),
                            ("if 0 {a=2} print(a)", NameError),
                            ("print({}[1])", KeyError),
                            ("print({{}:0})", TypeError),
                            ("x={1:}", SyntaxError)]:
            with self.assertRaises(exc):
                run(build(source))

    def test_stack(self):
        code = build("print(1)")
        del code.code[1]
        with self.assertRaises(RuntimeError):
            run(code)

    def test_dictionary_code(self):
        code = build('d={"ключ":6}; print(d["ключ"])')
        self.assertEqual(code.consts, ["ключ", 6])
        self.assertEqual(code.code, [
            Instruction("LOAD_CONST", 0), Instruction("LOAD_CONST", 1),
            Instruction("BUILD_DICT", 1), Instruction("STORE_VAR", 0),
            Instruction("LOAD_VAR", 0), Instruction("LOAD_CONST", 0),
            Instruction("GET_INDEX"), Instruction("PRINT"), Instruction("HALT")])
        output = []
        run(code, output.append)
        self.assertEqual(output, [6])

    def test_random_50(self):
        rng = Random(6)
        for i in range(50):
            a, b = rng.randint(-20, 20), rng.randint(1, 20)
            op = rng.choice("+-*/")
            source = (f'x={a}; d={{"k":{b}}}; y=x{op}d["k"]; '
                      f'if y<0 {{y=-y}} else {{y=y+1}} '
                      f'i=0; while i<{i%5} {{y=y+i; i=i+1}} print(y)')
            with self.subTest(source=source):
                self.compare(source)


if __name__ == "__main__":
    main(verbosity=2)
