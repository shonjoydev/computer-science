"""Height of a heap with n elements (Problem 6).

Problem
-------
What is the height of a heap (a complete binary tree) with ``n`` elements? The
root is at height 0.

Solution
--------
A heap of height ``h`` has between ``2**h`` and ``2**(h + 1) - 1`` elements, so
``2**h <= n < 2**(h + 1)`` and therefore ``h = floor(log2(n))``.
``heap_height`` computes it with ``int.bit_length``, which is exact for every
``n`` (floating-point ``log2`` is not). O(1).
"""

from __future__ import annotations

__all__ = [
    "heap_height",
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


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
