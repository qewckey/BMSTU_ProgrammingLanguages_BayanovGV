from tokens import Token, KEYWORDS, DOUBLE


class LexError(Exception):
    def __init__(self, msg, line, col):
        self.msg, self.line, self.col = msg, line, col
        super().__init__(f"LexError [{line}:{col}]: {msg}")

    def where(self):
        return f"[{self.line}:{self.col}]"


class Lexer:
    def __init__(self, source):
        self.src = source
        self.pos = 0
        self.line = self.col = 1

    def peek(self, offset=0):
        i = self.pos + offset
        return self.src[i] if i < len(self.src) else ""

    def advance(self):
        ch = self.src[self.pos]
        self.pos += 1
        if ch == "\n":
            self.line += 1
            self.col = 1
        else:
            self.col += 1
        return ch

    def skip_block_comment(self):
        line, col = self.line, self.col
        self.advance()
        self.advance()
        while self.peek():
            if self.peek() + self.peek(1) == "*/":
                self.advance()
                self.advance()
                return
            self.advance()
        raise LexError("незакрытый комментарий", line, col)

    def read_identifier(self):
        start = self.pos
        while self.peek().isalnum() or self.peek() == "_":
            self.advance()
        word = self.src[start:self.pos]
        return ("KW" if word in KEYWORDS else "ID"), word

    def digits(self):
        if not self.peek().isdecimal():
            raise LexError("ожидалась цифра", self.line, self.col)
        while self.peek().isdecimal():
            self.advance()

    def read_number(self):
        start = self.pos
        prefix = (self.peek() + self.peek(1)).lower()
        if prefix in ("0x", "0b"):
            self.advance()
            self.advance()
            digits = "01" if prefix == "0b" else "0123456789abcdef"
            if not self.peek() or self.peek().lower() not in digits:
                raise LexError("нет цифр после " + prefix, self.line, self.col)
            while self.peek() and self.peek().lower() in digits:
                self.advance()
            if self.peek().isalnum() or self.peek() == "_":
                raise LexError("ошибка основания", self.line, self.col)
            kind = "BIN" if prefix == "0b" else "HEX"
        else:
            kind = "INT"
            self.digits()
            if self.peek() == ".":
                kind = "FLOAT"
                self.advance()
                self.digits()
            if self.peek() in ("e", "E"):
                kind = "FLOAT"
                self.advance()
                if self.peek() in ("+", "-"):
                    self.advance()
                self.digits()
        return kind, self.src[start:self.pos]

    def read_triple_string(self):
        line, col = self.line, self.col
        for i in range(3):
            self.advance()
        start = self.pos
        while self.peek():
            if self.src.startswith('"""', self.pos):
                value = self.src[start:self.pos]
                for i in range(3):
                    self.advance()
                return "TRIPLE", value
            self.advance()
        raise LexError("незакрытый тройной литерал", line, col)

    def read_string(self):
        line, col = self.line, self.col
        self.advance()
        escapes = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}
        value = []
        while self.peek() not in ("", "\n"):
            ch = self.advance()
            if ch == '"':
                return "STR", "".join(value)
            if ch == "\\":
                if self.peek() not in escapes:
                    raise LexError("неизвестный escape", self.line, self.col-1)
                ch = escapes[self.advance()]
            value.append(ch)
        raise LexError("незакрытый строковый литерал", line, col)

    def tokenize(self):
        result = []
        while self.peek():
            ch = self.peek()
            pair = ch + self.peek(1)
            line, col = self.line, self.col
            if ch.isspace():
                self.advance()
                continue
            if pair == "//" or ch == "#":
                while self.peek() not in ("", "\n"):
                    self.advance()
                continue
            if pair == "/*":
                self.skip_block_comment()
                continue
            if ch.isalpha() or ch == "_":
                kind, value = self.read_identifier()
            elif ch == "." and self.peek(1).isdecimal():
                raise LexError("нет целой части", line, col)
            elif ch.isdecimal():
                kind, value = self.read_number()
            elif pair == '""' and self.peek(2) == '"':
                kind, value = self.read_triple_string()
            elif ch == '"':
                kind, value = self.read_string()
            elif pair in DOUBLE:
                kind, value = "OP", self.advance() + self.advance()
            elif ch in "+-*/%=<>!":
                kind, value = "OP", self.advance()
            elif ch in "(){}[],;.:":
                kind, value = "SEP", self.advance()
            else:
                raise LexError(f"недопустимый символ {ch}", line, col)
            result.append(Token(kind, value, line, col))
        result.append(Token("EOF", "", self.line, self.col))
        return result


def tokenize(source):
    return Lexer(source).tokenize()
