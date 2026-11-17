"""Merge two linked lists.

Problems
--------
1. Merge two sorted lists into one sorted list.
2. Merge two lists alternately, taking one node from each in turn; once one
   list runs out the rest of the other is appended.
3. Build a new list of the elements common to two sorted lists.

Solutions
---------
``merge_sorted_recursive`` / ``merge_sorted_iterative``
    Problem 1. Compare the two heads and relink the smaller one. O(m + n) time;
    the recursive version also uses O(m + n) stack, the iterative one O(1)
    extra space. Stable: on ties the first list's node comes first. The input
    nodes are reused.
``alternate_merge``
    Problem 2. Relinks the existing nodes. O(m + n) time, O(1) space.
``common_elements``
    Problem 3. Advance the pointer of the list with the smaller head, and copy
    the value when both match. O(m + n) time; the result has new nodes.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = [
    "alternate_merge",
    "common_elements",
    "merge_sorted_iterative",
    "merge_sorted_recursive",
]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def merge_sorted_recursive(a: Node | None, b: Node | None) -> Node | None:
    """Merge two sorted lists recursively.

    Examples:
        >>> _values(merge_sorted_recursive(_build([1, 4, 6]), _build([2, 3, 7])))
        [1, 2, 3, 4, 6, 7]
    """
    if a is None:
        return b
    if b is None:
        return a
    if a.data <= b.data:
        a.next = merge_sorted_recursive(a.next, b)
        return a
    b.next = merge_sorted_recursive(a, b.next)
    return b


def merge_sorted_iterative(a: Node | None, b: Node | None) -> Node | None:
    """Merge two sorted lists iteratively.

    Examples:
        >>> _values(merge_sorted_iterative(_build([1, 4, 6]), _build([2, 3, 7])))
        [1, 2, 3, 4, 6, 7]
    """
    dummy = Node(0)
    tail = dummy
    while a is not None and b is not None:
        if a.data <= b.data:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a if a is not None else b
    return dummy.next


def alternate_merge(list1: Node | None, list2: Node | None) -> Node | None:
    """Merge two lists by alternating nodes; the result is not necessarily sorted.

    Examples:
        >>> _values(alternate_merge(_build([1, 3, 5, 7]), _build([2, 4])))
        [1, 2, 3, 4, 5, 7]
    """
    dummy = Node(0)
    tail = dummy
    while list1 is not None and list2 is not None:
        tail.next, list1 = list1, list1.next
        tail = tail.next
        tail.next, list2 = list2, list2.next
        tail = tail.next
    tail.next = list1 if list1 is not None else list2
    return dummy.next


def common_elements(list1: Node | None, list2: Node | None) -> Node | None:
    """Return a new list of the elements common to two sorted lists.

    Examples:
        >>> _values(common_elements(_build([1, 2, 4, 6]), _build([2, 3, 4, 7])))
        [2, 4]
    """
    dummy = Node(0)
    tail = dummy
    while list1 is not None and list2 is not None:
        if list1.data == list2.data:
            tail.next = Node(list1.data)
            tail = tail.next
            list1, list2 = list1.next, list2.next
        elif list1.data > list2.data:
            list2 = list2.next
        else:
            list1 = list1.next
    return dummy.next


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
