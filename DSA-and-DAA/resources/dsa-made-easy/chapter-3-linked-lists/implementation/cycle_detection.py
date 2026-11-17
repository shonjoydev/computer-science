"""Detect, locate and measure a cycle in a linked list.

Problem
-------
A singly linked list either ends in ``None`` or, if a node's ``next`` points
back to an earlier node, ends in a cycle. Decide which, and for a cyclic list
find the node where the cycle starts and the length of the cycle.

Solutions
---------
``has_loop_brute_force``
    For every node, check whether its ``next`` is one of the nodes from the
    head up to itself. O(n^2) time, O(1) space.
``has_loop_hash``
    Remember visited nodes in a set. O(n) time, O(n) space.
``has_loop_floyd``
    Floyd's tortoise and hare: a slow and a fast pointer meet if and only if
    there is a cycle. O(n) time, O(1) space.
``find_loop_start``
    After the pointers meet, restart one at the head; advancing both one step
    at a time makes them meet at the first node of the cycle.
``find_loop_length``
    After the pointers meet, walk one pointer around the cycle and count steps.

Sorting the ``next`` pointers does not work: on a cyclic list the extraction
never terminates unless the length is already known.
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = [
    "find_loop_length",
    "find_loop_start",
    "has_loop_brute_force",
    "has_loop_floyd",
    "has_loop_hash",
]


class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Node | None = None) -> None:
        self.data = data
        self.next = next_node


def _meeting_node(head: Node | None) -> Node | None:
    """Return the node where Floyd's slow and fast pointers meet, or ``None``."""
    slow = fast = head
    while fast is not None and fast.next is not None and slow is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return slow
    return None


def has_loop_brute_force(head: Node | None) -> bool:
    """Check for a cycle by comparing every ``next`` with the nodes before it.

    Examples:
        >>> has_loop_brute_force(_build([1, 2, 3]))
        False
    """
    node = head
    position = 0  # index of ``node`` in the list
    while node is not None:
        probe = head
        for _ in range(position + 1):  # compare with head ... node only
            if probe is None:
                break
            if probe is node.next:
                return True
            probe = probe.next
        node = node.next
        position += 1
    return False


def has_loop_hash(head: Node | None) -> bool:
    """Check for a cycle by remembering visited nodes.

    Examples:
        >>> has_loop_hash(_build([1, 2, 3]))
        False
    """
    visited: set[int] = set()
    node = head
    while node is not None:
        if id(node) in visited:
            return True
        visited.add(id(node))
        node = node.next
    return False


def has_loop_floyd(head: Node | None) -> bool:
    """Check for a cycle with Floyd's cycle-finding algorithm.

    Examples:
        >>> chain = _build([1, 2, 3, 4])
        >>> has_loop_floyd(chain)
        False
        >>> chain.next.next.next.next = chain.next  # 4 -> 2 closes a cycle
        >>> has_loop_floyd(chain)
        True
    """
    return _meeting_node(head) is not None


def find_loop_start(head: Node | None) -> Node | None:
    """Return the first node of the cycle, or ``None`` if the list has no cycle.

    Examples:
        >>> chain = _build([1, 2, 3, 4])
        >>> chain.next.next.next.next = chain.next
        >>> find_loop_start(chain).data
        2
    """
    meeting = _meeting_node(head)
    if meeting is None:
        return None
    slow: Node | None = head
    while slow is not meeting and slow is not None and meeting is not None:
        slow = slow.next
        meeting = meeting.next
    return slow


def find_loop_length(head: Node | None) -> int:
    """Return the number of nodes in the cycle, or 0 if the list has no cycle.

    Examples:
        >>> chain = _build([1, 2, 3, 4])
        >>> chain.next.next.next.next = chain.next
        >>> find_loop_length(chain)
        3
        >>> find_loop_length(_build([1, 2]))
        0
    """
    meeting = _meeting_node(head)
    if meeting is None:
        return 0
    length = 1
    current = meeting.next
    while current is not None and current is not meeting:
        current = current.next
        length += 1
    return length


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
