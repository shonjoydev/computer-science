"""Maximum depth of the integer 9 in a complete min-heap (Problem 35).

Problem
-------
A complete binary min-heap contains the integers ``1..1023``. What is the largest
depth (root = depth 0) at which the integer 9 can occur?

Answer
------
**8.** All ancestors of a node are smaller than it, and only 8 integers (1..8) are
smaller than 9, so 9 has at most 8 ancestors: depth ``<= 8``. Placing 1..8 along the
leftmost path and 9 below them reaches depth 8, which fits because the tree has
height 9. In general the greatest depth of ``k`` in a min-heap of ``1..n`` is
``min(k - 1, floor(log2 n))``.

Solution
--------
``max_depth_in_min_heap`` evaluates that formula; ``heap_height`` gives
``floor(log2 n)``. O(1).
"""

from __future__ import annotations

__all__ = [
    "heap_height",
    "max_depth_in_min_heap",
]


def heap_height(n: int) -> int:
    """Return the height of a heap with ``n`` elements (-1 for an empty heap).

    Raises:
        ValueError: If ``n`` is negative.

    Examples:
        >>> [heap_height(n) for n in (0, 1, 2, 3, 4, 7, 8)]
        [-1, 0, 1, 1, 2, 2, 3]
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    return n.bit_length() - 1


def max_depth_in_min_heap(value: int, n: int) -> int:
    """Return the greatest depth at which ``value`` can occur in a min-heap of ``1..n``.

    Raises:
        ValueError: If ``value`` is not in ``1..n``.

    Examples:
        >>> max_depth_in_min_heap(9, 1023)
        8
        >>> max_depth_in_min_heap(7, 7)  # limited by the height of the tree
        2
    """
    if not 1 <= value <= n:
        raise ValueError("value must be between 1 and n")
    return min(value - 1, heap_height(n))


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
