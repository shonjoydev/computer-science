"""Find the n-th node from the end of a linked list.

Problem
-------
Given the head of a singly linked list and an integer ``n``, return the n-th
node counting from the end (``n == 1`` is the last node). Return ``None`` when
``n`` is not positive or exceeds the length of the list.

Solutions
---------
``nth_from_end_brute_force``
    For each node, count the nodes after it. O(n^2) time, O(1) space.
``nth_from_end_hash``
    Store ``position -> node`` in a hash table, then look up position
    ``length - n + 1``. O(n) time, O(n) space.
``nth_from_end_two_scans``
    Scan once for the length, then scan ``length - n`` steps. O(n) time,
    O(1) space.
``nth_from_end_two_pointers``
    Move a lead pointer ``n - 1`` nodes ahead, then advance both pointers
    until the lead reaches the last node. One pass, O(n) time, O(1) space.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = [
    "nth_from_end_brute_force",
    "nth_from_end_hash",
    "nth_from_end_two_pointers",
    "nth_from_end_two_scans",
]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def _list_length(head: Node | None) -> int:
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next
    return length


def _advance(node: Node | None, steps: int) -> Node | None:
    for _ in range(steps):
        if node is None:
            return None
        node = node.next
    return node


def nth_from_end_brute_force(head: Node | None, n: int) -> Node | None:
    """Find the n-th node from the end by counting the nodes after each node.

    Examples:
        >>> nth_from_end_brute_force(_build([1, 2, 3, 4]), 2).data
        3
        >>> nth_from_end_brute_force(_build([1, 2]), 3) is None
        True
    """
    if n <= 0:
        return None
    candidate = head
    while candidate is not None:
        count = 0
        current = candidate.next
        while current is not None and count < n:  # stop early once count cannot match
            count += 1
            current = current.next
        if count == n - 1 and current is None:  # exactly n - 1 nodes follow
            return candidate
        candidate = candidate.next
    return None


def nth_from_end_hash(head: Node | None, n: int) -> Node | None:
    """Find the n-th node from the end using a ``position -> node`` hash table.

    Examples:
        >>> nth_from_end_hash(_build([1, 2, 3, 4]), 1).data
        4
    """
    if n <= 0:
        return None
    node_at: dict[int, Node] = {}
    position = 0
    current = head
    while current is not None:
        position += 1
        node_at[position] = current
        current = current.next
    if n > position:
        return None
    return node_at[position - n + 1]


def nth_from_end_two_scans(head: Node | None, n: int) -> Node | None:
    """Find the n-th node from the end with one scan for the length and one to the node.

    Examples:
        >>> nth_from_end_two_scans(_build([1, 2, 3, 4]), 4).data
        1
    """
    if n <= 0:
        return None
    length = _list_length(head)
    if n > length:
        return None
    return _advance(head, length - n)


def nth_from_end_two_pointers(head: Node | None, n: int) -> Node | None:
    """Find the n-th node from the end in a single pass with two pointers.

    Examples:
        >>> nth_from_end_two_pointers(_build([1, 2, 3, 4]), 3).data
        2
        >>> nth_from_end_two_pointers(None, 1) is None
        True
    """
    if n <= 0:
        return None
    lead = _advance(head, n - 1)  # lead is n - 1 nodes ahead of trail
    if lead is None:
        return None
    trail = head
    while lead.next is not None and trail is not None:
        trail = trail.next
        lead = lead.next
    return trail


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
