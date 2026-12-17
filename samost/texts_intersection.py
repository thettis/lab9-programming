import re

text1 = "Python это язык программирования. Python поддерживает множества и словари."
text2 = "Словари и множества важные структуры данных в Python."

words1 = set(re.findall(r"[а-яёa-z]+", text1.lower()))
words2 = set(re.findall(r"[а-яёa-z]+", text2.lower()))

common = words1 & words2
print("Общие слова:", common)
print("Количество:", len(common))
