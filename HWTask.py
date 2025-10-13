"""
HWTask: Pull zeros in the end of array
Description: Необходимо все нули, имеющиеся в массиве, загнать в конец
"""
from typing import List

def SortArr(nums: List[int]) -> List[int]:
    left = 0
    right = len(nums) - 1

    while left < right:
        if nums[left] == 0:
            nums[left], nums[right] = nums[right], nums[left]
            right -= 1
        else:
            left += 1
    
    return nums

def main():
    print(" Write array")
    nums = [int(x) for x in input().split()]
    print("result: ", SortArr(nums))

if __name__ == "__main__":
    main()
        

"""
Можно также решить следующими способами: Способ 2
Считаем ненулевые элементы и перемещаем их и заполняем нулями оставшуюся часть

def move_zeros_counting(nums: List[int]) -> List[int]:

    count = 0
    
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[count] = nums[i]
            count += 1
    
    while count < len(nums):
        nums[count] = 0
        count += 1
    
    return nums
"""


"""
А ещё так, если воспользоваться преимуществами языка
Но здесь потребуется O(n) памяти:(

def move_zeros_python(nums: List[int]) -> List[int]:

    non_zeros = [x for x in nums if x != 0]
    zeros = [0] * (len(nums) - len(non_zeros))
    return non_zeros + zeros

"""