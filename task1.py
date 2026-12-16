"""Задание 1: найти самое часто встречающееся слово в тексте."""

import re
from collections import Counter


def count_words(text: str) -> dict:
    """Возвращает словарь «слово -> количество» для слов текста."""
    words = re.findall(r"[а-яёa-z]+", text.lower())
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


def most_common_word(text: str) -> tuple:
    """Возвращает самое частое слово и количество его вхождений."""
    freq = count_words(text)
    if not freq:
        return None, 0
    word, count = max(freq.items(), key=lambda item: item[1])
    return word, count


def main() -> None:
    """Выводит самое частое слово и топ-5 слов текста."""
    text = (
        "Python — это язык программирования. "
        "Python удобен, а программирование на Python интересно."
    )
    word, count = most_common_word(text)
    print("Текст:", text)
    print(f"Самое частое слово: «{word}» (вхождений: {count})")

    words = re.findall(r"[а-яёa-z]+", text.lower())
    print("Топ-5 слов:", Counter(words).most_common(5))


if __name__ == "__main__":
    main()
