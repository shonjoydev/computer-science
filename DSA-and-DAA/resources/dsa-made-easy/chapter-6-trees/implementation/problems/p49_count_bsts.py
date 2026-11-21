"""Number of BSTs with n nodes (Problems 49 and 71).

Problem
-------
How many structurally different binary search trees store the keys ``1..n``?
(Problem 71 is the same question.)

Answer
------
Each key can be the root; if key ``i`` is the root, keys ``1..i-1`` form the
left subtree and ``i+1..n`` the right one, so
``C(n) = sum(C(i - 1) * C(n - i))`` for ``i = 1..n``. These are the Catalan
numbers 1, 1, 2, 5, 14, 42, 132, ...; the closed form is
``C(n) = (2n)! / (n! (n + 1)!)``.

Solutions
---------
``count_bsts``
    Closed form with a binomial coefficient.
``count_bsts_dp``
    Bottom-up evaluation of the recurrence, O(n^2) time, O(n) space.
``generate_bsts``
    Builds every BST for keys ``lo..hi`` by trying each key as the root, which
    shows the recurrence at work and verifies the counts.
"""

from __future__ import annotations

from collections.abc import Iterator
from math import comb
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "count_bsts",
    "count_bsts_dp",
    "generate_bsts",
]


T = TypeVar("T")


class BinaryTreeNode(Generic[T]):
    """A binary tree node with ``data`` and optional ``left`` and ``right`` children."""

    __slots__ = ("data", "left", "right")

    def __init__(
        self,
        data: T,
        left: BinaryTreeNode[T] | None = None,
        right: BinaryTreeNode[T] | None = None,
    ) -> None:
        self.data = data
        self.left = left
        self.right = right


def count_bsts(n: int) -> int:
    """Return the number of BSTs on ``n`` distinct keys.

    Examples:
        >>> [count_bsts(n) for n in range(8)]
        [1, 1, 2, 5, 14, 42, 132, 429]
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    return comb(2 * n, n) // (n + 1)


def count_bsts_dp(n: int) -> int:
    """Return the same count from the recurrence ``C(k) = sum(C(i) * C(k - 1 - i))``.

    Examples:
        >>> [count_bsts_dp(n) for n in range(8)]
        [1, 1, 2, 5, 14, 42, 132, 429]
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    counts = [1] + [0] * n
    for size in range(1, n + 1):
        counts[size] = sum(counts[i] * counts[size - 1 - i] for i in range(size))
    return counts[n]


def generate_bsts(lo: int, hi: int) -> Iterator[BinaryTreeNode[int] | None]:
    """Yield every BST holding the keys ``lo..hi`` (inclusive); ``lo > hi`` gives the empty tree.

    Examples:
        >>> trees = list(generate_bsts(1, 3))
        >>> len(trees)
        5
        >>> sorted(tree.data for tree in trees)
        [1, 1, 2, 3, 3]
        >>> list(generate_bsts(1, 0))
        [None]
    """
    if lo > hi:
        yield None
        return
    for root_key in range(lo, hi + 1):
        for left in generate_bsts(lo, root_key - 1):
            for right in generate_bsts(root_key + 1, hi):
                yield BinaryTreeNode(root_key, left, right)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
