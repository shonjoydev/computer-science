"""Find the merging point of two intersecting singly linked lists.

Problem
-------
Two singly linked lists may merge into one shared tail. Return the first node
that belongs to both lists (the *merge node*, compared by identity, not by
value), or ``None`` if the lists do not intersect. ``m`` and ``n`` are the
list lengths.

Solutions
---------
``intersection_brute_force``
    Compare every node of the first list with every node of the second.
    O(mn) time, O(1) space.
``intersection_hash``
    Put the first list's nodes in a set, then find the first node of the
    second list that is in it. O(m + n) time, O(m) space.
``intersection_stack``
    Push both lists on stacks and pop while the tops are identical; the last
    identical pair is the merge node. O(m + n) time, O(m + n) space.
``intersection_array``
    Collect all nodes in one array and find the first repeated one by linear
    search. O((m + n)^2) time, O(m + n) space.
``intersection_sort_search``
    Sort the first list's node identities and binary search each node of the
    second list. O(m log m + n log m) time, O(m) space.
``intersection_length_difference``
    Advance the pointer of the longer list by the length difference, then walk
    both lists together. O(m + n) time, O(1) space; the best solution.
"""

from __future__ import annotations

from bisect import bisect_left
from collections.abc import Iterable

__all__ = [
    "intersection_array",
    "intersection_brute_force",
    "intersection_hash",
    "intersection_length_difference",
    "intersection_sort_search",
    "intersection_stack",
]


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


def intersection_brute_force(list1: Node | None, list2: Node | None) -> Node | None:
    """Return the merge node by comparing every pair of nodes.

    Examples:
        >>> shared = _build([8, 9])
        >>> a, b = _build([1, 2]), _build([5])
        >>> a.next.next, b.next = shared, shared
        >>> intersection_brute_force(a, b) is shared
        True
    """
    first = list1
    while first is not None:
        second = list2
        while second is not None:
            if first is second:
                return first
            second = second.next
        first = first.next
    return None


def intersection_hash(list1: Node | None, list2: Node | None) -> Node | None:
    """Return the merge node using a set of the first list's nodes.

    Examples:
        >>> intersection_hash(_build([1]), _build([1])) is None
        True
    """
    seen: set[int] = set()
    node = list1
    while node is not None:
        seen.add(id(node))
        node = node.next
    node = list2
    while node is not None:
        if id(node) in seen:
            return node
        node = node.next
    return None


def intersection_stack(list1: Node | None, list2: Node | None) -> Node | None:
    """Return the merge node by popping both lists' nodes from stacks."""
    stack1: list[Node] = []
    stack2: list[Node] = []
    node = list1
    while node is not None:
        stack1.append(node)
        node = node.next
    node = list2
    while node is not None:
        stack2.append(node)
        node = node.next
    merge: Node | None = None
    while stack1 and stack2:
        top1, top2 = stack1.pop(), stack2.pop()
        if top1 is not top2:
            break
        merge = top1  # the last identical pair is the first shared node
    return merge


def intersection_array(list1: Node | None, list2: Node | None) -> Node | None:
    """Return the merge node by finding the first repeated node in an array."""
    nodes: list[Node] = []
    for head in (list1, list2):
        node = head
        while node is not None:
            nodes.append(node)
            node = node.next
    seen: list[Node] = []
    for node in nodes:
        if any(node is other for other in seen):
            return node
        seen.append(node)
    return None


def intersection_sort_search(list1: Node | None, list2: Node | None) -> Node | None:
    """Return the merge node by binary searching sorted node identities."""
    addresses: list[int] = []
    node = list1
    while node is not None:
        addresses.append(id(node))
        node = node.next
    addresses.sort()
    node = list2
    while node is not None:
        index = bisect_left(addresses, id(node))
        if index < len(addresses) and addresses[index] == id(node):
            return node
        node = node.next
    return None


def intersection_length_difference(list1: Node | None, list2: Node | None) -> Node | None:
    """Return the merge node by aligning the lists using their length difference.

    Examples:
        >>> shared = _build([8, 9])
        >>> a, b = _build([1, 2, 3]), _build([5])
        >>> a.next.next.next, b.next = shared, shared
        >>> intersection_length_difference(a, b).data
        8
    """
    length1, length2 = _length(list1), _length(list2)
    longer, shorter = (list1, list2) if length1 >= length2 else (list2, list1)
    for _ in range(abs(length1 - length2)):
        if longer is None:
            return None
        longer = longer.next
    while longer is not None and shorter is not None:
        if longer is shorter:
            return longer
        longer = longer.next
        shorter = shorter.next
    return None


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
