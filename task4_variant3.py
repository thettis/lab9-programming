"""Задание 4 (вариант 3): количество уникальных слов в тексте (множество)."""

import re

WORD_RE = re.compile(r"[а-яёa-z]+", re.IGNORECASE)


def words_list(text: str) -> list:
    """Возвращает список слов текста в нижнем регистре."""
    return [word.lower() for word in WORD_RE.findall(text)]


def unique_words(text: str) -> set:
    """Возвращает множество уникальных слов текста."""
    return set(words_list(text))


def main() -> None:
    """Выводит количество уникальных слов и сами слова."""
    text = "Python - это язык. Python удобен, а язык программирования Python мощен."
    words = words_list(text)
    unique = unique_words(text)

    print("Текст:", text)
    print("Всего слов:", len(words))
    print("Уникальных слов:", len(unique))
    print("Уникальные слова:", sorted(unique))


if __name__ == "__main__":
    main()
