"""Check whether a linked list has even or odd length.

Problem
-------
Decide whether a singly linked list has an even number of nodes, without
counting them.

Solution
--------
Advance a pointer two nodes at a time. For an even length the pointer ends on
``None``; for an odd length it ends on the last node. O(n) time, O(1) space.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = ["is_length_even"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def is_length_even(head: Node | None) -> bool:
    """Return ``True`` if the list starting at ``head`` has an even length.

    Examples:
        >>> is_length_even(_build([1, 2, 3, 4]))
        True
        >>> is_length_even(_build([1, 2, 3]))
        False
        >>> is_length_even(None)
        True
    """
    pointer = head
    while pointer is not None and pointer.next is not None:
        pointer = pointer.next.next
    return pointer is None


def _build(values: Iterable[int]) -> Node | None:
    """Build a list from ``values`` (used by the doctests)."""
    head: Node | None = None
    for value in reversed(list(values)):
        head = Node(value, head)
    return head


def _values(head: Node | None) -> list[int]:
    """Collect the values of an acyclic list (used by the doctests)."""
    out: list[int] = []
    while head is not None:
        out.append(head.data)
        head = head.next
    return out


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
