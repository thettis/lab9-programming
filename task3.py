"""Задание 3: бесконечный генератор чисел Фибоначчи."""

from collections.abc import Iterator
from itertools import islice


def fibonacci() -> Iterator[int]:
    """Бесконечно генерирует числа Фибоначчи: 0, 1, 1, 2, 3, 5, ..."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def main() -> None:
    """Выводит первые 10 чисел Фибоначчи."""
    print("Первые 10 чисел Фибоначчи:")
    for number in islice(fibonacci(), 10):
        print(number)


if __name__ == "__main__":
    main()
