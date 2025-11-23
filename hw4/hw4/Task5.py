class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self, array):
        self.root = None
        self.array = array
        self.build_tree_from_array()
    
    def build_tree_from_array(self):
        """Строим бинарное дерево из массива"""
        if not self.array:
            return None
        self.root = self._build_tree(0)
    
    def _build_tree(self, i):
        """Рекурсивная функция построения дерева по формуле"""
        if i >= len(self.array) or self.array[i] is None:
            return None
        root = Node(self.array[i])
        root.left = self._build_tree(2 * i + 1)
        root.right = self._build_tree(2 * i + 2)
        return root

def is_same_tree(p, q):
    """
    Проверяет, являются ли два дерева одинаковыми
    """
    # Оба узла None - одинаковы
    if p is None and q is None:
        return True
    
    # Один из узлов None - не одинаковы
    if p is None or q is None:
        return False
    
    # Значения не совпадают - не одинаковы
    if p.value != q.value:
        return False
    
    # Рекурсивно проверяем левые и правые поддеревья
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)

# Тестирование
def test_same_tree():
    
    # Тест 1: Одинаковые деревья
    print("\n1. Одинаковые деревья [1,2,3]:")
    tree1 = BinaryTree([1,2,3])
    tree2 = BinaryTree([1,2,3])
    result1 = is_same_tree(tree1.root, tree2.root)
    print(f"Результат: {result1} (ожидается: True)")
    
    # Тест 2: Разные структуры [1,2] vs [1,null,2]
    print("\n2. Разные структуры [1,2] vs [1,null,2]:")
    tree3 = BinaryTree([1,2])
    tree4 = BinaryTree([1,None,2])
    result2 = is_same_tree(tree3.root, tree4.root)
    print(f"Результат: {result2} (ожидается: False)")
    
    # Тест 3: Разные значения
    print("\n3. Разные значения [1,2,3] vs [1,2,4]:")
    tree5 = BinaryTree([1,2,3])
    tree6 = BinaryTree([1,2,4])
    result3 = is_same_tree(tree5.root, tree6.root)
    print(f"Результат: {result3} (ожидается: False)")
    
    # Тест 4: Оба пустые
    print("\n4. Оба пустые [] vs []:")
    tree7 = BinaryTree([])
    tree8 = BinaryTree([])
    result4 = is_same_tree(tree7.root, tree8.root)
    print(f"Результат: {result4} (ожидается: True)")
    
    # Тест 5: Один пустой
    print("\n5. Один пустой [] vs [1]:")
    tree9 = BinaryTree([])
    tree10 = BinaryTree([1])
    result5 = is_same_tree(tree9.root, tree10.root)
    print(f"Результат: {result5} (ожидается: False)")

if __name__ == "__main__":
    test_same_tree()