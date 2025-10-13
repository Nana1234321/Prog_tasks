"""
Task4: Merge two sorted arrays
Description: Даны 2 отсортированных массива
Необходимо слить в один отсортированный
"""
from typing import List

def MergeArr(nums_1: List[int], nums_2: List[int]) -> List[int]:
    i = 0
    j = 0
    merged_arr = []
    while i < len(nums_1) and j < len(nums_2):
        if nums_1[i] < nums_2[j]:
            merged_arr.append(nums_1[i])
            i += 1
        else:
            merged_arr.append(nums_2[j])
            j += 1
    
    # Если в каком-то массиве остались числа
    if i != len(nums_1):
        merged_arr.append(nums_1[i:])
    if j != len(nums_2):
        merged_arr.append(nums_2[j:])

    return merged_arr

def main():
    print(" Write arrays")
    nums_1 = [int(x) for x in input().split()]
    nums_2 = [int(x) for x in input().split()]
    print("result: ", MergeArr(nums_1, nums_2))

if __name__ == "__main__":
    main()