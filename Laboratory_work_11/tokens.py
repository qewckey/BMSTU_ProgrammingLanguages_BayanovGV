from dataclasses import dataclass


KEYWORDS = {"если", "иначе", "пока", "возврат", "функция",
            "истина", "ложь", "программа"}
DOUBLE = {"==", "!=", "<=", ">=", "+=", "-=", "&&", "||", "++"}


@dataclass
class Token:
    type: str
    value: str
    line: int
    col: int
