"""Split a circular list in two, and the Josephus circle.

Problems
--------
1. Split a circular linked list into two equal halves, each of which is itself
   circular. For an odd length the first half gets the extra node.
2. Josephus circle: ``n`` people stand in a circle and every ``m``-th person is
   eliminated, counting on from the elimination point, until one remains. Find
   the survivor's position (people are numbered from 1).

Solutions
---------
``split_circular_list``
    A slow pointer advancing one node and a fast pointer advancing two reach
    the middle and the end together. Relinking two ``next`` pointers produces
    the two circles. O(n) time, O(1) space.
``josephus_survivor``
    Simulates the elimination on a circular list. O(n * m) time, O(n) space.
"""

from __future__ import annotations

__all__ = ["CLLNode", "josephus_survivor", "split_circular_list"]


class CLLNode:
    """A circular linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: CLLNode | None = None) -> None:
        self.data = data
        self.next = next_node


def split_circular_list(
    head: CLLNode | None,
) -> tuple[CLLNode | None, CLLNode | None]:
    """Split a circular list into two circular halves.

    Args:
        head: Any node of a circular list, or ``None``.

    Returns:
        ``(first_half_head, second_half_head)``. The second half is ``None``
        when the list has fewer than two nodes.

    Examples:
        >>> nodes = [CLLNode(i) for i in range(1, 6)]
        >>> for a, b in zip(nodes, nodes[1:] + nodes[:1]):
        ...     a.next = b
        >>> first, second = split_circular_list(nodes[0])
        >>> _ring_values(first), _ring_values(second)
        ([1, 2, 3], [4, 5])
    """
    if head is None or head.next is None:
        return head, None
    slow = fast = head
    while fast.next is not head and fast.next is not None and fast.next.next is not head:
        assert slow.next is not None and fast.next.next is not None  # circular: never None
        fast = fast.next.next
        slow = slow.next
    if fast.next is not None and fast.next.next is head:
        fast = fast.next  # even length: the fast pointer finishes on the last node
    second_head = slow.next
    if second_head is head:  # single node
        return head, None
    fast.next = second_head  # close the second half
    slow.next = head  # close the first half
    return head, second_head


def josephus_survivor(n: int, m: int) -> int:
    """Return the survivor's position in a Josephus circle of ``n`` people.

    Args:
        n: Number of people; must be positive.
        m: Every ``m``-th person is eliminated; must be positive.

    Raises:
        ValueError: If ``n`` or ``m`` is not positive.

    Examples:
        >>> josephus_survivor(5, 2)
        3
        >>> josephus_survivor(7, 3)
        4
        >>> josephus_survivor(4, 1)
        4
    """
    if n <= 0 or m <= 0:
        raise ValueError("n and m must be positive")
    head = CLLNode(1)  # build the circle 1 -> 2 -> ... -> n -> 1
    tail = head
    for person in range(2, n + 1):
        tail.next = CLLNode(person)
        tail = tail.next
    tail.next = head
    before: CLLNode = tail  # the node just before the person where counting starts
    while before.next is not before:
        for _ in range(m - 1):
            assert before.next is not None
            before = before.next
        victim = before.next
        assert victim is not None
        before.next = victim.next  # eliminate the m-th person
    return before.data


def _ring_values(head: CLLNode | None) -> list[int]:
    """Collect the values of one lap of a circular list (used by the doctests)."""
    out: list[int] = []
    node = head
    while node is not None:
        out.append(node.data)
        node = node.next
        if node is head:
            break
    return out


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
