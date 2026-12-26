def run(compiler, output=print, env=None):
    if env is None:
        env = {}
    variables = [None] * len(compiler.names)
    for name, pos in compiler.names.items():
        variables[pos] = env.get(name)
    stack = []
    ip = 0
    while 0 <= ip < len(compiler.code):
        instr = compiler.code[ip]
        ip += 1
        op, arg = instr.op, instr.arg
        match op:
            case "LOAD_CONST":
                stack.append(compiler.consts[arg])
            case "STORE_VAR":
                variables[arg] = stack.pop()
            case "LOAD_VAR":
                if variables[arg] is None:
                    raise NameError("Нет значения у " + list(compiler.names)[arg])
                stack.append(variables[arg])
            case "ADD" | "SUB" | "MUL" | "DIV":
                right = stack.pop()
                left = stack.pop()
                if op == "ADD":
                    stack.append(left + right)
                elif op == "SUB":
                    stack.append(left - right)
                elif op == "MUL":
                    stack.append(left * right)
                else:
                    stack.append(left / right)
            case "EQ" | "NE" | "LT" | "LE" | "GT" | "GE":
                right = stack.pop()
                left = stack.pop()
                if op == "EQ":
                    stack.append(left == right)
                elif op == "NE":
                    stack.append(left != right)
                elif op == "LT":
                    stack.append(left < right)
                elif op == "LE":
                    stack.append(left <= right)
                elif op == "GT":
                    stack.append(left > right)
                else:
                    stack.append(left >= right)
            case "GET_INDEX":
                key = stack.pop()
                obj = stack.pop()
                stack.append(obj[key])
            case "UMINUS":
                stack.append(-stack.pop())
            case "BUILD_DICT":
                start = len(stack) - 2*arg
                obj = {}
                for i in range(start, len(stack), 2):
                    obj[stack[i]] = stack[i+1]
                del stack[start:]
                stack.append(obj)
            case "JUMP_IF_FALSE":
                if not stack.pop():
                    ip = arg
            case "LOOP" | "JUMP_FWD":
                ip = arg
            case "PRINT":
                output(stack.pop())
            case "HALT":
                if stack:
                    raise RuntimeError("Непустой стек после HALT")
                for name, pos in compiler.names.items():
                    if variables[pos] is not None:
                        env[name] = variables[pos]
                return env
            case _:
                raise RuntimeError("Неизвестная инструкция " + op)
    raise RuntimeError("Нет HALT")
