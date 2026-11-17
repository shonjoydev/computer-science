"""Check whether a linked list is a palindrome.

Problem
-------
Decide whether the values of a singly linked list read the same forwards and
backwards, when moving backwards through the list is not possible.

Solution
--------
Find the middle with a fast and a slow pointer, reverse the second half,
compare it with the first half, then reverse the second half again to restore
the original list. O(n) time, O(1) space; the list is left unchanged.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = ["is_palindrome"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def _reverse(head: Node | None) -> Node | None:
    previous: Node | None = None
    while head is not None:
        following = head.next
        head.next = previous
        previous = head
        head = following
    return previous


def is_palindrome(head: Node | None) -> bool:
    """Return ``True`` if the list is a palindrome; the list is restored afterwards.

    Examples:
        >>> chain = _build([1, 2, 3, 2, 1])
        >>> is_palindrome(chain), _values(chain)
        (True, [1, 2, 3, 2, 1])
        >>> is_palindrome(_build([1, 2, 3, 4]))
        False
        >>> is_palindrome(None)
        True
    """
    if head is None or head.next is None:
        return True
    slow = fast = head
    while fast.next is not None and fast.next.next is not None:
        fast = fast.next.next
        assert slow.next is not None  # the slow pointer trails the fast one
        slow = slow.next
    second_half = _reverse(slow.next)
    slow.next = None
    result = True
    first: Node | None = head
    second = second_half
    while first is not None and second is not None:
        if first.data != second.data:
            result = False
            break
        first, second = first.next, second.next
    slow.next = _reverse(second_half)  # restore the original list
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
