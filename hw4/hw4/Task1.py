""" Из массива выстроить бинарное дерево (рекурсивная версия) """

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
    
    def display_tree_compact(self, node=None, level=0, prefix="Root: "):
        """Компактное текстовое представление"""
        if node is None:
            node = self.root
        if node is not None:
            print(" " * (level * 4) + prefix + str(node.value))
            if node.left is not None or node.right is not None:
                if node.left:
                    self.display_tree_compact(node.left, level + 1, "L--- ")
                else:
                    print(" " * ((level + 1) * 4) + "L--- X")  # Нету узла
                if node.right:
                    self.display_tree_compact(node.right, level + 1, "R--- ")
                else:
                    print(" " * ((level + 1) * 4) + "R--- X")  # Нету узла
    

def main():
    # Пример дерева
    array1 = [10, 5, 15, 3, 7, 12, 18, 1, 4, 6, 8, 11, 13, 16, 20]
    tree1 = BinaryTree(array1)
    print('=' * 5, 'ПРИМЕР ДЕРЕВА', '=' * 5)
    tree1.display_tree_compact()

    # Ваше дерево
    print('\n' + '=' * 5, 'ВАШЕ ДЕРЕВО', '=' * 5)
    user_input = input("Введите массив (числа через пробел, для пустых узлов используйте 'none'): ").split()
    
    if user_input:
        tree2 = BinaryTree(user_input)
        tree2.display_tree_compact()
    else:
        print("Массив пустой!")

if __name__ == "__main__":
    main()