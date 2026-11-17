"""Visit a linked list from the end.

Problem
-------
Produce the values of a singly linked list from the last node to the first,
without modifying the list.

Solution
--------
Recurse to the end of the list and record each value as the recursion
unwinds, which visits the nodes in reverse order. O(n) time and O(n) stack, so
lists longer than roughly ``sys.getrecursionlimit()`` raise ``RecursionError``.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = ["values_from_end"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def _collect_from_end(node: Node | None, out: list[int]) -> None:
    if node is None:
        return
    _collect_from_end(node.next, out)
    out.append(node.data)


def values_from_end(head: Node | None) -> list[int]:
    """Return the list's values in reverse order using recursion.

    Examples:
        >>> values_from_end(_build([1, 2, 3]))
        [3, 2, 1]
        >>> values_from_end(None)
        []
    """
    out: list[int] = []
    _collect_from_end(head, out)
    return out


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
