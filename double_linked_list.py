class Node:
    def __init__(self, data, next_node=None, prev_node=None):
        self.data = data
        self.next_node = next_node
        self.prev_node = prev_node


class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_head(self, data):
        new_node = Node(data)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head  # работа с текущей головой
            self.head.prev_node = new_node  # работа с текущей головой
        self.head = new_node
        print(f"Теперь в голове узел с данными {self.head.data}")

    def insert_at_tail(self, data):
        new_node = Node(data)
        if self.head is None:
            # return self.insert_at_head(data)
            self.head = new_node
        else:
            self.tail.next_node = new_node
            new_node.prev_node = self.tail
        self.tail = new_node
        print(f"Теперь в хвосте узел с данными {self.tail.data}")

    def remove_from_head(self):
        removed_node = self.head
        self.head = self.head.next_node
        self.head.prev_node = None
        print(f"Были удалены данные {removed_node.data} из головы списка.\nТеперь голова списка {self.head.data}")
        return removed_node.data

    def remove_from_tail(self):
        removed_node = self.tail
        self.tail = self.tail.prev_node
        self.tail.next_node = None
        print(f"Были удалены данные {removed_node.data} из хвоста списка.\nТеперь хвост списка {self.tail.data}")
        return removed_node.data

    def print_ll_from_head(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next_node
        print("Список выведен с начала")

class SonOfLinkedList(LinkedList):

    def print_ll_from_tail(self):
        if self.head:
            current_node = self.tail
            while current_node is not None:
                print(current_node.data)
                current_node = current_node.prev_node
            print('Список выведен с конца.')
        else:
            print('Список пуст.')


    def insert_at_index(self, data, index):

        if index < 0:
            print('Индекс не может быть отрицательным.')
            return False

        if index == 0:
            self.insert_at_head(data)

        current_node = self.head
        current_index = 0
        while current_node is not None and current_index < index:
            current_node = current_node.next_node
            current_index += 1
        if current_node is None:
            self.insert_at_tail(data)
            return True
        new_node = Node(data)
        prev_node = current_node.prev_node
        prev_node.next_node = new_node
        new_node.prev_node = prev_node
        new_node.next_node = current_node
        current_node.prev_node = new_node
        print(f'Вставлен узел с данными {data} на позицию {index}')
        return True

    def remove_node_index(self, index):

        if self.head is None:
            print('Список пуст.')
            return False

        if index < 0:
            print('Индекс не может быть отрицательным.')
            return False

        if index == 0:
            return self.remove_from_head()

        current_node = self.head
        current_index = 0
        while current_node is not None and current_index < index:
            current_node = current_node.next_node
            current_index += 1
        if current_node is None:
            print(f'Индекс {index} вышел за пределы списка.')
            return False
        if current_node == self.tail:
            return self.remove_from_tail()
        prev_nove = current_node.prev_node
        next_node = current_node.next_node
        prev_nove.next_node = next_node
        next_node.prev_node = prev_nove
        print(f'Удален узел с данными {current_node.data} с позиции {index}.')
        return current_node.data

    def remove_node_data(self, data):
        if self.head is None:
            print('Список пуст.')
            return None

        current_node = self.head
        index = 0
        while current_node is not None:
            if current_node.data == data:
                if current_node == self.head:
                    return self.remove_from_head()
                elif current_node == self.tail:
                    return self.remove_from_tail()
                else:
                    prev_node = current_node.prev_node
                    next_node = current_node.next_node
                    prev_node.next_node = next_node
                    next_node.prev_node = prev_node
                    print(f'Удален узел с данными {data} под индексом {index}')
                    return current_node.data
            current_node = current_node.next_node
            index += 1
        print(f'Узел с данными {data}, не найден.')
        return None

    def len_ll(self):
        current_node = self.head
        ll = 0
        while current_node is not None:
            ll += 1
            current_node = current_node.next_node
        print(f'Длина списка: {ll}.')
        return ll

    def contains_from_head(self, data):
        current_node = self.head
        index = 0
        while current_node is not None:
            if current_node.data == data:
                print(f'Элемент {data} был найден с головы под индексом {index}')
                return True
            current_node = current_node.next_node
            index += 1
        print(f'Элемент {data} не найден при поиске с головы.')
        return False

    def contains_from_tail(self, data):
        current_node = self.tail
        index = self.len_ll() - 1
        while current_node is not None:
            if current_node.data == data:
                print(f'Элемент {data} был найден с хвоста под индексом {index}')
                return True
            current_node = current_node.prev_node
            index -= 1
        print(f'Элемент {data} не найден при поиске с хвоста.')
        return False

    def contains_from(self, data, direction='1'):
        if direction == '1':
            return self.contains_from_head(data)
        elif direction == '2':
            return self.contains_from_tail(data)
        else:
            print('Неверно выбрано направление.')
            return False


if __name__ == '__main__':
    dll = SonOfLinkedList()
    dll.insert_at_tail(10)
    dll.insert_at_tail(20)
    dll.insert_at_tail(30)
    dll.insert_at_tail(40)
    dll.insert_at_tail(50)

    dll.print_ll_from_head()
    dll.print_ll_from_tail()

    dll.len_ll()

    dll.insert_at_index(25, 2)
    dll.print_ll_from_head()
    dll.contains_from_head(30)
    dll.contains_from_tail(30)
    dll.contains_from(25, '1')
    dll.contains_from(50, '2')

    dll.remove_node_index(2)
    dll.insert_at_head(5)
    dll.remove_node_data(5)
    dll.print_ll_from_head()

    dll.len_ll()