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
            
            result.append({
                'level': level_number,
                'values': level_values
            })
            
            # Проверяем, есть ли хотя бы один не-None узел в следующем уровне
            if all(node is None for node in next_level):
                break
                
            current_level = next_level
            level_number += 1
        
        return result
    
    def is_symmetric(self):
        """
        Проверяет, является ли дерево симметричным (зеркальным)
        Использует обход в ширину и проверяет каждый уровень на палиндромность
        """
        if self.root is None:
            return True
        
        levels = self.breadth_first_traversal_with_levels()
        
        for level_info in levels:
            level_values = level_info['values']
            is_palindrome = self._is_palindrome(level_values)
            
            print(f"Уровень {level_info['level']}: {level_values}  {'Палиндром' if is_palindrome else 'Не палиндром'}")
            
            # Если уровень не является палиндромом, дерево не симметрично
            if not is_palindrome:
                return False
        
        return True
    
    def _is_palindrome(self, arr):
        """
        Проверяет, является ли массив палиндромом
        """
        n = len(arr)
        for i in range(n // 2):
            if arr[i] != arr[n - 1 - i]:
                return False
        return True

# Тестирование
def test_symmetric():
    print("=== ТЕСТ СИММЕТРИЧНОСТИ ===")
    
    # Тест 1: Симметричное дерево
    print("\n1. Симметричное дерево [1,2,2,3,4,4,3]:")
    tree1 = BinaryTree([1,2,2,3,4,4,3])
    print("Результат:", tree1.is_symmetric())
    
    # Тест 2: Несимметричное дерево
    print("\n2. Несимметричное дерево [1,2,2,None,3,None,3]:")
    tree2 = BinaryTree([1,2,2,None,3,None,3])
    print("Результат:", tree2.is_symmetric())
    
    # Тест 3: Только корень
    print("\n3. Только корень [1]:")
    tree3 = BinaryTree([1])
    print("Результат:", tree3.is_symmetric())
    
    # Тест 4: Пустое дерево
    print("\n4. Пустое дерево []:")
    tree4 = BinaryTree([])
    print("Результат:", tree4.is_symmetric())

if __name__ == "__main__":
    test_symmetric()