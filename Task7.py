"""
Task6: Sorting array of 0,1,2
Description: Необходимо отсортировать массив из 0,1,2
"""
from typing import List

def SortArr(nums: List[int]) -> List[int]:
    if len(nums) <= 1:
        return nums
    low = 0
    mid = 0
    high = len(nums) - 1

    while(mid <= high):
        if nums[mid] == 2:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
        elif nums[mid] == 0:
            nums[mid], nums[low] = nums[low], nums[mid]
            low += 1
            mid += 1
        else:
            mid += 1
        
    return nums

def main():
    print(" Write array")
    nums = [int(x) for x in input().split()]
    print("result: ", SortArr(nums))

if __name__ == "__main__":
    main()
        
