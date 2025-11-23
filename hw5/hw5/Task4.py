class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        self.balance_factor = 0

def calculate_heights_and_balance(node):
    if not node:
        return 0
    left_height = calculate_heights_and_balance(node.left)
    right_height = calculate_heights_and_balance(node.right)
    node.balance_factor = left_height - right_height
    return 1 + max(left_height, right_height)

# Тесты
if __name__ == "__main__":
    # Тест 1: сбалансированное дерево
    root1 = TreeNode(1)
    root1.left = TreeNode(2)
    root1.right = TreeNode(3)
    calculate_heights_and_balance(root1)
    print(f"Тест 1 - баланс корня: {root1.balance_factor}")  # 0

    # Тест 2: левый тяжелый
    root2 = TreeNode(1)
    root2.left = TreeNode(2)
    root2.left.left = TreeNode(3)
    calculate_heights_and_balance(root2)
    print(f"Тест 2 - баланс корня: {root2.balance_factor}")  # 2

    # Тест 3: правый тяжелый
    root3 = TreeNode(1)
    root3.right = TreeNode(2)
    root3.right.right = TreeNode(3)
    calculate_heights_and_balance(root3)
    print(f"Тест 3 - баланс корня: {root3.balance_factor}")  # -2