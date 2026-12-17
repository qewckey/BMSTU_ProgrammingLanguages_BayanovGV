import re

text = input("Введите текст: ")

print("Дата:", re.findall(r"\b(?:0[1-9]|[12]\d|3[01])\."
                          r"(?:0[1-9]|1[0-2])\.\d{2}(?:\d{2})?\b", text))
print("Время:", re.findall(r"(?<![\d.])(?:[01]\d|2[0-3])[.:][0-5]\d(?![\d.])",
                          text))
print("Целое:", re.findall(r"(?<![\w.+-])[+-]?\d+(?![\w.])", text))
print("Вещественное:", re.findall(
    r"(?<![\w.+-])[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?![\w.])", text))
print("Натуральные:", re.findall(r"(?<!\d)0*[1-9]\d*", text))
print("Заглавные:", re.findall(r"[А-ЯЁA-Z]+", text))
print("Русская буква перед цифрой:", re.findall(r"\b\w*[а-яёА-ЯЁ]\w*\d\w*\b",
                                               text))
print("С заглавной:", re.findall(r"\b[А-ЯЁA-Z]\w*\b", text))
print("С гласной:", re.findall(r"(?i)\b[аеёиоуыэюяaeiou]\w*\b", text))
