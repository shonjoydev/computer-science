"""Put even numbers before odd numbers in a linked list.

Problem
-------
Rearrange a list of integers so that all even values come before all odd
values, keeping the relative order within each group. (Problems 44 and 52 of
the chapter are the same task.)

Solution
--------
Distribute the nodes into an even list and an odd list in one pass, then
append the odd list to the even list. The nodes are relinked, not copied.
O(n) time, O(1) space.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = ["even_before_odd", "exchange_even_odd"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def exchange_even_odd(head: Node | None) -> Node | None:
    """Move even values before odd values, preserving order within each group.

    Examples:
        >>> _values(exchange_even_odd(_build([1, 2, 3, 4, 5, 6])))
        [2, 4, 6, 1, 3, 5]
        >>> exchange_even_odd(None) is None
        True
    """
    even_dummy, odd_dummy = Node(0), Node(0)
    even_tail, odd_tail = even_dummy, odd_dummy
    current = head
    while current is not None:
        if current.data % 2 == 0:
            even_tail.next = current
            even_tail = current
        else:
            odd_tail.next = current
            odd_tail = current
        current = current.next
    odd_tail.next = None
    even_tail.next = odd_dummy.next
    return even_dummy.next


even_before_odd = exchange_even_odd  # problem 52 is the same task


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
