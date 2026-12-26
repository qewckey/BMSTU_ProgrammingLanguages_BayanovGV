import operator
from parser import (Number, String, Variable, BinOp, Minus, Dictionary,
                    Index, Assign, Print, If, While)


ops = {"+": operator.add, "-": operator.sub, "*": operator.mul,
       "/": operator.truediv, "==": operator.eq, "!=": operator.ne,
       "<": operator.lt, "<=": operator.le, ">": operator.gt, ">=": operator.ge}


def evaluate(node, env):
    match node:
        case Number(v) | String(v):
            return v
        case Variable(name):
            if name not in env:
                raise NameError(name)
            return env[name]
        case Minus(expr):
            return -evaluate(expr, env)
        case BinOp(op, left, right):
            return ops[op](evaluate(left, env), evaluate(right, env))
        case Dictionary(pairs):
            return {evaluate(k, env): evaluate(v, env) for k, v in pairs}
        case Index(obj, key):
            return evaluate(obj, env)[evaluate(key, env)]
        case _:
            raise TypeError(node)


def interpret(body, output=print, env=None):
    if env is None:
        env = {}
    for stmt in body:
        match stmt:
            case Assign(name, expr):
                env[name] = evaluate(expr, env)
            case Print(expr):
                output(evaluate(expr, env))
            case If(cond, yes, no):
                interpret(yes if evaluate(cond, env) else no, output, env)
            case While(cond, block):
                while evaluate(cond, env):
                    interpret(block, output, env)
            case _:
                raise TypeError(stmt)
    return env
