"""Height bounds of a k-ary tree (Problems 37 and 38).

Problem
-------
In a k-ary tree every node has at most ``k`` children; the height of a single
node is 0.

* Problem 37: what is the *maximum* height with ``n`` nodes? For ``k = 4`` and
  ``n = 100``?
* Problem 38: what is the *minimum* height with ``n`` nodes?

Answers
-------
Maximum height
    Give every node a single child: a chain of ``n`` nodes has height
    ``n - 1`` (99 for ``n = 100``). If at least one node must have all ``k``
    children, one node fans out and the rest form a chain below it, so the
    height is ``n - k`` (96 for ``n = 100`` and ``k = 4``).
Minimum height
    Fill every level completely. A tree of height ``h`` holds at most
    ``(k**(h + 1) - 1) / (k - 1)`` nodes, so the smallest ``h`` that holds
    ``n`` nodes is ``ceil(log_k((k - 1) * n + 1)) - 1``. For ``k = 4`` this is
    ``ceil(log_4(3n + 1)) - 1`` (4 for ``n = 100``).

Solutions
---------
``max_height``, ``max_height_with_full_node``, ``max_nodes`` and ``min_height``
implement those formulas; ``min_height`` uses integers only (no floating-point
logarithm), in O(log n) time.
"""

from __future__ import annotations

__all__ = [
    "max_height",
    "max_height_with_full_node",
    "max_nodes",
    "min_height",
]


def max_height(n: int) -> int:
    """Return the largest possible height of a tree with ``n`` nodes (a chain).

    Examples:
        >>> max_height(100), max_height(1)
        (99, 0)
    """
    if n < 1:
        raise ValueError("a tree needs at least one node")
    return n - 1


def max_height_with_full_node(n: int, k: int) -> int:
    """Return the largest height when at least one node has exactly ``k`` children.

    Examples:
        >>> max_height_with_full_node(100, 4)
        96
        >>> max_height_with_full_node(5, 4)
        1
    """
    if k < 1 or n < k + 1:
        raise ValueError("a node with k children needs at least k + 1 nodes")
    return n - k


def max_nodes(height: int, k: int) -> int:
    """Return the number of nodes of a complete k-ary tree of the given height.

    Examples:
        >>> [max_nodes(h, 4) for h in range(4)]
        [1, 5, 21, 85]
        >>> [max_nodes(h, 2) for h in range(4)]
        [1, 3, 7, 15]
    """
    if height < 0 or k < 2:
        raise ValueError("height must be >= 0 and k >= 2")
    return (k ** (height + 1) - 1) // (k - 1)


def min_height(n: int, k: int) -> int:
    """Return the smallest possible height of a k-ary tree with ``n`` nodes.

    Examples:
        >>> min_height(100, 4), min_height(1, 4), min_height(5, 4), min_height(6, 4)
        (4, 0, 1, 2)
        >>> min_height(15, 2), min_height(16, 2)
        (3, 4)
    """
    if n < 1 or k < 2:
        raise ValueError("n must be >= 1 and k >= 2")
    height = 0
    while max_nodes(height, k) < n:
        height += 1
    return height


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
