"""Minimum and maximum number of elements in a heap of height h (Problem 1).

Problem
-------
A heap is a complete binary tree. What are the minimum and the maximum number of
elements in a heap of height ``h``? The root is at height 0, so a single node has
height 0.

Solution
--------
``heap_element_bounds``
    The maximum is reached when every level up to ``h`` is full:
    ``1 + 2 + ... + 2**h = 2**(h + 1) - 1``. The minimum is reached when the
    last level holds a single node and all levels above it are full:
    ``(2**h - 1) + 1 = 2**h``. O(1).
"""

from __future__ import annotations

__all__ = [
    "heap_element_bounds",
]


def heap_element_bounds(h: int) -> tuple[int, int]:
    """Return ``(minimum, maximum)`` number of elements in a heap of height ``h``.

    Raises:
        ValueError: If ``h`` is negative.

    Examples:
        >>> heap_element_bounds(0), heap_element_bounds(3)
        ((1, 1), (8, 15))
    """
    if h < 0:
        raise ValueError("height must be non-negative")
    return 2**h, 2 ** (h + 1) - 1


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
