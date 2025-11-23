def fast_copy(n, x, y):
    """
    Находит минимальное время для печати n копий на двух ксероксах
    Исправленная версия
    """
    if n == 0:
        return 0
    
    # Оба ксерокса начинают работать одновременно!
    # Не нужно выделять первый лист отдельно
    
    left = 0
    right = n * max(x, y)  # верхняя граница
    
    while left < right:
        mid = (left + right) // 2
        
        # Сколько копий можем напечатать за время mid
        total_copies = mid // x + mid // y
        
        if total_copies < n:
            left = mid + 1
        else:
            right = mid
    
    return left

def test_copy_time():
    print("=== ТЕСТИРОВАНИЕ ФУНКЦИИ COPY_TIME ===")
    
    test_cases = [
        (5, 1, 2),    # n=5, x=1, y=2
        (4, 1, 1),    # n=4, x=1, y=1
        (1, 2, 3),    # n=1, x=2, y=3
        (10, 2, 5),   # n=10, x=2, y=5
        (100, 1, 1),  # n=100, x=1, y=1
        (1, 1, 1),    # n=1, x=1, y=1
        (3, 2, 3),    # n=3, x=2, y=3
    ]
    
    for n, x, y in test_cases:
        result = fast_copy(n, x, y)
        print(f"n={n}, x={x}, y={y} → время = {result}")


if __name__ == "__main__":
    test_copy_time()