"""Find nodes at computed positions in a linked list.

Problems
--------
Each problem finds one node in a single pass without knowing the length ``n``
in advance. Positions are 1-based.

1. Modular node from the beginning: the last node whose position ``i``
   satisfies ``i % k == 0`` (``None`` if the list has fewer than ``k`` nodes).
2. Modular node from the end: the first node from the end whose distance
   ``j`` from the end satisfies ``j % k == 0``, which is the ``k``-th node from
   the end (``None`` if the list has fewer than ``k`` nodes).
3. Fractional node: the ``ceil(n / k)``-th node.
4. Square-root node: the ``ceil(sqrt(n))``-th node.

Solutions
---------
All four run in O(n) time and O(1) space. The fractional and square-root nodes
use a second pointer that advances only at selected positions (every ``k``-th
node, and positions ``1, 2, 5, 10, 17, ...`` = ``m^2 + 1``, respectively).
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = ["fractional_node", "modular_node_from_begin", "modular_node_from_end", "sqrt_node"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def modular_node_from_begin(head: Node | None, k: int) -> Node | None:
    """Return the last node whose 1-based position is a multiple of ``k``.

    Examples:
        >>> modular_node_from_begin(_build(range(1, 11)), 3).data
        9
    """
    if k <= 0:
        return None
    result: Node | None = None
    position = 0
    while head is not None:
        position += 1
        if position % k == 0:
            result = head
        head = head.next
    return result


def modular_node_from_end(head: Node | None, k: int) -> Node | None:
    """Return the ``k``-th node from the end.

    Examples:
        >>> modular_node_from_end(_build(range(1, 11)), 3).data
        8
    """
    if k <= 0:
        return None
    lead = head
    for _ in range(k):  # afterwards the lead is k nodes ahead of the trail
        if lead is None:
            return None
        lead = lead.next
    trail = head
    while lead is not None and trail is not None:
        lead = lead.next
        trail = trail.next
    return trail


def fractional_node(head: Node | None, k: int) -> Node | None:
    """Return the ``ceil(n / k)``-th node.

    Examples:
        >>> fractional_node(_build(range(1, 11)), 3).data
        4
    """
    if k <= 0:
        return None
    result: Node | None = None
    index = 0
    while head is not None:
        if index % k == 0:
            result = head if result is None else result.next
        index += 1
        head = head.next
    return result


def sqrt_node(head: Node | None) -> Node | None:
    """Return the ``ceil(sqrt(n))``-th node.

    Examples:
        >>> sqrt_node(_build(range(1, 10))).data
        3
        >>> sqrt_node(_build(range(1, 11))).data
        4
    """
    result: Node | None = None
    position = 0
    steps = 0  # the result advances at positions steps**2 + 1
    while head is not None:
        position += 1
        if position == steps * steps + 1:
            result = head if result is None else result.next
            steps += 1
        head = head.next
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
