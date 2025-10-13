"""
Task3: ReverseArray_2
Description: Дан массив
Необходимо развернуть часть его
"""
from typing import List

def ReverseArr(nums: List[int], left: int, right: int) -> List[int]:
    while(left < right):
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

    return nums
        
def main():
    print(" Write array")
    nums = [int(x) for x in input().split()]
    k = int(input())
    n = len(nums)
    k = k % n
    nums = ReverseArr(nums, 0, n - 1)
    nums = ReverseArr(nums, 0, k - 1)
    print("result", ReverseArr(nums, k , n-1))


if __name__ == "__main__":
    main()