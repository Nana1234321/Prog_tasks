from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def kthSmallest_iterative(self, root: Optional[TreeNode], k: int) -> int:
        """
        Итеративный обход в глубину (in-order) для нахождения k-го наименьшего элемента
        
        Args:
            root: корень BST
            k: порядковый номер наименьшего элемента (1-indexed)
            
        Returns:
            k-й наименьший элемент
        """
        stack = []
        counter = 0
        current = root
        
        while stack or current:
            # Спускаемся влево, добавляя узлы в стек
            while current:
                stack.append(current)
                current = current.left
            
            # Поднимаемся и обрабатываем узел
            current = stack.pop()
            counter += 1
            
            if counter == k:
                return current.val
            
            # Переходим к правому поддереву
            current = current.right
        
        return -1  # Если k больше количества узлов

    def kthSmallest_recursive(self, root: Optional[TreeNode], k: int) -> int:
        """
        Рекурсивный обход в глубину (in-order) для нахождения k-го наименьшего элемента
        """
        def inorder(node, k, counter):
            if not node:
                return None, counter
            
            # Обход левого поддерева
            left_result, counter = inorder(node.left, k, counter)
            if left_result is not None:
                return left_result, counter
            
            # Обработка текущего узла
            counter += 1
            if counter == k:
                return node.val, counter
            
            # Обход правого поддерева
            return inorder(node.right, k, counter)
        
        result, _ = inorder(root, k, 0)
        return result if result is not None else -1

    