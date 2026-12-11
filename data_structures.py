"""Simple, educational implementations of the data structures used by the app."""

class StudentNode:
    def __init__(self, student):
        self.student = student
        self.next = None


class StudentLinkedList:
    """Singly linked list used to demonstrate node-based student traversal."""
    def __init__(self):
        self.head = None

    def append(self, student):
        node = StudentNode(student)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = node

    def to_list(self):
        result, current = [], self.head
        while current:
            result.append(current.student)
            current = current.next
        return result


class AttendanceQueue:
    """FIFO queue: attendance entries are processed in the order added."""
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        return self._items.pop(0) if self._items else None

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


class UndoStack:
    """LIFO stack of previous application snapshots."""
    def __init__(self):
        self._items = []

    def push(self, snapshot):
        self._items.append(snapshot)

    def pop(self):
        return self._items.pop() if self._items else None

    def is_empty(self):
        return len(self._items) == 0


def linear_search(records, key, value):
    """Return the first record whose selected field matches value."""
    target = str(value).strip().lower()
    for record in records:
        if str(record.get(key, "")).strip().lower() == target:
            return record
    return None


def bubble_sort(records, key):
    """Return a sorted copy using the beginner-friendly Bubble Sort algorithm."""
    result = list(records)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            left, right = str(result[j].get(key, "")).lower(), str(result[j + 1].get(key, "")).lower()
            if left > right:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result
