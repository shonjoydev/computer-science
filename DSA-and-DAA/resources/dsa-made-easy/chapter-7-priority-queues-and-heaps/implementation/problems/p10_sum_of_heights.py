"""Sum of the heights of all nodes of a complete binary tree (Problem 10).

Problem
-------
Show that the sum of the heights of all nodes of a complete binary tree is O(n);
this is why building a heap bottom-up takes linear time.

Solution
--------
In a perfect tree of height ``h`` (``n = 2**(h + 1) - 1`` nodes) there are ``2**i``
nodes on level ``i`` and each has height ``h - i``::

    S = sum(2**i * (h - i) for i in 0..h) = 2**(h + 1) - 1 - (h + 1) = n - h - 1

For *any* heap size ``n`` the sum equals ``n`` minus the number of 1 bits of
``n``, which is always below ``n``.

``sum_of_node_heights``
    The perfect-tree closed form. O(1).
``sum_of_heights``
    The general formula ``n - popcount(n)``. O(1).
``sum_of_heights_by_definition``
    Adds up the node heights of the array-form heap directly, to verify the
    formulas. O(n).
"""

from __future__ import annotations

__all__ = [
    "sum_of_heights",
    "sum_of_heights_by_definition",
    "sum_of_node_heights",
]


def sum_of_node_heights(h: int) -> int:
    """Return the sum of node heights of a perfect binary tree of height ``h``.

    Raises:
        ValueError: If ``h`` is negative.

    Examples:
        >>> sum_of_node_heights(2)  # heights 2 + 1 + 1 + 0 + 0 + 0 + 0
        4
    """
    if h < 0:
        raise ValueError("height must be non-negative")
    n: int = 2 ** (h + 1) - 1
    return n - h - 1


def sum_of_heights(n: int) -> int:
    """Return the sum of node heights of a complete binary tree with ``n`` nodes.

    Raises:
        ValueError: If ``n`` is negative.

    Examples:
        >>> [sum_of_heights(n) for n in range(1, 9)]
        [0, 1, 1, 3, 3, 4, 4, 7]
        >>> sum_of_heights(7) == sum_of_node_heights(2)
        True
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    return n - n.bit_count()


def sum_of_heights_by_definition(n: int) -> int:
    """Return the same sum by computing every node's height from its children.

    Examples:
        >>> [sum_of_heights_by_definition(n) for n in range(1, 9)]
        [0, 1, 1, 3, 3, 4, 4, 7]
        >>> sum_of_heights_by_definition(0)
        0
    """
    heights = [0] * n
    for i in range(n - 1, -1, -1):  # children have larger indices than their parent
        left, right = 2 * i + 1, 2 * i + 2
        best = -1
        if left < n:
            best = max(best, heights[left])
        if right < n:
            best = max(best, heights[right])
        heights[i] = best + 1
    return sum(heights)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
