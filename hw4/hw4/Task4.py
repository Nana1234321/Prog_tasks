""" Cимметрично ли дерево?

 - Здесь мы можем обходить дерево в ширину и для каждого уровня выписыватьузлы в структуру какую-то
   и потом эту структуру проверять на палиндромность
"""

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
    
    """ Всё то же самое что и Task 1 - теперь сделаем обход в ширину"""

    def breadth_first_traversal_with_levels(self):
        """Обход в ширину с разделением по уровням (с учетом структуры)"""
        if self.root is None:
            return []
        
        result = []
        current_level = [self.root]
        level_number = 0
        min = self.root.value
        max = self.root.value

        while current_level:
            level_values = []
            next_level = []
            
            for current_node in current_level:
                if current_node is None:
                    level_values.append(None)
                    # Для None узлов добавляем двух "пустых" детей для сохранения структуры
                    next_level.append(None)
                    next_level.append(None)
                else:
                    level_values.append(current_node.value)
                    # Всегда добавляем оба поддерева, даже если они None
                    next_level.append(current_node.left)
                    next_level.append(current_node.right)
                
                if current_node.value < min:
                    min = current_node.value
                
                if current_node.value > max:
                    max = current_node.value
            
            result.append({
                'level': level_number,
                'values': level_values
            })
            
            # Проверяем, есть ли хотя бы один не-None узел в следующем уровне
            if all(node is None for node in next_level):
                break
                
            current_level = next_level
            level_number += 1
        
        return min * max
    
    

# Тестирование
def test_symmetric():
    print("=== ТЕСТ СИММЕТРИЧНОСТИ ===")
    
    # Тест 1: Симметричное дерево
    print("\n1. Симметричное дерево [1,2,2,3,4,4,3]:")
    tree1 = BinaryTree([1,2,2,3,4,4,3])
    print("Результат:", tree1.breadth_first_traversal_with_levels())
    
    

if __name__ == "__main__":
    test_symmetric()