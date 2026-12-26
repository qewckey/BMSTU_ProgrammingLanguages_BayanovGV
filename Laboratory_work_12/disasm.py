def disasm(compiler):
    lines = []
    for i, instruction in enumerate(compiler.code):
        arg = "" if instruction.arg is None else str(instruction.arg)
        lines.append(f"{i:3}  {instruction.op:15}{arg}".rstrip())
    return "\n".join(lines)
