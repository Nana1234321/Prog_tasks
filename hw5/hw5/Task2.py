import heapq
from typing import List

"""
    Объединяет K отсортированных массивов в один отсортированный массив
    с использованием минимальной кучи.
    
"""

def merge_k_sorted_arrays(sorted_arrays: List[List[int]]) -> List[int]:
    if not sorted_arrays:
        return []
    
    # Минимальная куча (в Python heapq реализует min-heap)
    heap = []
    merged_array = []
    
    # Инициализируем кучу первыми элементами каждого массива
    for i, array in enumerate(sorted_arrays):
        if array:  # если массив не пустой
            # (значение, индекс массива, индекс элемента в массиве)
            heapq.heappush(heap, (array[0], i, 0))
    
    # Пока куча не пуста
    while heap:
        # Извлекаем наименьший элемент
        value, array_idx, element_idx = heapq.heappop(heap)
        merged_array.append(value)
        
        # Если в текущем массиве есть следующий элемент, добавляем его в кучу
        if element_idx + 1 < len(sorted_arrays[array_idx]):
            next_value = sorted_arrays[array_idx][element_idx + 1]
            heapq.heappush(heap, (next_value, array_idx, element_idx + 1))
    
    return merged_array


