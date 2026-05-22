# Завдання 1.
# Написати алгоритм (функцію), який знаходить найменше значення у двійковому дереві пошуку
# або в AVL-дереві. Взяти можна будь-яку реалізацію дерева.
 
# Прев'ю/логіка.
# Оскільки у двійковому дереві пошуку (BST) менші значення знаходяться зліва, 
# а більші або рівні — справа. Тоді найменший елемент буде - найлівішим.
# Алгоритм для виконання наступний: рухаємось від кореня по лівих нащадках,
# доки можемо. Коли гілка лівого піддерева закінчується - ми знайшли мінімум.
# Ми не обходимо все дерево, рухаємось оптимально, це дає перевагу по швидкості
# і ефективності.

# Візуалізація обраного дерева:
#         10
#        /  \
#       5    20
#      / \
#     2   7
#
# Кроки до мінімуму:
# 10 → 5 → 2 (мінімум)

class Node:
    #Вузол дерева: значення та посилання на лівого, правого нащадків"""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
class BinarySearchTree:
    #Двійкове дерево пошуку (BST)."""
    def __init__(self):
        self.root = None
    def insert(self, value):
        #Вставка нового значення. < - ліворуч, >= — праворуч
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
    def find_min(self):
        # Повернення найменшого значення. Рухаємось від кореня,
        # поки у поточного вузла є лівий нащадок — рухаємося ліворуч.
        # Коли ліворуч нащадків більше немає — знайдено мінімум.
        if self.root is None:
            return None
        current = self.root
        while current.left:
            current = current.left
        return current.value

# Приклад використання на обраному дереві (тест)
if __name__ == "__main__":
    tree = BinarySearchTree()
    for x in [10, 5, 20, 2, 7]:
        tree.insert(x)
    print("Найменше значення у дереві:", tree.find_min())