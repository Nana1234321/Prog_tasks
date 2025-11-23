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
        # Базовый случай: вышли за границы массива или узел пустой
        if i >= len(self.array) or self.array[i] is None:
            return None
        
        root = Node(self.array[i])
        root.left = self._build_tree(2 * i + 1)
        root.right = self._build_tree(2 * i + 2)
        
        return root
    
    def min_depth_dfs(self):
        """
        Поиск минимальной глубины с помощью DFS (обход в глубину)
        """
        if self.root is None:
            return 0
        
        def _dfs(node):
            if node is None:
                return float('inf')
            
            # Если это лист
            if node.left is None and node.right is None:
                return 1
            
            # Рекурсивно ищем минимальную глубину в поддеревьях
            left_depth = _dfs(node.left)
            right_depth = _dfs(node.right)
            
            return min(left_depth, right_depth) + 1
        
        return _dfs(self.root)
    
    def min_depth_recursive(self):
        """
        Альтернативная рекурсивная версия
        """
        if self.root is None:
            return 0
        
        def _min_depth(node):
            if node is None:
                return 0
            
            # Если нет левого поддерева, идем в правое
            if node.left is None:
                return _min_depth(node.right) + 1
            
            # Если нет правого поддерева, идем в левое
            if node.right is None:
                return _min_depth(node.left) + 1
            
            # Если есть оба поддерева, берем минимальное
            return min(_min_depth(node.left), _min_depth(node.right)) + 1
        
        return _min_depth(self.root)
    

def test_min_depth():
    
    # Тест 1: Сбалансированное дерево
    print("\n1. Сбалансированное дерево [1,2,3,4,5,6,7]:")
    tree1 = BinaryTree([1,2,3,4,5,6,7])
    print(f"DFS: {tree1.min_depth_dfs()}")
    print(f"Recursive: {tree1.min_depth_recursive()}")
    
    # Тест 2: Минимальная глубина = 1 (корень - лист)
    print("\n2. Только корень [1]:")
    tree2 = BinaryTree([1])
    print(f"DFS: {tree2.min_depth_dfs()}")
    print(f"Recursive: {tree2.min_depth_recursive()}")
    
    # Тест 3: Вытянутое влево дерево
    print("\n3. Вытянутое влево [1,2,None,3,None,None,None,4]:")
    tree3 = BinaryTree([1,2,None,3,None,None,None,4])
    print(f"DFS: {tree3.min_depth_dfs()}")
    print(f"Recursive: {tree3.min_depth_recursive()}")

if __name__ == "__main__":
    test_min_depth()