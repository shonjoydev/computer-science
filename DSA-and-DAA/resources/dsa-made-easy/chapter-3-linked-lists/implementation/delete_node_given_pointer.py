"""Delete a node given only a pointer to it.

Problem
-------
Given a reference to a node of a singly linked list, but not to the head or to
the previous node, delete that node from the list.

Solution
--------
Copy the next node's data into the given node and unlink the next node. This
works for every node except the tail, which has no successor to copy from; for
the tail the function reports failure. O(1) time and space. Note that the node
object itself survives (with new data), so other references to the node, or
to its successor, observe the change.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = ["delete_node"]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def delete_node(node: Node | None) -> bool:
    """Delete ``node`` from its list by overwriting it with its successor.

    Returns:
        ``True`` if the node was deleted; ``False`` if ``node`` is ``None`` or
        the tail node, which cannot be deleted this way.

    Examples:
        >>> chain = _build([1, 2, 3, 4])
        >>> delete_node(chain.next)
        True
        >>> _values(chain)
        [1, 3, 4]
        >>> delete_node(chain.next.next)  # the tail
        False
    """
    if node is None or node.next is None:
        return False
    node.data = node.next.data
    node.next = node.next.next
    return True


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
