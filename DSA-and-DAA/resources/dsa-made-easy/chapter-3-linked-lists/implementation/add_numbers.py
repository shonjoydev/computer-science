"""Add two numbers represented by linked lists.

Problem
-------
Two non-negative integers are stored one decimal digit per node, most
significant digit first (``9 -> 9`` and ``1`` represent 99 and 1). Return a new
list representing their sum (``1 -> 0 -> 0``).

Solution
--------
Addition starts at the least significant digit, which is at the *end* of each
list, so recurse to the end and add on the way back, passing the carry up.
First pad the shorter list with leading zeros so that the digits line up. The
inputs are not modified. O(m + n) time and O(max(m, n)) stack/space, so very
long numbers can reach the recursion limit.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = ["add_numbers"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def _length(head: Node | None) -> int:
    length = 0
    while head is not None:
        length += 1
        head = head.next
    return length


def _pad_with_zeros(head: Node | None, count: int) -> Node | None:
    """Return a list with ``count`` leading zeros in front of ``head``."""
    for _ in range(count):
        head = Node(0, head)
    return head


def _add_same_length(a: Node | None, b: Node | None) -> tuple[int, Node | None]:
    """Add two equal-length digit lists; return ``(carry, result_head)``."""
    if a is None or b is None:
        return 0, None
    carry, rest = _add_same_length(a.next, b.next)
    total = a.data + b.data + carry
    return total // 10, Node(total % 10, rest)


def add_numbers(list1: Node | None, list2: Node | None) -> Node | None:
    """Add two digit lists (most significant digit first).

    Examples:
        >>> _values(add_numbers(_build([9, 9]), _build([1])))
        [1, 0, 0]
        >>> _values(add_numbers(_build([1, 2, 3]), _build([4, 5])))
        [1, 6, 8]
    """
    len1, len2 = _length(list1), _length(list2)
    if len1 < len2:
        list1 = _pad_with_zeros(list1, len2 - len1)
    else:
        list2 = _pad_with_zeros(list2, len1 - len2)
    carry, result = _add_same_length(list1, list2)
    if carry:
        result = Node(carry, result)
    return result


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
