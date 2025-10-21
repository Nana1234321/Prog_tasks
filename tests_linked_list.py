import unittest
from linked_list import LinkedList, ListNode  # предполагаем, что твой код в файле linked_list.py


class TestLinkedListTasks(unittest.TestCase):

    def setUp(self):
        """Создаём новый список перед каждым тестом"""
        self.lst = LinkedList()

    # === TASK 1 ===
    def test_has_cycle_false(self):
        """Список без цикла"""
        for i in [1, 2, 3, 4]:
            self.lst.push_back(i)
        self.assertFalse(self.lst.has_cycle())

    def test_has_cycle_true(self):
        """Создаём цикл вручную"""
        for i in [1, 2, 3, 4]:
            self.lst.push_back(i)
        # создаём цикл: последний элемент указывает на второй
        tail = self.lst.head
        while tail.next:
            tail = tail.next
        tail.next = self.lst.head.next
        self.assertTrue(self.lst.has_cycle())

    def test_cycle_length_zero(self):
        """Длина цикла = 0, если его нет"""
        for i in [1, 2, 3]:
            self.lst.push_back(i)
        self.assertEqual(self.lst.cycle_length(), 0)

    def test_cycle_length_nonzero(self):
        """Проверяем правильность длины цикла"""
        for i in [1, 2, 3, 4, 5]:
            self.lst.push_back(i)
        # создаём цикл длиной 3
        tail = self.lst.head
        while tail.next:
            tail = tail.next
        tail.next = self.lst.head.next.next  # цикл с узла 3
        self.assertEqual(self.lst.cycle_length(), 3)

    # === TASK 2 ===
    def test_reverse(self):
        """Проверка разворота списка"""
        for i in [1, 2, 3, 4]:
            self.lst.push_back(i)
        self.lst.reverse()
        self.assertEqual(str(self.lst), "4 -> 3 -> 2 -> 1 -> None")

    # === TASK 3 ===
    def test_get_middle_node_odd(self):
        """Средний элемент при нечётной длине"""
        for i in [1, 2, 3, 4, 5]:
            self.lst.push_back(i)
        middle = self.lst.get_middle_node()
        self.assertEqual(middle.value, 3)

    def test_get_middle_node_even(self):
        """Средний элемент при чётной длине (второй из двух средних)"""
        for i in [1, 2, 3, 4]:
            self.lst.push_back(i)
        middle = self.lst.get_middle_node()
        self.assertEqual(middle.value, 3)

    def test_get_middle_node_empty(self):
        """Средний элемент пустого списка"""
        self.assertIsNone(self.lst.get_middle_node())

    # === TASK 4 ===
    def test_remove_elements(self):
        """Удаляем все элементы со значением 2"""
        for i in [1, 2, 3, 2, 4, 2]:
            self.lst.push_back(i)
        self.lst.remove_elements(2)
        self.assertEqual(str(self.lst), "1 -> 3 -> 4 -> None")

    def test_remove_elements_2(self):
        """Проверяем альтернативную реализацию удаления"""
        for i in [2, 2, 3, 4, 2, 5]:
            self.lst.push_back(i)
        self.lst.remove_elements_2(2)
        self.assertEqual(str(self.lst), "3 -> 4 -> 5 -> None")

    def test_remove_elements_all(self):
        """Удаляем все элементы — список должен стать пустым"""
        for i in [7, 7, 7]:
            self.lst.push_back(i)
        self.lst.remove_elements(7)
        self.assertTrue(self.lst.is_empty())


if __name__ == "__main__":
    unittest.main()