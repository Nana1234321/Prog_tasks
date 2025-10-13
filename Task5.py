"""
Task5: Merge two sorted arrays without using 3rd array
Description: Даны 2 отсортированных массива, размер первого = n + m
Необходимо слить в один отсортированный
"""
from typing import List

def MergeArr(nums_1: List[int], m: int, nums_2: List[int], n: int) -> List[int]:
    # m - число реальных жлементов в nums_1
    # n - размер nums_2
    i = m - 1      # Последний элемент в nums_1
    j = n - 1      # Последний элемент в nums_2
    k = m + n - 1  # Последняя позиция в nums_1
    
    while j >= 0:
        if i >= 0 and nums_1[i] > nums_2[j]:
            nums_1[k] = nums_1[i]
            i -= 1
        else:
            nums_1[k] = nums_2[j]
            j -= 1
        k -= 1
    
    return nums_1

def main():
    print(" Write arrays")
    nums_1 = [int(x) for x in input().split()]
    m = int(input())
    nums_2 = [int(x) for x in input().split()]
    n = int(input())
    print("result: ", MergeArr(nums_1, m, nums_2, n))

if __name__ == "__main__":
    main()