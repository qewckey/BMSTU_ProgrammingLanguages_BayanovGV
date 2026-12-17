from typing import NamedTuple


class Number(NamedTuple):
    value: int | float


class String(NamedTuple):
    value: str


class Variable(NamedTuple):
    name: str


class BinOp(NamedTuple):
    op: str
    left: object
    right: object


class Minus(NamedTuple):
    expr: object


class Dictionary(NamedTuple):
    pairs: list


class Index(NamedTuple):
    obj: object
    key: object


class Assign(NamedTuple):
    name: str
    expr: object


class Print(NamedTuple):
    expr: object


class If(NamedTuple):
    condition: object
    then_body: list
    else_body: list


class While(NamedTuple):
    condition: object
    body: list


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos]

    def error(self, msg):
        t = self.peek()
        raise SyntaxError(f"[{t.line}:{t.col}] {msg}")

    def match(self, *values):
        t = self.peek()
        if t.type in ("ID", "OP", "SEP") and t.value in values:
            self.pos += 1
            return t.value

    def expect(self, value):
        if not self.match(value):
            self.error("ожидалось " + value)

    def atom(self):
        t = self.peek()
        if self.match("-"):
            return Minus(self.atom())
        if self.match("("):
            node = self.expression()
            self.expect(")")
        elif self.match("{"):
            pairs = []
            if not self.match("}"):
                while True:
                    key = self.expression()
                    self.expect(":")
                    pairs.append((key, self.expression()))
                    if self.match("}"):
                        break
                    self.expect(",")
            node = Dictionary(pairs)
        else:
            if t.type == "ID":
                node = Variable(t.value)
            elif t.type in ("STR", "TRIPLE"):
                node = String(t.value)
            elif t.type == "FLOAT":
                node = Number(float(t.value))
            elif t.type in ("INT", "HEX", "BIN"):
                node = Number(int(t.value, 10 if t.type == "INT" else 0))
            else:
                self.error("ожидалось выражение")
            self.pos += 1
        while self.match("["):
            node = Index(node, self.expression())
            self.expect("]")
        return node

    def product(self):
        node = self.atom()
        while op := self.match("*", "/"):
            node = BinOp(op, node, self.atom())
        return node

    def addition(self):
        node = self.product()
        while op := self.match("+", "-"):
            node = BinOp(op, node, self.product())
        return node

    def expression(self):
        node = self.addition()
        if op := self.match("==", "!=", "<", ">", "<=", ">="):
            node = BinOp(op, node, self.addition())
        return node

    def block(self):
        self.expect("{")
        body = []
        while not self.match("}"):
            body.append(self.statement())
        return body

    def statement(self):
        if self.match("while"):
            return While(self.expression(), self.block())
        if self.match("if"):
            cond = self.expression()
            yes = self.block()
            return If(cond, yes, self.block() if self.match("else") else [])
        if self.match("print"):
            self.expect("(")
            node = Print(self.expression())
            self.expect(")")
        else:
            name = self.peek()
            if name.type != "ID":
                self.error("ожидалось имя")
            self.pos += 1
            self.expect("=")
            node = Assign(name.value, self.expression())
        if self.peek().type != "EOF" and not (
                self.peek().type == "SEP" and self.peek().value == "}"):
            self.expect(";")
        return node


def parse(tokens):
    parser = Parser(tokens)
    body = []
    while parser.peek().type != "EOF":
        body.append(parser.statement())
    return body
