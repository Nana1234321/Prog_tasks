class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def merge_two_lists_var_1(l1: ListNode, l2: ListNode) -> ListNode:
    """
    Делаем, путем создания новых фиктивных связей, не изменяя списки
    Сложность: O(n+m) время, O(1) память
    """
    # Создаем фиктивную голову для упрощения логики
    dummy = ListNode(0)
    current = dummy
    
    while l1 and l2:
        if l1.val <= l2.val:
            current.next = ListNode(l1.val)  # Создаем новый узел
            l1 = l1.next
        else:
            current.next = ListNode(l2.val)  # Создаем новый узел
            l2 = l2.next
        current = current.next
    
    # Присоединяем оставшиеся элементы (тоже создавая новые узлы)
    remaining = l1 if l1 else l2
    while remaining:
        current.next = ListNode(remaining.val)
        current = current.next
        remaining = remaining.next
    
    return dummy.next

def merge_two_lists_var_2(l1: ListNode, l2: ListNode) -> ListNode:
    """
    Слияние с изменением исходных списков, переиспользование узлов
    Сложность: O(n+m) время, O(1) память
    """
    if not l1:
        return l2
    if not l2:
        return l1
    
    # Выбираем голову результирующего списка
    if l1.val <= l2.val:
        head = l1
        l1 = l1.next
    else:
        head = l2
        l2 = l2.next
    
    current = head
    
    # Сливаем списки
    while l1 and l2:
        if l1.val <= l2.val:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next
    
    # Присоединяем оставшиеся элементы
    current.next = l1 if l1 else l2
    
    return head

##############################################################

def create_linked_list(values):
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    
    for value in values[1:]:
        current.next = ListNode(value)
        current = current.next
    
    return head

def copy_linked_list(head):
    """Создает копию связного списка"""
    if not head:
        return None
    
    new_head = ListNode(head.val)
    current_old = head.next
    current_new = new_head
    
    while current_old:
        current_new.next = ListNode(current_old.val)
        current_old = current_old.next
        current_new = current_new.next
    
    return new_head

def input_linked_list():
    # Создает односвязный список из введенных чисел
    numbers = input().strip()
    if not numbers:
        return None
    
    numbers_list = list(map(int, numbers.split()))
    return create_linked_list(numbers_list)

def print_linked_list(head):
    # Печатает односвязный список
    if not head:
        print("Пустой список")
        return
    
    elements = []
    current = head
    while current:
        elements.append(str(current.val))
        current = current.next
    
    print(" → ".join(elements) + " → None")

def main():
    print("\nВвод ПЕРВОГО отсортированного списка:")
    list1 = input_linked_list()
    
    print("\nВвод ВТОРОГО отсортированного списка:")
    list2 = input_linked_list()

    # Создаем копии для второй функции, чтобы избежать проблем
    list1_copy = copy_linked_list(list1)
    list2_copy = copy_linked_list(list2)

    print("\nРезультат слияния (вариант 1 - без изменения исходных):")
    merged_1 = merge_two_lists_var_1(list1, list2)
    print_linked_list(merged_1)

    print("\nРезультат слияния (вариант 2 - с изменением исходных):")
    merged_2 = merge_two_lists_var_2(list1_copy, list2_copy)
    print_linked_list(merged_2)

if __name__ == "__main__":
    main()