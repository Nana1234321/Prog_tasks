class ListNode:
    """Узел односвязного списка"""
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next
    
    def __str__(self):
        return str(self.value)

class LinkedList:
    """Односвязный список"""
    
    def __init__(self):
        # Инициализация пустого списка
        self.head = None
        self.size = 0
    
    def __len__(self):
        # Возвращает количество элементов в списке
        return self.size
    
    def is_empty(self):
        # Проверяет, пуст ли список
        return self.head is None
    
    def push_front(self, value):
        # Добавление элемента в начало списка (O(1))
        new_node = ListNode(value)
        new_node.next = self.head
        self.head = new_node
        self.size += 1
    
    def push_back(self, value):
        # Добавление элемента в конец списка (O(n))
        new_node = ListNode(value)
        
        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        
        self.size += 1
    
    def pop_front(self):
        # Удаление первого элемента (O(1))
        if self.is_empty():
            raise IndexError("Pop from empty list")
        
        value = self.head.value
        self.head = self.head.next
        self.size -= 1
        return value
    
    def pop_back(self):
        # Удаление последнего элемента (O(n))
        if self.is_empty():
            raise IndexError("Pop from empty list")
        
        if self.head.next is None:
            # В списке только один элемент
            value = self.head.value
            self.head = None
        else:
            # Ищем предпоследний элемент
            current = self.head
            while current.next.next is not None:
                current = current.next
            value = current.next.value
            current.next = None
        
        self.size -= 1
        return value
    
    """TASK 1 - CYCLE LIST"""
    def has_cycle(self):
        """
        Проверяет, содержит ли список цикл
        Возвращает True если есть цикл, False если нет
        """
        if self.head is None or self.head.next is None:
            return False
        
        slow = self.head
        fast = self.head
        
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast:
                return True
        
        return False

    def cycle_length(self):
        """
        Вычисляет длину цикла в списке
        Возвращает 0 если цикла нет, иначе длину цикла
        """
        if self.head is None or self.head.next is None:
            return 0
        
        slow = self.head
        fast = self.head
        has_cycle = False
        
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast:
                has_cycle = True
                break
        
        if not has_cycle:
            return 0
        
        # Вычисляем длину цикла
        length = 1
        current = slow.next
        while current != slow:
            length += 1
            current = current.next
        
        return length


    """ TASK 2 - REVERSE LIST"""
    def reverse(self):
        # Разворот списка (O(n))
        prev = None
        current = self.head
        
        while current is not None:
            next_node = current.next  # Сохраняем следующий элемент
            current.next = prev       # Разворачиваем указатель
            prev = current            
            current = next_node       
        
        self.head = prev

    """ TASK 3 - MIDDLE NODE IN LIST"""
    def get_middle_node(self):
        
        if self.is_empty():
            return None
            
        slow = self.head
        fast = self.head
        
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        
        return slow # Пусть возвращать он будет node а не значение
    

    """TASK 4 REMOVE ELEMENTS"""
    def remove_elements(self, value):
        """
        Удаление всех элементов с заданным значением
        Использует dummy-узел для обработки удаления первого элемента
        """
        dummy = ListNode(0)
        dummy.next = self.head
        
        prev = dummy
        current = self.head
        
        while current is not None:
            if current.value == value:
                # Удаляем текущий элемент
                prev.next = current.next
                self.size -= 1
            else:
                # Перемещаем prev только если не удаляли элемент
                prev = current
            current = current.next
        
        # Обновляем head, так как первый элемент мог быть удален
        self.head = dummy.next
        return self.head

    def remove_elements_2(self, value):
        """
        Альтернативная версия удаления элементов
        """
        # Сначала обрабатываем случай, когда нужно удалить элементы из начала
        while self.head is not None and self.head.value == value:
            self.head = self.head.next
            self.size -= 1
        
        # Затем обрабатываем остальные элементы
        current = self.head
        while current is not None and current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                self.size -= 1
            else:
                current = current.next
        
        return self.head

    def clear(self):
        # Очистка списка
        self.head = None
        self.size = 0
    
    def __str__(self):
        # Строковое представление списка
        elements = []
        current = self.head
        
        while current is not None:
            elements.append(str(current.value))
            current = current.next
        
        return " -> ".join(elements) + " -> None"
    
    def __iter__(self):
        # Итератор для списка
        self.current = self.head
        return self
    
    def __next__(self):
        # Следующий элемент итератора
        if self.current is None:
            raise StopIteration
        value = self.current.value
        self.current = self.current.next
        return value

