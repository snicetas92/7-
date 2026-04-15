from collections import deque


# 01. Класс BinaryTree (Бинарное дерево поиска)
class BinaryTree:
    """Класс, реализующий бинарное дерево поиска (Binary Search Tree)."""

    def __init__(self):
        self.root = None

    def insert(self, value):
        """Вставляет значение в дерево."""
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, current_node, value):
        if value < current_node.value:
            if current_node.left is None:
                current_node.left = Node(value)
            else:
                self._insert_recursive(current_node.left, value)
        else:  # Если значение больше или равно, идем вправо
            if current_node.right is None:
                current_node.right = Node(value)
            else:
                self._insert_recursive(current_node.right, value)

    def search(self, value):
        """Ищет значение в дереве. Возвращает True, если найдено, иначе False."""
        return self._search_recursive(self.root, value)

    def _search_recursive(self, current_node, value):
        if current_node is None:
            return False
        if value == current_node.value:
            return True
        elif value < current_node.value:
            return self._search_recursive(current_node.left, value)
        else:
            return self._search_recursive(current_node.right, value)


# Базовый класс узла для обоих деревьев
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Узел для AVL-дерева (наследуется от Node)
class AVLNode(Node):
    def __init__(self, value):
        super().__init__(value)
        self.height = 1  # Высота узла для балансировки


# 02. Функции обхода (BFS и DFS)
def bfs_traversal(tree):
    """Обход в ширину (Breadth-First Search)."""
    result = []
    if tree.root is None:
        return result
    queue = deque([tree.root])
    while queue:
        node = queue.popleft()
        result.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


def dfs_preorder(tree):
    """Прямой обход (Preorder: Корень -> Левое -> Правое)."""
    result = []

    def _traverse(node):
        if node:
            result.append(node.value)
            _traverse(node.left)
            _traverse(node.right)

    _traverse(tree.root)
    return result


def dfs_inorder(tree):
    """Симметричный обход (Inorder: Левое -> Корень -> Правое)."""
    result = []

    def _traverse(node):
        if node:
            _traverse(node.left)
            result.append(node.value)
            _traverse(node.right)

    _traverse(tree.root)
    return result


def dfs_postorder(tree):
    """Обратный обход (Postorder: Левое -> Правое -> Корень)."""
    result = []

    def _traverse(node):
        if node:
            _traverse(node.left)
            _traverse(node.right)
            result.append(node.value)

    _traverse(tree.root)
    return result


# 03. Класс AVLTree (Самобалансирующееся дерево)
class AVLTree(BinaryTree):
    """Класс AVL-дерева, наследующий интерфейс BinaryTree."""

    def insert(self, value):
        """Вставляет значение и автоматически балансирует дерево."""
        self.root = self._insert_avl(self.root, value)

    def _insert_avl(self, node, value):
        # 1. Обычная вставка как в BST
        if not node:
            return AVLNode(value)

        if value < node.value:
            node.left = self._insert_avl(node.left, value)
        else:
            node.right = self._insert_avl(node.right, value)

        # 2. Обновление высоты предка
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))

        # 3. Получение коэффициента баланса
        balance = self._get_balance(node)

        # 4. Балансировка (4 случая)

        # Левый-левый (LL) случай
        if balance > 1 and value < node.left.value:
            return self._right_rotate(node)

        # Правый-правый (RR) случай
        if balance < -1 and value > node.right.value:
            return self._left_rotate(node)

        # Левый-правый (LR) случай
        if balance > 1 and value > node.left.value:
            node.left = self._left_rotate(node.left)
            return self._right_rotate(node)

        # Правый-левый (RL) случай
        if balance < -1 and value < node.right.value:
            node.right = self._right_rotate(node.right)
            return self._left_rotate(node)

        # Вернуть неизмененный указатель узла
        return node

    # Вспомогательные методы для балансировки
    def _get_height(self, node):
        return node.height if node else 0

    def _get_balance(self, node):
        return self._get_height(node.left) - self._get_height(node.right) if node else 0

    def _right_rotate(self, z):
        y = z.left
        T3 = y.right

        # Выполнить поворот
        y.right = z
        z.left = T3

        # Обновить высоты
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))

        # Вернуть новый корень поддерева
        return y

    def _left_rotate(self, z):
        y = z.right
        T2 = y.left

        # Выполнить поворот
        y.left = z
        z.right = T2

        # Обновить высоты
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))

        # Вернуть новый корень поддерева
        return y


# --- Демонстрация работы ---
if __name__ == "__main__":
    print("=== Демонстрация обычного BinaryTree (BST) ===")
    bst = BinaryTree()
    values_bst = [50, 30, 70, 20, 40, 60, 80]
    print(f"Вставка значений: {values_bst}")
    for v in values_bst:
        bst.insert(v)

    print("BFS (в ширину):", bfs_traversal(bst))
    print("DFS Preorder:", dfs_preorder(bst))
    print("DFS Inorder (отсортированный):", dfs_inorder(bst))
    print("DFS Postorder:", dfs_postorder(bst))
    print("Поиск значения 40:", bst.search(40))
    print("Поиск значения 999:", bst.search(999))

    print("\n" + "=" * 60 + "\n")

    print("=== Демонстрация AVLTree (Самобалансировка) ===")
    avl_tree = AVLTree()

    # Тест на "перекос" (вставка отсортированных данных)
    print("--- Тест 1: Вставка отсортированных данных [10, 20, 30, 40, 50] ---")
    for v in [10, 20, 30, 40, 50]:
        avl_tree.insert(v)

    print("BFS после вставки:", bfs_traversal(avl_tree))
    print("Высота корня:", avl_tree.root.height if avl_tree.root else 0)  # Должна быть ~3 (log2(5))

    print("\n--- Тест 2: Вставка несортированных данных [30, 20, 40, 10] ---")
    avl_tree2 = AVLTree()
    for v in [30, 20, 40, 10]:
        avl_tree2.insert(v)

    print("BFS после вставки:", bfs_traversal(avl_tree2))