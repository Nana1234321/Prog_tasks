def two_sum(data, target):
    """
    Находит два элемента массива, которые в сумме дают target
    Возвращает индексы этих элементов
    """
    cache = {}
    
    # Заполняем словарь: значение -> индекс
    for i in range(len(data)):
        cache[data[i]] = i
    
    # Ищем пару
    for i in range(len(data)):
        diff = target - data[i]
        if diff in cache and cache[diff] != i:  # проверяем, что это не тот же элемент
            return [i, cache[diff]]
    
    return []


# Тестирование
def test_two_sum():
    print("=== ТЕСТИРОВАНИЕ TWO_SUM ===")
    
    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),      # 2 + 7 = 9
        ([3, 2, 4], 6, [1, 2]),           # 2 + 4 = 6
        ([3, 3], 6, [0, 1]),              # 3 + 3 = 6
        ([1, 2, 3], 10, []),              # нет пары
        ([], 5, []),                      # пустой массив
        ([5], 5, []),                     # один элемент
        ([-1, -2, -3, -4], -6, [1, 3]),   # отрицательные числа
    ]
    
    for i, (data, target, expected) in enumerate(test_cases, 1):
        result1 = two_sum(data, target)
        
        # Сортируем результаты для корректного сравнения
        result1_sorted = sorted(result1)
        expected_sorted = sorted(expected)
        
        status1 = "YES" if result1_sorted == expected_sorted else "NO"
        
        print(f"Тест {i}: {status1} data={data}, target={target}")
        print(f"   Результаты: basic={result1}")
        print(f"   Ожидалось: {expected}")

if __name__ == "__main__":
    test_two_sum()
    