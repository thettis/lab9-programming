# Лабораторная работа № 9. Продвинутые структуры данных

Код к лабораторной работе по основам программирования: словари, множества,
генераторы.

## Задания

| Файл | Задание |
|------|---------|
| `task1.py` | Самое частое слово в тексте |
| `task2.py` | Уникальные IP-адреса и сортировка |
| `task3.py` | Бесконечный генератор Фибоначчи |
| `task4_variant3.py`, `task4_variant3.cpp` | Мини-группы, вариант 3: количество уникальных слов |
| `task4_variant6.py`, `task4_variant6.cpp` | Мини-группы, вариант 6: менеджер задач |

## Самостоятельная работа

| Файл | Задание |
|------|---------|
| `samost/inventory.py` | СР 1: инвентарь на словаре (добавить, удалить, изменить) |
| `samost/texts_intersection.py` | СР 2: общие слова двух текстов (множества) |
| `samost/batch_generator.py`, `samost/batch_split.cpp` | СР 3: генератор batch_generator и разбиение вектора на C++ |
| `samost/invert_dict.py`, `samost/invert_dict.cpp` | СР 4: инверсия словаря (дубликаты в списке) |
| `samost/log_analysis.py`, `samost/logs.txt` | СР 5: уникальные IP и число запросов 200 |
| `samost/primes_generator.py`, `samost/first_primes.cpp` | СР 6: генератор простых чисел и первые 20 на C++ |

## Запуск

```bash
python task1.py
python task2.py
python task3.py
python task4_variant3.py
python task4_variant6.py
python samost/inventory.py
python samost/texts_intersection.py
python samost/batch_generator.py
python samost/invert_dict.py
python samost/log_analysis.py
python samost/primes_generator.py
```

C++:

```bash
g++ -std=c++17 -o batch_split samost/batch_split.cpp
g++ -std=c++17 -o invert_dict samost/invert_dict.cpp
g++ -std=c++17 -o first_primes samost/first_primes.cpp
```
