"""
Task1: TwoSum
Description: Дан отсортированный массив и некоторое target
Необходимо найти два числа в массиве, которые в сумме дают target
"""
from typing import List

def TwoSums(nums: List[int], target: int) -> List[int]:

    index_start = 0
    index_end = len(nums) - 1
    sum = nums[index_start] + nums[index_end]
    while (index_start < index_end):
        if target == sum:
            return nums[index_start], nums[index_end]
        elif target > sum:
            index_start += 1
            sum = nums[index_start] + nums[index_end]
        else:
            index_end -= 1
            sum = nums[index_start] + nums[index_end]
    raise ValueError(f"Не найдено двух чисел, дающих в сумме {target}")

# Протестируем нашу функцию TwoSum

def main():
    try:
        print("Write array")
        nums_str = input().strip()
        if not nums_str:
            raise ValueError("Array can not be empty")
        
        # Преобразуем ввод в массив чисел
        nums = [int(x) for x in nums_str.split()]
        target_input = input().strip()
        
        if not target_input:
            raise ValueError("Target can not be empty")
        
        # Преобразуем ввод в число
        target = int(target_input)
        
        print("result: ", TwoSums(nums, target))

    except ValueError as e:
        if "can not be found" in str(e).lower():
            print(f"Error: {e}")
        else:
            print(f"Error enter: {e}")

if __name__ == "__main__":
    main()
