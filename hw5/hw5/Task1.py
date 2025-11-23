"""
    Task1:
    Проверяет, является ли массив корректной max-кучей
"""
def is_max_heap(arr):

    n = len(arr)
    
    for i in range((n - 2) // 2 + 1):  # Проходим только по родительским узлам
        left = 2 * i + 1
        right = 2 * i + 2
        
        # Проверяем левого потомка
        if left < n and arr[i] < arr[left]:
            return False
        
        # Проверяем правого потомка
        if right < n and arr[i] < arr[right]:
            return False
    
    return True

from collections import deque


################################# Vers 2 #######################################

def is_max_heap_tree(root):
    """
    Проверяет max-кучу для бинарного дерева (BFS подход)
    Аналог предоставленного JavaScript кода
    """
    if not root:
        return True
    
    queue = deque([root])
    should_be_leaf = False
    
    while queue:
        current = queue.popleft()
        
        # Проверяем левого потомка
        if current.left:
            if should_be_leaf or current.left.val > current.val:
                return False
            queue.append(current.left)
        else:
            should_be_leaf = True  # Все следующие узлы должны быть листьями
        
        # Проверяем правого потомка
        if current.right:
            if should_be_leaf or current.right.val > current.val:
                return False
            queue.append(current.right)
        else:
            should_be_leaf = True  # Все следующие узлы должны быть листьями
    
    return True


def is_complete_tree(root):
    """
    Проверяет является ли дерево полным (complete)
    (все уровни полностью заполнены, кроме последнего, который заполнен слева направо)
    """
    if not root:
        return True
    
    queue = deque([root])
    found_null = False
    
    while queue:
        current = queue.popleft()
        
        if current is None:
            found_null = True
        else:
            if found_null:
                return False  # узел после null - дерево не полное
            queue.append(current.left)
            queue.append(current.right)
    
    return True

# Тесты
if __name__ == "__main__":
    # Пример корректной max-кучи
    heap1 = [90, 70, 80, 20, 60, 30, 50, 10]
    print(f"heap1: {heap1} -> {is_max_heap(heap1)}")  # True
    
    # Пример некорректной кучи
    heap2 = [70, 90, 80, 20, 60, 30, 50, 10]
    print(f"heap2: {heap2} -> {is_max_heap(heap2)}")  # False
    
    heap3 = [100, 90, 80, 70, 60, 50, 40]
    print(f"heap3: {heap3} -> {is_max_heap(heap3)}")  # True
    
    heap4 = [50, 100, 80, 70, 60, 50, 40]
    print(f"heap4: {heap4} -> {is_max_heap(heap4)}")  # False
    
    # Граничные случаи
    empty_heap = []
    print(f"empty_heap: {empty_heap} -> {is_max_heap(empty_heap)}")  # True
    
    single_element = [42]
    print(f"single_element: {single_element} -> {is_max_heap(single_element)}")  # True