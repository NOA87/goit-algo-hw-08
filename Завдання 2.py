# Завдання 2.
# Написати алгоритм (функцію), який знаходить суму всіх значень у двійковому дереві пошуку
# або в AVL-дереві. Взяти можна будь-яку реалізацію дерева.

# Прев'ю.
# Для знаходження суми всіх значень у двійковому дереві, треба пройти по кожному вузлу.
# Найкраще це робити рекурсією: сума = значення вузла + сума лівої гілки + сума правої.
# Таким чином дерево обходимо 1 раз, що є ефективним підходом.

# Візуалізація обраного дерева:
#         10
#        /  \
#       5    20
#      / \
#     2   7

# Кроки обходу (DFS): 10 → 5 → 2 → 7 → 20
# Сума: 10 + 5 + 2 + 7 + 20 = 44

class Node:
    # Вузол дерева
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
class BinarySearchTree:
    # BST з методом для обчислення суми
    def __init__(self):
        self.root = None
    def insert(self, value):
        # Вставлення нового значення
        if self.root is None:
            self.root = Node(value)
            return
        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(value)
                    return
                current = current.right
    def sum_values(self):
        # Повернення суми всіх значень у дереві
        def dfs(node):
            if node is None:
                return 0
            return node.value + dfs(node.left) + dfs(node.right)
        return dfs(self.root)

# Приклад використання на обраному дереві (тест)
if __name__ == "__main__":
    tree = BinarySearchTree()
    for x in [10, 5, 20, 2, 7]:
        tree.insert(x)
    print("Сума всіх значень у дереві:", tree.sum_values())