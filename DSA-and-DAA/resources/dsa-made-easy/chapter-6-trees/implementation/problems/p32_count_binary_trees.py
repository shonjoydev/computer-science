"""Number of different binary trees with n nodes (Problem 32).

Problem
-------
How many structurally different binary trees can be built with ``n`` nodes?

Answer
------
The Catalan number ``C(n) = (2n)! / (n! * (n + 1)!)``: any of the ``n`` nodes
can be the root, leaving ``i`` nodes for the left subtree and ``n - 1 - i`` for
the right one, so ``C(n) = sum(C(i) * C(n - 1 - i))``. The values are
1, 1, 2, 5, 14, 42, 132, ... for ``n = 0, 1, 2, ...``.

(The expression ``2**n - n`` sometimes quoted for this problem agrees with the
Catalan numbers up to ``n = 3`` only; at ``n = 4`` it gives 12 instead of 14.)

Solutions
---------
``count_binary_trees``
    Closed form with a binomial coefficient. O(n) big-integer operations.
``count_binary_trees_dp``
    Bottom-up evaluation of the recurrence. O(n^2) time, O(n) space.
``enumerate_binary_trees``
    Generates every shape as nested ``(left, right)`` tuples, which makes the
    count tangible and lets the other two be verified.
"""

from __future__ import annotations

from collections.abc import Iterator
from math import comb

__all__ = [
    "count_binary_trees",
    "count_binary_trees_dp",
    "enumerate_binary_trees",
]


Shape = tuple  # nested (left, right) pairs; ``None`` is the empty tree


def count_binary_trees(n: int) -> int:
    """Return the number of binary tree shapes with ``n`` nodes (Catalan number).

    Examples:
        >>> [count_binary_trees(n) for n in range(8)]
        [1, 1, 2, 5, 14, 42, 132, 429]
        >>> count_binary_trees(3), 2**3 - 3, count_binary_trees(4), 2**4 - 4
        (5, 5, 14, 12)
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    return comb(2 * n, n) // (n + 1)


def count_binary_trees_dp(n: int) -> int:
    """Return the same count by evaluating ``C(k) = sum(C(i) * C(k - 1 - i))``.

    Examples:
        >>> [count_binary_trees_dp(n) for n in range(8)]
        [1, 1, 2, 5, 14, 42, 132, 429]
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    counts = [1] + [0] * n
    for size in range(1, n + 1):
        counts[size] = sum(counts[i] * counts[size - 1 - i] for i in range(size))
    return counts[n]


def enumerate_binary_trees(n: int) -> Iterator[Shape | None]:
    """Yield every binary tree shape with ``n`` nodes as nested ``(left, right)`` tuples.

    Examples:
        >>> list(enumerate_binary_trees(0))
        [None]
        >>> list(enumerate_binary_trees(2))
        [(None, (None, None)), ((None, None), None)]
        >>> len(list(enumerate_binary_trees(3)))
        5
    """
    if n == 0:
        yield None
        return
    for left_size in range(n):
        for left in enumerate_binary_trees(left_size):
            for right in enumerate_binary_trees(n - 1 - left_size):
                yield (left, right)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
