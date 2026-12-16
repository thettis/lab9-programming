"""Задание 4 (вариант 6): менеджер задач и вывод невыполненных задач."""


def add_task(tasks: dict, name: str, done: bool = False) -> None:
    """Добавляет задачу со статусом done."""
    tasks[name] = done


def complete_task(tasks: dict, name: str) -> None:
    """Отмечает задачу выполненной."""
    if name not in tasks:
        raise KeyError(f"Задача «{name}» не найдена")
    tasks[name] = True


def pending_tasks(tasks: dict) -> list:
    """Возвращает список невыполненных задач (list comprehension)."""
    return [name for name, done in tasks.items() if not done]


def main() -> None:
    """Демонстрирует менеджер задач."""
    tasks = {
        "Сделать лабораторную №9": True,
        "Написать отчёт": False,
        "Выучить словари": False,
        "Сделать зарядку": True,
        "Проверить почту": False,
    }
    add_task(tasks, "Купить тетрадь")
    complete_task(tasks, "Написать отчёт")

    print("Все задачи:")
    for name, done in tasks.items():
        mark = "выполнено" if done else "не выполнено"
        print(f"  [{mark}] {name}")

    print("\nНевыполненные задачи:")
    for name in pending_tasks(tasks):
        print(" -", name)


if __name__ == "__main__":
    main()
