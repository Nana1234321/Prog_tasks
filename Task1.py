"""
Task: TwoSum
Description: Дан отсортированный массив и некоторое target
Необходимо найти два числа в массиве, которые в сумме дают target
"""
from typing import List

def TwoSums(nums: List[int], target: int) -> List[int]:
    index_start = 0
    index_end = len(nums) - 1
    sum = nums[index_start] + nums[index_end]
    while (sum != target):
        if (target > sum):
            index_start += 1
            sum = nums[index_start] + nums[index_end]
        else:
            index_end -= 1
            sum = nums[index_start] + nums[index_end]
    return nums[index_start], nums[index_end]

# Протестируем нашу функцию TwoSum

def main():
    print(" Write array, then target")
    nums = [int(x) for x in input().split()]
    target = int(input())
    print("result: ", TwoSums(nums, target))

if __name__ == "__main__":
    main()
