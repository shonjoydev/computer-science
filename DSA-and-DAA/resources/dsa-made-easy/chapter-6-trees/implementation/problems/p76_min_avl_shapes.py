"""Number of shapes of a minimal AVL tree (Problem 76).

Problem
-------
How many different shapes can a minimal AVL tree of height ``h`` (Problem 75)
have? A single node has height 0.

Answer
------
A minimal tree of height ``h`` consists of a root with a minimal subtree of
height ``h - 1`` on one side and a minimal subtree of height ``h - 2`` on the
other, and the two sides can be exchanged::

    NS(h) = 2 * NS(h - 1) * NS(h - 2),   NS(0) = 1,   NS(1) = 2

(``NS(-1) = 1`` for the empty tree, which makes the recurrence valid from
``h = 1``). The values for ``h = 0..6`` are 1, 2, 4, 16, 128, 4096, 1048576.

Solutions
---------
``count_min_avl_shapes``
    Evaluates the recurrence. O(h) big-integer multiplications.
``enumerate_min_avl_shapes``
    Generates every shape as nested ``(left, right)`` tuples, which confirms the
    count for small ``h``.
"""

from __future__ import annotations

from collections.abc import Iterator

__all__ = [
    "count_min_avl_shapes",
    "enumerate_min_avl_shapes",
]


def count_min_avl_shapes(h: int) -> int:
    """Return the number of shapes of a minimal AVL tree of height ``h``.

    Examples:
        >>> [count_min_avl_shapes(h) for h in range(7)]
        [1, 2, 4, 16, 128, 4096, 1048576]
        >>> count_min_avl_shapes(-1)
        1
    """
    if h < -1:
        raise ValueError("height must be at least -1")
    if h <= 0:
        return 1
    two_back, one_back = 1, 1  # NS(h - 2), NS(h - 1) starting from NS(-1), NS(0)
    for _ in range(h):
        two_back, one_back = one_back, 2 * one_back * two_back
    return one_back


def enumerate_min_avl_shapes(h: int) -> Iterator[tuple | None]:
    """Yield every shape of a minimal AVL tree of height ``h`` as nested tuples.

    Examples:
        >>> list(enumerate_min_avl_shapes(-1))
        [None]
        >>> list(enumerate_min_avl_shapes(1))
        [((None, None), None), (None, (None, None))]
        >>> [len(list(enumerate_min_avl_shapes(h))) for h in range(5)]
        [1, 2, 4, 16, 128]
    """
    if h < 0:
        yield None
        return
    if h == 0:
        yield (None, None)
        return
    for tall in enumerate_min_avl_shapes(h - 1):
        for short in enumerate_min_avl_shapes(h - 2):
            yield (tall, short)
            yield (short, tall)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
