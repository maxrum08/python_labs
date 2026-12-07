

class Node:
    """Узел односвязного списка.

    Сложность создания узла: O(1).
    """
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ll_from_list(values) -> Node | None:
    """Создает связанный список из списка значений.

    Сложность: O(n).
    """
    if not values:
        return None
    head = Node(values[0])
    cur = head
    for value in values[1:]:
        cur.next = Node(value)
        cur = cur.next
    return head

def ll_to_list(head: Node | None) -> list:
    """Преобразует связанный список в список значений.

    Сложность: O(n).
    """
    values = []
    cur = head
    while cur:
        values.append(cur.value)
        cur = cur.next
    return values

def ll_length(head: Node | None) -> int:
    """Возвращает длину связанного списка.

    Сложность: O(n).
    """
    length = 0
    cur = head
    while cur is not None:
        length += 1
        cur = cur.next
    return length

def ll_prepend(head, value) -> Node:
    """Добавляет элемент в начало связанного списка.

    Сложность: O(1).
    """
    return Node(value, head)

def ll_append(head, value) -> Node:
    """Добавляет элемент в конец связанного списка.

    Сложность: O(n).
    """
    new_node = Node(value)
    if head is None:
        return new_node
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node
    return head

def ll_insert(head, idx: int, value) -> Node:
    """Вставляет элемент по индексу в связанный список.

    Сложность: O(n).
    """
    if idx < 0 or idx > ll_length(head):
        raise IndexError("Индекс выходит за пределы списка.")
    if idx == 0:
        return ll_prepend(head, value)
    cur = head
    for _ in range(idx - 1):
        cur = cur.next
    new_node = Node(value, cur.next)
    cur.next = new_node
    return head

def ll_remove(head, value) -> Node | None:
    """Удаляет первый элемент с указанным значением из связанного списка.

    Сложность: O(n).
    """
    if head is None:
        return None
    if head.value == value:
        return head.next
    cur = head
    while cur.next is not None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return head
        cur = cur.next
    return head

def ll_reverse(head) -> Node | None:
    """Разворачивает связанный список.

    Сложность: O(n).
    """
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

def ll_repr(head) -> str | None:
    """Возвращает строковое представление связанного списка.

    Сложность: O(n).
    """
    values = []
    cur = head
    if cur is None:
        return None
    while cur is not None:
        values.append(f'[{cur.value}]')
        cur = cur.next
    values.append("None")
    return " -> ".join(values)

if __name__ == "__main__":
    # Пример использования связанного списка
    values = [1, 2, 3]
    head = ll_from_list(values)
    print("Связанный список: ", ll_repr(head))
    print("Длина списка: ", ll_length(head))
    head = ll_append(head, 4)
    print("После добавления в конец: ", ll_repr(head))
    head = ll_prepend(head, 0)
    print("После добавления в начало: ", ll_repr(head))
    head = ll_insert(head, 2, 1.5)
    print("После вставки по индексу 2: ", ll_repr(head))
    head = ll_remove(head, 3)
    print("После удаления значения 3: ", ll_repr(head))
    head = ll_reverse(head)
    print("После разворота списка: ", ll_repr(head))