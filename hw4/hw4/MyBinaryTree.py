from typing import Any, Optional, List

class TreeNode:

    def __init__(self, value: Any):
        self.value = value
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None
        self.parent: Optional['TreeNode'] = None
    
    def __str__(self) -> str:
        return str(self.value)
    
    @property
    def is_leaf(self) -> bool:
        """Проверяет, является ли узел листом"""
        return self.left is None and self.right is None
    
    @property
    def has_children(self) -> bool:
        """Проверяет, есть ли у узла потомки"""
        return self.left is not None or self.right is None
    

class MyBinaryTree:
    
    def __init__(self):
        self.root: Optional[TreeNode] = None
        self._size = 0
    
    def __len__(self) -> int:
        """Возвращает количество узлов в дереве"""
        return self._size
    
    def __contains__(self, value: Any) -> bool:
        """Проверяет, содержится ли значение в дереве"""
        return self.search(value) is not None
    
    def is_empty(self) -> bool:
        """Проверяет, пустое ли дерево"""
        return self.root is None
    
    def clear(self) -> None:
        """Очищает дерево"""
        self.root = None

    def insert_BST(self, value: Any) -> None:
        """Вставляет значение в дерево (обычная вставка)"""
        new_node = TreeNode(value)
        
        if self.is_empty():
            self.root = new_node
            self._size = 1
            return
        
        current = self.root
        parent = None

        while current is not None:
            parent = current
            if value < current.value:
                current = current.left
            else:
                current = current.right
        
        new_node.parent = parent
        if value < parent.value:
            parent.left = new_node
        else:
            parent.right = new_node
        
        self._size += 1