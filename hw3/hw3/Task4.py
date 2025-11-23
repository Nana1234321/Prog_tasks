def extra_letter(a, b):
    """
    Находит лишнюю букву в строке b, которой нет в строке a
    """
    hash_map_a = {}
    
    # Заполняем хэш-таблицу для строки a
    for char in a:
        hash_map_a[char] = hash_map_a.get(char, 0) + 1
    
    # Проходим по строке b и вычитаем из хэш-таблицы
    for char in b:
        if char in hash_map_a:
            hash_map_a[char] -= 1
            # Если счетчик стал 0 - удаляем элемент
            if hash_map_a[char] == 0:
                del hash_map_a[char]
        else:
            # Если буквы нет в хэш-таблице - это лишняя буква
            return char
    
    return ""

from collections import Counter

def extra_letter_counter(a, b):
    """
    Версия с использованием Counter - прикольный подкласс для подсчета хешируемых объектов
    """
    counter_a = Counter(a)
    
    for char in b:
        if char not in counter_a or counter_a[char] == 0:
            return char
        counter_a[char] -= 1
    
    return ""



# Тестирование
def test_extra_letter():
    print("=== ТЕСТИРОВАНИЕ EXTRA_LETTER ===")
    
    test_cases = [
        ("abc", "abcd", "d"),      # Лишняя буква в конце
        ("abcd", "abcde", "e"),    # Лишняя буква в конце
        ("hello", "helloo", "o"),  # Лишняя буква в середине
        ("test", "ttes", ""),     # Лишняя буква в начале
        ("a", "aa", "a"),          # Дублирование буквы
        ("", "x", "x"),            # Пустая первая строка
        ("abc", "abc", ""),        # Нет лишней буквы
        ("abc", "abxc", "x"),      # Лишняя буква в середине
    ]
    
    for i, (a, b, expected) in enumerate(test_cases, 1):
        result1 = extra_letter(a, b)
        result2 = extra_letter_counter(a, b)
        
        
        status1 = "YES" if result1 == expected else "NO"
        status2 = "YES" if result2 == expected else "NO"
        
        print(f"Тест {i}: {status1} {status2}  a='{a}', b='{b}'")
        print(f"   Результаты: hash_map='{result1}', counter='{result2}'")
        print(f"   Ожидалось: '{expected}'")
        print()


if __name__ == "__main__":
    test_extra_letter()
    