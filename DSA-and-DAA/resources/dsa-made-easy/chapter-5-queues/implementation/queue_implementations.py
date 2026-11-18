"""Queue ADT implementations.

Problem
-------
Implement the Queue abstract data type (ADT): a first-in-first-out (FIFO)
collection supporting

* ``enqueue(item)`` - insert an item at the rear,
* ``dequeue()``     - remove and return the item at the front,
* ``front()``       - return the front item without removing it,
* ``len(queue)``    - the number of stored items,
* ``is_empty()``    - whether the queue holds no items.

``dequeue`` and ``front`` on an empty queue raise :class:`QueueUnderflowError`.
``enqueue`` onto a full fixed-capacity queue raises :class:`QueueOverflowError`.

Solutions
---------
``ArrayQueue``
    A fixed-size *circular* array. Indices wrap around the end of the array,
    so slots freed by ``dequeue`` are reused. The queue tracks the index of the
    ``front`` item and its ``size``; the rear index is ``(front + size - 1) %
    capacity``. All operations are O(1); capacity is bounded.
``DynamicArrayQueue``
    An ``ArrayQueue`` that doubles its capacity when full. Growing copies the
    items into the new array in queue order, so ``enqueue`` is O(1) amortized
    and the other operations stay O(1).
``LinkedListQueue``
    A singly linked list with enqueue at the tail and dequeue at the head. Every
    operation is O(1) in the worst case, with no pre-allocation and one extra
    reference per item.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar, cast

__all__ = [
    "ArrayQueue",
    "DynamicArrayQueue",
    "LinkedListQueue",
    "Queue",
    "QueueOverflowError",
    "QueueUnderflowError",
]

T = TypeVar("T")


class QueueUnderflowError(IndexError):
    """Raised when dequeuing from, or reading the front of, an empty queue."""


class QueueOverflowError(OverflowError):
    """Raised when enqueuing onto a full fixed-capacity queue."""


class Queue(ABC, Generic[T]):
    """Abstract base class defining the Queue ADT."""

    @abstractmethod
    def enqueue(self, item: T) -> None:
        """Insert ``item`` at the rear of the queue."""

    @abstractmethod
    def dequeue(self) -> T:
        """Remove and return the front item.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """

    @abstractmethod
    def front(self) -> T:
        """Return the front item without removing it.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """

    @abstractmethod
    def __len__(self) -> int:
        """Return the number of items in the queue."""

    def is_empty(self) -> bool:
        """Return ``True`` if the queue holds no items."""
        return len(self) == 0


class ArrayQueue(Queue[T]):
    """Fixed-capacity queue backed by a circular array.

    Args:
        capacity: Maximum number of items the queue can hold.

    Raises:
        ValueError: If ``capacity`` is not a positive integer.

    Examples:
        >>> queue = ArrayQueue(2)
        >>> queue.enqueue(10)
        >>> queue.enqueue(20)
        >>> queue.enqueue(30)  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        QueueOverflowError: queue is full
        >>> queue.dequeue(), queue.front(), len(queue)
        (10, 20, 1)
        >>> queue.enqueue(30)  # reuses the freed slot by wrapping around
        >>> [queue.dequeue(), queue.dequeue()]
        [20, 30]
    """

    def __init__(self, capacity: int = 10) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._items: list[T | None] = [None] * capacity
        self._front = 0  # index of the front item
        self._size = 0

    @property
    def capacity(self) -> int:
        """Maximum number of items the queue can currently hold."""
        return self._capacity

    def is_full(self) -> bool:
        """Return ``True`` if the queue has reached its capacity."""
        return self._size == self._capacity

    def enqueue(self, item: T) -> None:
        """Insert ``item`` at the rear, wrapping around the end of the array.

        Raises:
            QueueOverflowError: If the queue is full.
        """
        if self.is_full():
            raise QueueOverflowError("queue is full")
        rear = (self._front + self._size) % self._capacity
        self._items[rear] = item
        self._size += 1

    def dequeue(self) -> T:
        """Remove and return the front item.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """
        item = self.front()
        self._items[self._front] = None  # release the reference
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        return item

    def front(self) -> T:
        """Return the front item without removing it.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """
        if self._size == 0:
            raise QueueUnderflowError("queue is empty")
        return cast(T, self._items[self._front])

    def __len__(self) -> int:
        return self._size


class DynamicArrayQueue(ArrayQueue[T]):
    """Circular-array queue that doubles its capacity whenever it fills up.

    Args:
        initial_capacity: Starting capacity; must be a positive integer.

    Examples:
        >>> queue = DynamicArrayQueue()
        >>> for value in range(5):
        ...     queue.enqueue(value)
        >>> queue.capacity, len(queue)
        (8, 5)
        >>> [queue.dequeue() for _ in range(3)]
        [0, 1, 2]
    """

    def __init__(self, initial_capacity: int = 1) -> None:
        super().__init__(initial_capacity)

    def enqueue(self, item: T) -> None:
        """Insert ``item`` at the rear, growing the array first if it is full."""
        if self.is_full():
            self._double_capacity()
        super().enqueue(item)

    def _double_capacity(self) -> None:
        """Copy the items, in queue order, into an array twice as large."""
        new_capacity = self._capacity * 2
        new_items: list[T | None] = [None] * new_capacity
        for offset in range(self._size):
            new_items[offset] = self._items[(self._front + offset) % self._capacity]
        self._items = new_items
        self._capacity = new_capacity
        self._front = 0


class _Node(Generic[T]):
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: T) -> None:
        self.data = data
        self.next: _Node[T] | None = None


class LinkedListQueue(Queue[T]):
    """Unbounded queue backed by a singly linked list.

    Items are enqueued at the tail and dequeued at the head, so both
    operations run in O(1) time.

    Examples:
        >>> queue = LinkedListQueue()
        >>> queue.enqueue(1)
        >>> queue.enqueue(2)
        >>> queue.dequeue(), queue.front(), len(queue)
        (1, 2, 1)
        >>> queue.dequeue()
        2
        >>> queue.dequeue()  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        QueueUnderflowError: queue is empty
    """

    def __init__(self) -> None:
        self._head: _Node[T] | None = None  # the front of the queue
        self._tail: _Node[T] | None = None  # the rear of the queue
        self._size = 0

    def enqueue(self, item: T) -> None:
        """Insert ``item`` at the rear."""
        node = _Node(item)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def dequeue(self) -> T:
        """Remove and return the front item.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """
        if self._head is None:
            raise QueueUnderflowError("queue is empty")
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        node.next = None
        self._size -= 1
        return node.data

    def front(self) -> T:
        """Return the front item without removing it.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """
        if self._head is None:
            raise QueueUnderflowError("queue is empty")
        return self._head.data

    def __len__(self) -> int:
        return self._size


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
