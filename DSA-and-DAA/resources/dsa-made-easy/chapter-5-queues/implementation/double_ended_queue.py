"""Double-ended queue (deque) on a circular doubly linked list.

Problem
-------
Implement a double-ended queue that supports insertion and deletion at both the
front and the back, each in O(1) time.

Solution
--------
Store the items in a *circular* doubly linked list and keep only a ``head``
reference (the front). The back is ``head.prev``, so it is reachable in O(1)
without a separate tail pointer. Each operation relinks a constant number of
``prev`` and ``next`` references. ``push_front`` is ``push_back`` followed by
moving the head one node backwards onto the new node.
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import Generic, TypeVar

__all__ = ["DoubleEndedQueue"]

T = TypeVar("T")


class _Node(Generic[T]):
    """A doubly linked list node."""

    __slots__ = ("data", "next", "prev")

    def __init__(self, data: T) -> None:
        self.data = data
        self.next: _Node[T] = self  # a lone node is its own neighbour
        self.prev: _Node[T] = self


class DoubleEndedQueue(Generic[T]):
    """A double-ended queue with O(1) operations at both ends.

    Examples:
        >>> deq = DoubleEndedQueue()
        >>> deq.push_back(10)
        >>> deq.push_front(20)
        >>> deq.push_back(30)
        >>> list(deq), len(deq)
        ([20, 10, 30], 3)
        >>> deq.pop_back(), deq.pop_front(), deq.peek_front()
        (30, 20, 10)
    """

    def __init__(self) -> None:
        self._head: _Node[T] | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        """Yield the items from the front to the back."""
        node = self._head
        for _ in range(self._size):
            if node is None:
                return
            yield node.data
            node = node.next

    def push_back(self, data: T) -> None:
        """Insert ``data`` at the back."""
        new_node = _Node(data)
        if self._head is None:
            self._head = new_node
        else:
            tail = self._head.prev
            new_node.prev = tail
            new_node.next = self._head
            tail.next = new_node
            self._head.prev = new_node
        self._size += 1

    def push_front(self, data: T) -> None:
        """Insert ``data`` at the front."""
        self.push_back(data)
        if self._head is not None:
            self._head = self._head.prev  # the new back node becomes the front

    def pop_back(self) -> T:
        """Remove and return the back item.

        Raises:
            IndexError: If the deque is empty.
        """
        if self._head is None:
            raise IndexError("pop from empty deque")
        return self._unlink(self._head.prev)

    def pop_front(self) -> T:
        """Remove and return the front item.

        Raises:
            IndexError: If the deque is empty.
        """
        if self._head is None:
            raise IndexError("pop from empty deque")
        return self._unlink(self._head)

    def peek_front(self) -> T:
        """Return the front item without removing it.

        Raises:
            IndexError: If the deque is empty.
        """
        if self._head is None:
            raise IndexError("peek from empty deque")
        return self._head.data

    def peek_back(self) -> T:
        """Return the back item without removing it.

        Raises:
            IndexError: If the deque is empty.
        """
        if self._head is None:
            raise IndexError("peek from empty deque")
        return self._head.prev.data

    def _unlink(self, node: _Node[T]) -> T:
        """Remove ``node`` (the head or the tail) from the circle and return its data."""
        if node.next is node:  # the only node
            self._head = None
        else:
            node.prev.next = node.next
            node.next.prev = node.prev
            if node is self._head:
                self._head = node.next
        node.next = node.prev = node  # detach the removed node completely
        self._size -= 1
        return node.data


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
