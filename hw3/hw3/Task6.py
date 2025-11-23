import time
import random
#import matplotlib.pyplot as plt
from typing import List, Callable

def shell_sort_knuth(arr: List[int]) -> List[int]:
    """Сортировка Шелла с последовательностью Кнута"""
    n = len(arr)
    gap = 1
    while gap < n // 3:
        gap = 3 * gap + 1
    
    comparisons = 0
    swaps = 0
    
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap:
                comparisons += 1
                if arr[j - gap] > temp:
                    arr[j] = arr[j - gap]
                    swaps += 1
                    j -= gap
                else:
                    break
            arr[j] = temp
        gap //= 3
    
    return arr, comparisons, swaps

def generate_worst_case_knuth(size: int) -> List[int]:
    """
    Генерирует потенциально худший случай для последовательности Кнута
    Идея: создать массив, где элементы расположены так, что каждый gap 
    приводит к максимальному количеству сравнений
    """
    # Для последовательности Кнута худший случай часто связан с 
    # расположением элементов, которые находятся на расстояниях,
    # кратных степеням 3 друг от друга
    arr = list(range(size))
    
    # Создаем "гребенку" - элементы, которые будут много перемещаться
    # при каждом значении gap
    for gap_sequence in generate_knuth_sequence(size):
        if gap_sequence <= 1:
            continue
        # Перемешиваем элементы на расстояниях, кратных gap
        for i in range(0, size - gap_sequence, gap_sequence):
            if i + gap_sequence < size:
                arr[i], arr[i + gap_sequence] = arr[i + gap_sequence], arr[i]
    
    return arr

def generate_knuth_sequence(n: int) -> List[int]:
    """Генерирует последовательность Кнута"""
    gaps = []
    gap = 1
    while gap < n:
        gaps.append(gap)
        gap = 3 * gap + 1
    return gaps[::-1]  # возвращаем в убывающем порядке

def generate_special_worst_case(size: int) -> List[int]:
    """
    Специальный худший случай для Shell sort с последовательностью Кнута
    Основан на известных исследованиях худших случаев
    """
    arr = list(range(size))
    
    # Известно, что для последовательности Кнута худший случай часто
    # достигается при определенных перестановках отсортированного массива
    # где элементы расположены в "неудачном" порядке для всех gap'ов
    
    # Один из подходов: создать массив, где малые числа находятся в конце,
    # а большие - в начале, но с определенной структурой
    if size >= 10:
        # Разбиваем на сегменты и переставляем их
        segments = 3
        segment_size = size // segments
        result = []
        
        # Создаем сегменты в обратном порядке, но с перемешиванием
        for i in range(segments):
            start = (segments - 1 - i) * segment_size
            segment = list(range(start, start + segment_size))
            if i % 2 == 1:
                segment.reverse()
            result.extend(segment)
        
        # Добавляем оставшиеся элементы
        if len(result) < size:
            result.extend(range(len(result), size))
        
        return result
    
    return arr

def benchmark_with_metrics(algorithm: Callable, arrays: List[List[int]]) -> dict:
    """
    Бенчмарк с метриками сравнений и перемещений
    """
    results = []
    
    for i, arr in enumerate(arrays):
        test_arr = arr.copy()
        
        start_time = time.time()
        sorted_arr, comparisons, swaps = algorithm(test_arr)
        end_time = time.time()
        
        results.append({
            'size': len(arr),
            'time': end_time - start_time,
            'comparisons': comparisons,
            'swaps': swaps,
            'original': arr[:20],  # первые 20 элементов для анализа
            'is_sorted': sorted_arr == sorted(arr)
        })
    
    return results

def analyze_worst_case():
    """Анализ и поиск худшего случая"""
    print("=== ПОИСК ХУДШЕГО СЛУЧАЯ ДЛЯ SHELL SORT ===")
    
    sizes = [10, 100, 500]
    test_cases = {}
    
    for size in sizes:
        test_cases[f'Случайный_{size}'] = generate_random_array(size)
        test_cases[f'Отсортированный_{size}'] = generate_sorted_array(size)
        test_cases[f'Обратный_{size}'] = generate_reverse_sorted_array(size)
        test_cases[f'Гребенка_{size}'] = generate_worst_case_knuth(size)
        test_cases[f'Специальный_{size}'] = generate_special_worst_case(size)
    
    results = {}
    
    for name, array in test_cases.items():
        print(f"\n--- {name} ---")
        sorted_arr, comparisons, swaps = shell_sort_knuth(array.copy())
        
        results[name] = {
            'comparisons': comparisons,
            'swaps': swaps,
            'time': time.time() - time.time()  # упрощенный замер
        }
        
        print(f"Сравнения: {comparisons:8d} | Перемещения: {swaps:8d}")
        print(f"Первые 10 элементов исходного: {array[:10]}")
    
    # Анализ результатов
    print("\n=== АНАЛИЗ РЕЗУЛЬТАТОВ ===")
    worst_by_comparisons = max(results.items(), key=lambda x: x[1]['comparisons'])
    worst_by_swaps = max(results.items(), key=lambda x: x[1]['swaps'])
    
    print(f"Худший по сравнениям: {worst_by_comparisons[0]} ({worst_by_comparisons[1]['comparisons']} сравнений)")
    print(f"Худший по перемещениям: {worst_by_swaps[0]} ({worst_by_swaps[1]['swaps']} перемещений)")

def theoretical_worst_case():
    """Теоретический анализ худшего случая"""
    print("\n=== ТЕОРЕТИЧЕСКИЙ АНАЛИЗ ===")
    print("Для последовательности Кнута (1, 4, 13, 40, 121,...):")
    print("• Худший случай зависит от взаимного расположения элементов")
    print("• Элементы должны быть расположены так, чтобы каждый gap")
    print("  требовал максимального количества сравнений и сдвигов")
    print("• Часто это массивы с определенной 'гребенчатой' структурой")
    print("• Известная оценка сложности: O(n^(3/2))")
    print("• На практике худший случай редко встречается")

# Вспомогательные функции
def generate_random_array(size: int) -> List[int]:
    return [random.randint(0, size * 10) for _ in range(size)]

def generate_sorted_array(size: int) -> List[int]:
    return list(range(size))

def generate_reverse_sorted_array(size: int) -> List[int]:
    return list(range(size, 0, -1))

if __name__ == "__main__":
    analyze_worst_case()
    theoretical_worst_case()
    
    # Демонстрация на небольшом примере
    print("\n=== ДЕМОНСТРАЦИЯ НА МАЛОМ МАССИВЕ ===")
    small_array = generate_special_worst_case(20)
    print(f"Потенциальный худший случай (n=20): {small_array}")
    
    sorted_arr, comp, swaps = shell_sort_knuth(small_array.copy())
    print(f"Результат сортировки: {sorted_arr}")
    print(f"Сравнения: {comp}, Перемещения: {swaps}")