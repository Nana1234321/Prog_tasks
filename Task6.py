"""
Task6: Sorting array of 0,1
Description: Необходимо за O(n) отсортировать массив из 0,1
"""
from typing import List

def SortArr(nums: List[int]) -> List[int]:
    left = 0
    right = len(nums) - 1
    while left < right:
        if nums[left] == 0:
            left +=1
        elif nums[right] == 1:
            right -= 1
        elif nums[left] == 1 and nums[right] == 0:
            nums[left], nums[right] = nums[right], nums[left]
        
    return nums

def main():
    print(" Write array")
    nums = [int(x) for x in input().split()]
    print("result: ", SortArr(nums))

if __name__ == "__main__":
    main()
