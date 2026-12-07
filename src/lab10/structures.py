from collections import deque
from typing import Any

def stack_push(st: list, item: Any) -> None:
    """Добавляет элемент в стек."""
    st.append(item)

def stack_pop(st: list) -> Any:
    """Удаляет и возвращает верхний элемент стека."""
    if not st:
        raise IndexError("Нельзя удалить элемент. Стек пуст.")
    return st.pop()

def stack_peek(st: list) -> Any | None:
    """Возвращает верхний элемент стека (None, если стек пуст)."""
    return st[-1] if st else None

def stack_is_empty(st: list) -> bool:
    """Проверяет, пуст ли стек."""
    return len(st) == 0



def queue_enqueue(q: deque, item: Any) -> None:
    """Добавляет элемент в конец очереди."""
    q.append(item)



def queue_dequeue(q: deque) -> Any:
    """Удаляет и возвращает первый элемент очереди."""
    if not q:
        raise IndexError("Нельзя удалить элемент. Очередь пуста.")
    return q.popleft()


def queue_peek(q: deque) -> Any | None:
    """Возвращает первый элемент очереди (None, если очередь пуста)."""
    return q[0] if q else None


def queue_is_empty(q: deque) -> bool:
    """Проверяет, пуста ли очередь."""
    return len(q) == 0

def is_balanced(s: str) -> bool:
    st=[]
    pairs = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in pairs.values():
            st.append(char)
        elif char in pairs:
            if not st or st.pop() != pairs[char]:
                return False
    return stack_is_empty(st)

if __name__ == "__main__":
    # Пример использования стека
    st = []
    stack_push(st, 1)
    stack_push(st, 2)
    print("Стек после добавления элементов: ", st)
    print("Удаленный элемент: ", stack_pop(st))
    print("Верхний элемент: ", stack_peek(st))
    print("Пуст ли стек: ", stack_is_empty(st))

    # Пример использования очереди
    q = deque()
    queue_enqueue(q, 1)
    queue_enqueue(q, 2)
    print("Очередь после добавления элементов: ", q)
    print("Удаленный элемент: ", queue_dequeue(q))
    print("Первый элемент: ", queue_peek(q))
    print("Пуста ли очередь: ", queue_is_empty(q))

    print("Сбалансирована ли строка (){}[]: ", is_balanced("(){}[]"))
    print("Сбалансирована ли строка ({[)]}: ", is_balanced("({[)]}"))
