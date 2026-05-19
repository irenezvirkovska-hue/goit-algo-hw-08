import matplotlib.pyplot as plt
import networkx as nx


# Завдання 1
# Знайти найменше значення у двійковому дереві пошуку


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def find_min_value(root):
    current = root

    while current.left is not None:
        current = current.left

    return current.value


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.value)
        pos[node.value] = (x, y)

        if node.left is not None:
            graph.add_edge(node.value, node.left.value)
            add_edges(graph, node.left, pos, x - 1 / layer, y - 1, layer + 1)

        if node.right is not None:
            graph.add_edge(node.value, node.right.value)
            add_edges(graph, node.right, pos, x + 1 / layer, y - 1, layer + 1)


def draw_tree(root):
    graph = nx.DiGraph()
    pos = {}

    add_edges(graph, root, pos)

    plt.figure(figsize=(10, 6))
    nx.draw(
        graph,
        pos,
        with_labels=True,
        node_size=1500,
        font_size=12,
        arrows=False
    )

    plt.title("Двійкове дерево пошуку")
    plt.show()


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


# Перевірка завдання 1
print("Найменше значення:", find_min_value(root))


# Візуалізація дерева
draw_tree(root)