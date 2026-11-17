"""Insert a node into a sorted linked list.

Problem
-------
Given the head of a list sorted in non-decreasing order and a new node, insert
the node so the list stays sorted, and return the (possibly new) head.

Solution
--------
Walk while the current value is less than or equal to the new value, keeping
the previous node, then splice the new node in before the first greater node.
Equal values keep their original order (the new node goes after them).
O(n) time, O(1) space.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = ["insert_in_sorted_list"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def insert_in_sorted_list(head: Node | None, new_node: Node) -> Node:
    """Insert ``new_node`` into the sorted list starting at ``head``.

    Args:
        head: First node of a list sorted in non-decreasing order, or ``None``.
        new_node: The node to insert; its ``next`` is overwritten.

    Returns:
        The head of the list after insertion.

    Examples:
        >>> _values(insert_in_sorted_list(_build([1, 3, 5]), Node(4)))
        [1, 3, 4, 5]
        >>> _values(insert_in_sorted_list(_build([2, 3]), Node(1)))
        [1, 2, 3]
        >>> _values(insert_in_sorted_list(None, Node(7)))
        [7]
    """
    if head is None:
        new_node.next = None
        return new_node
    previous: Node | None = None
    current: Node | None = head
    while current is not None and current.data <= new_node.data:
        previous = current
        current = current.next
    new_node.next = current
    if previous is None:
        return new_node  # the new node becomes the head
    previous.next = new_node
    return head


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
