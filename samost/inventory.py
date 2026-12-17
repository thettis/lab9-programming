inventory = {"яблоки": 10, "хлеб": 2}


def add_item(name, count):
    inventory[name] = inventory.get(name, 0) + count


def remove_item(name):
    if name in inventory:
        del inventory[name]
    else:
        print("Товара нет:", name)


def update_item(name, count):
    if name in inventory:
        inventory[name] = count
    else:
        print("Товара нет:", name)


add_item("молоко", 3)
add_item("яблоки", 5)
update_item("хлеб", 4)
remove_item("молоко")
print(inventory)
