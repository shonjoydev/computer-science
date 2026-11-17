"""Stack with O(1) ``find_middle`` and ``delete_middle``.

Problem
-------
Design a stack that supports ``push`` and ``pop`` together with
``find_middle`` (return the middle item) and ``delete_middle`` (remove and
return it), all in O(1) time. For a stack of ``n`` items, the middle item is
the one at position ``n // 2`` counting from the top, starting at 0.

Solution
--------
Store the items in a doubly linked list whose head is the top of the stack,
and keep a pointer ``mid`` to the middle node. The middle position only moves
by one node when the size changes, and the direction depends on the parity of
the new size:

* ``push`` - when the new size is odd the middle moves one node toward the
  top; when it is even the middle stays put.
* ``pop`` - when the new size is even the middle moves one node toward the
  bottom; when it is odd the middle stays put.
* ``delete_middle`` - unlink the middle node; the new middle is the node
  that followed it if the old size was odd, or the node before it if even.

Complexity: O(1) time for every operation, O(n) space.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = ["MiddleStack"]

T = TypeVar("T")


class _Node(Generic[T]):
    """A doubly linked list node."""

    __slots__ = ("data", "next", "prev")

    def __init__(self, data: T, next_node: _Node[T] | None = None) -> None:
        self.data = data
        self.prev: _Node[T] | None = None
        self.next = next_node


class MiddleStack(Generic[T]):
    """Stack that can report and delete its middle item in O(1) time.

    Examples:
        >>> stack = MiddleStack()
        >>> for value in (11, 22, 33):
        ...     stack.push(value)
        >>> stack.find_middle()
        22
        >>> stack.push(44)
        >>> stack.find_middle()
        22
        >>> stack.delete_middle()
        22
        >>> stack.find_middle()
        33
        >>> stack.pop()
        44
        >>> len(stack)
        2
    """

    def __init__(self) -> None:
        self._head: _Node[T] | None = None  # top of the stack
        self._mid: _Node[T] | None = None
        self._size = 0

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        node = _Node(item, self._head)
        if self._head is not None:
            self._head.prev = node
        self._head = node
        self._size += 1
        if self._mid is None:
            self._mid = node
        elif self._size % 2 == 1:
            self._mid = self._mid.prev  # the middle moves toward the top

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if self._head is None:
            raise IndexError("pop from empty stack")
        node = self._head
        self._head = node.next
        if self._head is not None:
            self._head.prev = None
        self._size -= 1
        mid = self._mid
        if self._size == 0 or mid is None:
            self._mid = None
        elif self._size % 2 == 0:
            self._mid = mid.next  # the middle moves toward the bottom
        return node.data

    def peek(self) -> T:
        """Return the top item without removing it.

        Raises:
            IndexError: If the stack is empty.
        """
        if self._head is None:
            raise IndexError("peek from empty stack")
        return self._head.data

    def find_middle(self) -> T:
        """Return the middle item without removing it.

        Raises:
            IndexError: If the stack is empty.
        """
        if self._mid is None:
            raise IndexError("find_middle from empty stack")
        return self._mid.data

    def delete_middle(self) -> T:
        """Remove and return the middle item.

        Raises:
            IndexError: If the stack is empty.
        """
        middle = self._mid
        if middle is None:
            raise IndexError("delete_middle from empty stack")
        before, after = middle.prev, middle.next
        if before is not None:
            before.next = after
        else:
            self._head = after
        if after is not None:
            after.prev = before
        self._mid = after if self._size % 2 == 1 else before
        self._size -= 1
        return middle.data

    def __len__(self) -> int:
        return self._size


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
