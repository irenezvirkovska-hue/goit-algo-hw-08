# Завдання 2
# Знайти суму всіх значень у двійковому дереві пошуку


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def sum_tree_values(root):
    if root is None:
        return 0

    return root.value + sum_tree_values(root.left) + sum_tree_values(root.right)


# Створення дерева
root = Node(20)

root.left = Node(10)
root.right = Node(30)

root.left.left = Node(5)
root.left.right = Node(15)

root.right.left = Node(25)
root.right.right = Node(40)

root.left.left.left = Node(2)
root.left.left.right = Node(7)

root.right.right.left = Node(35)
root.right.right.right = Node(50)


# Перевірка завдання 2
print("Сума всіх значень у дереві:", sum_tree_values(root))