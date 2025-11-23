# Альтернативная версия с более эффективной проверкой
def feed_animals(animals, food):
    """
    Версия с оптимизированной проверкой
    """
    if len(animals) == 0 or len(food) == 0:
        return 0
    
    animals_sorted = sorted(animals)
    food_sorted = sorted(food, reverse=True)
    
    def can_feed_k(k):
        if k > len(animals_sorted) or k > len(food_sorted):
            return False
        
        # Более эффективная проверка: сразу сравниваем k-е значения
        needed = animals_sorted[:k]
        available = sorted(food_sorted[:k])  # k самых больших порций, отсортированных
        
        # Проверяем попарно: i-я порция должна кормить i-го малоежку
        for i in range(k):
            if available[i] < needed[i]:
                return False
        return True
    
    # Бинарный поиск
    left, right = 0, min(len(animals), len(food))
    result = 0
    
    while left <= right:
        mid = (left + right) // 2
        if can_feed_k(mid):
            result = mid
            left = mid + 1
        else:
            right = mid - 1
    
    return result

# Тестирование
def test_feed_animals():
    print("=== ТЕСТИРОВАНИЕ FEED_ANIMALS (бинарный поиск) ===")
    
    test_cases = [
        # (animals, food, expected)
        ([3, 4, 7], [8, 1, 2], 1),
        ([3, 8, 1, 4], [1, 1, 2], 1),
        ([1, 2, 2], [7, 1], 2),
        ([8, 2, 3, 2], [1, 4, 3, 8], 3),
        ([], [1, 2, 3], 0),
        ([1, 2, 3], [], 0),
        ([1, 1, 1], [1, 1, 1], 3),
        ([5, 5, 5], [1, 2, 3], 0),
        ([2, 3, 4, 5], [5, 4, 3, 2], 4),  # Всех можно накормить
    ]
    
    for i, (animals, food, expected) in enumerate(test_cases, 1):
        result1 = feed_animals(animals, food)
        status1 = "YES" if result1 == expected else "NO"
        print(f"Тест {i}: {status1} animals={animals}, food={food}")
        print(f"   Результат: {result1},  Ожидалось: {expected}")



if __name__ == "__main__":
    test_feed_animals()
    