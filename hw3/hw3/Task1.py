def binary_search_sqrt(target):
    """
    Вычисляет квадратный корень числа методом бинарного поиска
    Возвращает целую часть корня (округление вниз)
    """
    if target < 0:
        raise ValueError("Целевое число не может быть отрицательным")
    
    l = 0
    r = target
    
    while l <= r:
        middle = (l + r) // 2  
        square = middle * middle
        
        if square > target:
            r = middle - 1
        elif square < target:
            l = middle + 1
        else:
            return middle
    
    return r  # возвращаем r, так как это ближайшее целое, не превышающее корень

# Тестирование
def test_sqrt():
    test_cases = [ 2, 3, 8, 10, 17, 100]
    
    for num in test_cases:
        result = binary_search_sqrt(num)
        print("sqrt ~ for  number", num, "is", result )

# Примеры использования
if __name__ == "__main__":

    test_sqrt()