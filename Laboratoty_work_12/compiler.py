from dataclasses import dataclass
from parser import (Number, String, Variable, BinOp, Minus, Dictionary,
                    Index, Assign, Print, If, While)


@dataclass
class Instruction:
    op: str
    arg: int | None = None


operations = {"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV",
              "==": "EQ", "<": "LT", "!=": "NE", ">": "GT",
              "<=": "LE", ">=": "GE"}


class Compiler:
    def __init__(self):
        self.code = []
        self.consts = []
        self.names = {}

    def emit(self, op, arg=None):
        self.code.append(Instruction(op, arg))
        return len(self.code)-1

    def var_index(self, name):
        if name not in self.names:
            self.names[name] = len(self.names)
        return self.names[name]

    def const_index(self, value):
        for i, old in enumerate(self.consts):
            if type(old) is type(value) and old == value:
                return i
        self.consts.append(value)
        return len(self.consts)-1

    def compile_expr(self, node):
        match node:
            case Number(v) | String(v):
                self.emit("LOAD_CONST", self.const_index(v))
            case Variable(name):
                self.emit("LOAD_VAR", self.var_index(name))
            case Minus(expr):
                self.compile_expr(expr)
                self.emit("UMINUS")
            case BinOp(op, left, right):
                self.compile_expr(left)
                self.compile_expr(right)
                self.emit(operations[op])
            case Dictionary(pairs):
                for key, value in pairs:
                    self.compile_expr(key)
                    self.compile_expr(value)
                self.emit("BUILD_DICT", len(pairs))
            case Index(obj, key):
                self.compile_expr(obj)
                self.compile_expr(key)
                self.emit("GET_INDEX")
            case _:
                raise TypeError(node)

    def compile_stmt(self, node):
        match node:
            case Assign(name, expr):
                self.compile_expr(expr)
                self.emit("STORE_VAR", self.var_index(name))
            case Print(expr):
                self.compile_expr(expr)
                self.emit("PRINT")
            case If(cond, yes, no):
                self.compile_expr(cond)
                branch = self.emit("JUMP_IF_FALSE")
                for stmt in yes:
                    self.compile_stmt(stmt)
                end = self.emit("JUMP_FWD")
                self.code[branch].arg = len(self.code)
                for stmt in no:
                    self.compile_stmt(stmt)
                self.code[end].arg = len(self.code)
            case While(cond, body):
                start = len(self.code)
                self.compile_expr(cond)
                end = self.emit("JUMP_IF_FALSE")
                for stmt in body:
                    self.compile_stmt(stmt)
                self.emit("LOOP", start)
                self.code[end].arg = len(self.code)
            case _:
                raise TypeError(node)

    def compile(self, statements):
        for stmt in statements:
            self.compile_stmt(stmt)
        self.emit("HALT")
        return self
