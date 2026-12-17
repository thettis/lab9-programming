def batch_generator(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]


data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for batch in batch_generator(data, 3):
    print(batch)
