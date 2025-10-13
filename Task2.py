"""
Task2: ReverseArray
Description: Дан массив
Необходимо развернуть его
"""
from typing import List

def ReverseArr(nums: List[int]) -> List[int]:
    left = 0
    right = len(nums) - 1
    while(left < right):
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

    return nums
        
def main():
    print(" Write array")
    nums = [int(x) for x in input().split()]
    print("result: ", ReverseArr(nums))

if __name__ == "__main__":
    main()