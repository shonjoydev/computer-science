"""Reverse a singly linked list, in pairs, and in blocks of K.

Problems
--------
1. Reverse a singly linked list.
2. Reverse the list in pairs (swap each two adjacent nodes).
3. For a given ``k``, reverse each consecutive block of ``k`` nodes; a final
   block with fewer than ``k`` nodes is left as it is.

All functions relink the existing nodes and return the new head.

Solutions
---------
``reverse_iterative`` / ``reverse_recursive``
    Problem 1. O(n) time; the iterative version uses O(1) space and the
    recursive one O(n) stack.
``reverse_pairs_recursive`` / ``reverse_pairs_iterative``
    Problem 2. O(n) time; O(n) stack versus O(1) space.
``reverse_in_k_groups``
    Problem 3 (pairs are the case ``k = 2``). Reverses one block at a time and
    links it to the previous block. O(n) time, O(1) space.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = [
    "reverse_in_k_groups",
    "reverse_iterative",
    "reverse_pairs_iterative",
    "reverse_pairs_recursive",
    "reverse_recursive",
]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def reverse_iterative(head: Node | None) -> Node | None:
    """Reverse the list iteratively by flipping each ``next`` pointer.

    Examples:
        >>> _values(reverse_iterative(_build([1, 2, 3])))
        [3, 2, 1]
        >>> reverse_iterative(None) is None
        True
    """
    previous: Node | None = None
    while head is not None:
        following = head.next
        head.next = previous
        previous = head
        head = following
    return previous


def reverse_recursive(head: Node | None) -> Node | None:
    """Reverse the list recursively (recursion depth equals the length).

    Examples:
        >>> _values(reverse_recursive(_build([1, 2, 3])))
        [3, 2, 1]
    """
    if head is None or head.next is None:
        return head
    second = head.next
    head.next = None
    reversed_rest = reverse_recursive(second)
    second.next = head
    return reversed_rest


def reverse_pairs_recursive(head: Node | None) -> Node | None:
    """Swap every two adjacent nodes recursively.

    Examples:
        >>> _values(reverse_pairs_recursive(_build([1, 2, 3, 4, 5])))
        [2, 1, 4, 3, 5]
    """
    if head is None or head.next is None:
        return head
    second = head.next
    head.next = reverse_pairs_recursive(second.next)
    second.next = head
    return second


def reverse_pairs_iterative(head: Node | None) -> Node | None:
    """Swap every two adjacent nodes iteratively.

    Examples:
        >>> _values(reverse_pairs_iterative(_build([1, 2, 3, 4])))
        [2, 1, 4, 3]
    """
    dummy = Node(0, head)
    previous = dummy
    while True:
        first = previous.next
        if first is None or first.next is None:
            break
        second = first.next
        first.next = second.next
        second.next = first
        previous.next = second
        previous = first
    return dummy.next


def reverse_in_k_groups(head: Node | None, k: int) -> Node | None:
    """Reverse each consecutive block of ``k`` nodes.

    A trailing block shorter than ``k`` is left unchanged, and ``k <= 1``
    returns the list as it is.

    Examples:
        >>> _values(reverse_in_k_groups(_build([1, 2, 3, 4, 5, 6, 7]), 3))
        [3, 2, 1, 6, 5, 4, 7]
    """
    if k <= 1:
        return head
    dummy = Node(0, head)
    group_previous = dummy
    while True:
        # Make sure k nodes remain; ``after`` is the node following the block.
        block_head = group_previous.next
        after = block_head
        for _ in range(k):
            if after is None:
                return dummy.next
            after = after.next
        # Reverse the block, pointing its first node at ``after``.
        previous = after
        current = block_head
        for _ in range(k):
            assert current is not None  # k nodes were verified above
            following = current.next
            current.next = previous
            previous = current
            current = following
        group_previous.next = previous
        assert block_head is not None
        group_previous = block_head  # the old first node is now the block's tail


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
