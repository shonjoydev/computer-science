"""Find the middle of a linked list.

Problem
-------
Return the middle node of a singly linked list. For a list of ``n`` nodes the
middle is the node at 0-based index ``(n - 1) // 2``, so for an even length it
is the *first* of the two central nodes. An empty list has no middle (``None``).

Solutions
---------
``middle_brute_force``
    For each node count the nodes after it and stop where the counts before and
    after balance. O(n^2) time, O(1) space.
``middle_two_scans``
    Count the nodes, then walk to index ``(n - 1) // 2``. O(n) time, O(1) space.
``middle_hash``
    Store ``position -> node`` and look up the middle. O(n) time, O(n) space.
``middle_fast_slow``
    A fast pointer moving two nodes per step reaches the end exactly when the
    slow pointer is at the middle. One pass, O(n) time, O(1) space.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = ["middle_brute_force", "middle_fast_slow", "middle_hash", "middle_two_scans"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def middle_brute_force(head: Node | None) -> Node | None:
    """Find the middle node by counting the nodes after each node.

    Examples:
        >>> middle_brute_force(_build([1, 2, 3, 4])).data
        2
    """
    node = head
    before = 0  # nodes before ``node``
    while node is not None:
        after = 0
        probe = node.next
        while probe is not None:
            after += 1
            probe = probe.next
        if after in (before, before + 1):
            return node
        before += 1
        node = node.next
    return None


def middle_two_scans(head: Node | None) -> Node | None:
    """Find the middle node by measuring the length and walking to the middle.

    Examples:
        >>> middle_two_scans(_build([1, 2, 3, 4, 5])).data
        3
    """
    length = 0
    node = head
    while node is not None:
        length += 1
        node = node.next
    node = head
    for _ in range((length - 1) // 2):
        if node is None:
            return None
        node = node.next
    return node


def middle_hash(head: Node | None) -> Node | None:
    """Find the middle node with a ``position -> node`` hash table.

    Examples:
        >>> middle_hash(_build([1, 2, 3, 4])).data
        2
    """
    node_at: dict[int, Node] = {}
    position = 0
    node = head
    while node is not None:
        position += 1
        node_at[position] = node
        node = node.next
    if position == 0:
        return None
    return node_at[(position - 1) // 2 + 1]


def middle_fast_slow(head: Node | None) -> Node | None:
    """Find the middle node in one pass with a fast and a slow pointer.

    Examples:
        >>> middle_fast_slow(_build([1, 2, 3, 4])).data
        2
        >>> middle_fast_slow(None) is None
        True
    """
    if head is None:
        return None
    slow = fast = head
    while fast.next is not None and fast.next.next is not None:
        fast = fast.next.next
        slow_next = slow.next
        if slow_next is None:
            break
        slow = slow_next
    return slow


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
