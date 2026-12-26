import ast_nodes as ast


class ParseError(Exception):
    def __init__(self, token, msg):
        self.line, self.col, self.msg = token.line, token.col, msg
        super().__init__(f"ParseError {self.where()}: {msg}")

    def where(self):
        return f"[{self.line}:{self.col}]"


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos]

    def match(self, *values):
        t = self.peek()
        if t.type in ("KW", "ID", "OP", "SEP") and t.value in values:
            self.pos += 1
            return t

    def expect(self, value):
        t = self.match(value)
        if not t:
            raise ParseError(self.peek(), f"ожидалось {value}")
        return t

    def identifier(self):
        t = self.peek()
        if t.type != "ID":
            raise ParseError(t, "ожидалось имя")
        self.pos += 1
        return t.value

    def parse_program(self):
        self.expect("программа")
        name = self.identifier()
        body = self.parse_block()
        self.expect("конец")
        if self.peek().type != "EOF":
            raise ParseError(self.peek(), "лишний текст")
        return ast.Программа(name=name, body=body)

    def parse_block(self):
        self.expect("{")
        body = []
        while not self.match("}"):
            if self.peek().type == "EOF":
                raise ParseError(self.peek(), "ожидалось }")
            body.append(self.statement())
        return body

    def statement(self):
        if self.match("если"):
            cond = self.expression()
            then = self.parse_block()
            els = self.parse_block() if self.match("иначе") else None
            return ast.Если(cond=cond, then=then, els=els)
        if self.match("пока"):
            cond = self.expression()
            return ast.Пока(cond=cond, body=self.parse_block())
        if self.peek().type == "SEP" and self.peek().value == "{":
            return ast.Блок(body=self.parse_block())
        if self.match("печать"):
            args = []
            if self.match("("):
                args.append(self.expression())
                while self.match(","):
                    args.append(self.expression())
                self.expect(")")
            node = ast.Печать(args=args)
        elif self.match("возврат"):
            if self.match(";"):
                return ast.Возврат(expr=None)
            node = ast.Возврат(expr=self.expression())
        else:
            name = self.identifier()
            if self.match(":"):
                t = self.match("целое", "цел", "вещ", "вещественное", "строка")
                if not t:
                    raise ParseError(self.peek(), "ожидался тип")
                init = self.expression() if self.match("=") else None
                node = ast.Объявл(name=name, typ=t.value, init=init)
            else:
                op = self.match("=", "+=", "-=")
                if not op:
                    raise ParseError(self.peek(), "ожидалось присваивание")
                node = ast.Присв(name=name, op=op.value, expr=self.expression())
        self.expect(";")
        return node

    def binary(self, next_level, *ops):
        left = next_level()
        while op := self.match(*ops):
            left = ast.БинОп(op=op.value, l=left, r=next_level())
        return left

    def expression(self):
        return self.binary(self.parse_and, "||")

    def parse_and(self):
        return self.binary(self.comparison, "&&")

    def comparison(self):
        return self.binary(self.add, "==", "!=", "<", ">", "<=", ">=")

    def add(self):
        return self.binary(self.multiply, "+", "-")

    def multiply(self):
        return self.binary(self.unary, "*", "/", "%")

    def unary(self):
        if op := self.match("-", "+", "!"):
            return ast.УнОп(op=op.value, operand=self.unary())
        return self.primary()

    def primary(self):
        if self.match("("):
            node = self.expression()
            self.expect(")")
            return node
        t = self.peek()
        if t.type == "ID":
            return ast.Имя(name=self.identifier())
        if t.type in ("STR", "TRIPLE"):
            node = ast.Строка(value=t.value)
        elif t.type in ("HEX", "BIN", "INT", "FLOAT"):
            if t.type == "FLOAT":
                value = float(t.value)
            else:
                value = int(t.value, 10 if t.type == "INT" else 0)
            node = ast.Число(value=value)
        elif t.type == "KW" and t.value in ("истина", "ложь"):
            node = ast.Число(value=t.value == "истина")
        else:
            raise ParseError(t, "ожидалось выражение")
        self.pos += 1
        return node
