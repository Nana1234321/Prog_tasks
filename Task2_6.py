"""
Task 6: Является ли строка палиндромом

Реализуем здесь несколько способов с помощью встроенных структур
"""

from collections import deque

"""
Способ 1:
- Проверяет, является ли строка палиндромом с использованием стека.
- Сложность O(n)
- Доп. аллокация памяти O(n) 
"""

def is_palindrom_var_1(s):
    stack = deque()  # Используем deque как стек
    
    for char in s:
        stack.append(char)
    
    # Проверяем, совпадают ли символы при извлечении из стека
    for char in s:
        if char != stack.pop():  # pop() извлекает с конца (LIFO)
            return False
    
    return True


"""
Способ 2:
- Проверяет, является ли строка палиндромом с использованием дека.
"""
def is_palindrom_var_2(s):
    stack = deque()
    
    for char in s:
        stack.append(char)
    
    # Сравниваем строку с обратным порядком из стека
    reversed_s = ''
    while stack:
        reversed_s += stack.pop()
    
    return s == reversed_s

"""
   Способ 3:
   - Два указателя
   - Сложность O(n)
   - нет доп. затрат по памяти 
"""

def is_palindrome_two_pointers(s):
    left = 0
    right = len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    
    return True

def main():
    print("Введите  строку:")
    s = input().strip()
    print(is_palindrom_var_1(s))
    print(is_palindrom_var_2(s))
    print(is_palindrome_two_pointers(s))

if __name__ == "__main__":
    main()