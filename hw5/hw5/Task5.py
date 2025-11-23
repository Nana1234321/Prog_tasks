from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def mirror_tree_iterative(root):
    if not root:
        return None
    
    queue = deque([root])
    while queue:
        current = queue.popleft()
        
        # Меняем местами левый и правый потомки
        current.left, current.right = current.right, current.left
        
        # Добавляем дочерние узлы в очередь
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    
    return root

if __name__ == "__main__":
    root1 = TreeNode(1)
    root1.left = TreeNode(2)
    root1.right = TreeNode(3)
    
    mirror_tree_iterative(root1)
    print(f"Тест 1 - корень: {root1.val}, левый: {root1.left.val}, правый: {root1.right.val}")  # 1, 3, 2

    # дерево с большей глубиной
    root2 = TreeNode(1)
    root2.left = TreeNode(2, TreeNode(4), TreeNode(5))
    root2.right = TreeNode(3, TreeNode(6))
    
    mirror_tree_iterative(root2)
   # print(f"Тест 2 - корень: {root2.val}")  # 1
    #print(f"Левый: {root2.left.val}, его дети: {root2.left.left.val}")  # 3, 6
   # print(f"Правый: {root2.right.val}, его дети: {root2.right.left.val}, {root2.right.right.val}")  # 2, 5, 4

    # пустое дерево
    root3 = None
    result = mirror_tree_iterative(root3)
    print(f"Тест 3 - пустое дерево: {result}")  # None