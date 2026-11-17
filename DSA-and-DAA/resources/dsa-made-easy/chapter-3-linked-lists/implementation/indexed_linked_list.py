"""Constant-time indexed access to a linked list.

Problem
-------
Reading the i-th element of a linked list normally costs O(n). Provide O(1)
access by index while keeping the linked-list structure.

Solution
--------
Combine the list with a hash table mapping each index to its node. Appending
adds one table entry, so ``append`` is amortized O(1), and ``get`` is a single
table lookup, O(1). The price is O(n) extra space for the table.
"""

from __future__ import annotations

__all__ = ["IndexedLinkedList"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


class IndexedLinkedList:
    """A singly linked list with an ``index -> node`` hash table.

    Examples:
        >>> items = IndexedLinkedList()
        >>> for value in (10, 20, 30):
        ...     items.append(value)
        >>> items.get(1), len(items)
        (20, 3)
        >>> items.get(3)
        Traceback (most recent call last):
            ...
        IndexError: index 3 out of range
    """

    def __init__(self) -> None:
        self.head: Node | None = None
        self.tail: Node | None = None
        self._node_at: dict[int, Node] = {}

    def __len__(self) -> int:
        return len(self._node_at)

    def append(self, data: int) -> None:
        """Add ``data`` at the end. Amortized O(1)."""
        node = Node(data)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._node_at[len(self._node_at)] = node

    def get(self, index: int) -> int:
        """Return the value at ``index`` in O(1).

        Raises:
            IndexError: If ``index`` is outside ``0 <= index < len(self)``.
        """
        node = self._node_at.get(index)
        if node is None:
            raise IndexError(f"index {index} out of range")
        return node.data


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
