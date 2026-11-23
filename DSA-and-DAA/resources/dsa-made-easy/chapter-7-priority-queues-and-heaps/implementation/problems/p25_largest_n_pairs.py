"""The n largest pair sums of two arrays (Problem 25).

Problem
-------
Given arrays ``A`` and ``B`` of ``n`` numbers each, return the ``n`` largest values
of ``A[i] + B[j]`` over all ``n * n`` pairs, in descending order.

Solution
--------
``largest_n_pairs``
    Sort both arrays in descending order; the largest sum is ``A[0] + B[0]``, and
    the next candidates after pair ``(i, j)`` are ``(i + 1, j)`` and ``(i, j + 1)``.
    A max-heap of candidate sums yields the sums in order; a ``seen`` set stops a
    pair being added twice. Sorting is O(n log n) and the ``n`` heap rounds are
    O(n log n), so O(n log n) overall (instead of O(n^2) for all pairs).
    Different lengths raise ``ValueError``.
"""

from __future__ import annotations

import heapq
from collections.abc import Sequence

__all__ = [
    "largest_n_pairs",
]


def largest_n_pairs(a: Sequence[float], b: Sequence[float]) -> list[float]:
    """Return the ``n`` largest sums ``a[i] + b[j]``, in descending order.

    Raises:
        ValueError: If ``a`` and ``b`` have different lengths.

    Examples:
        >>> largest_n_pairs([1, 4, 2, 3], [2, 5, 1, 6])
        [10, 9, 9, 8]
        >>> largest_n_pairs([], [])
        []
    """
    n = len(a)
    if len(b) != n:
        raise ValueError("both arrays must have the same length")
    if n == 0:
        return []
    a_desc = sorted(a, reverse=True)
    b_desc = sorted(b, reverse=True)
    candidates = [(-(a_desc[0] + b_desc[0]), 0, 0)]
    seen = {(0, 0)}
    result: list[float] = []
    for _ in range(n):
        negated_sum, i, j = heapq.heappop(candidates)
        result.append(-negated_sum)
        for next_i, next_j in ((i + 1, j), (i, j + 1)):
            if next_i < n and next_j < n and (next_i, next_j) not in seen:
                seen.add((next_i, next_j))
                heapq.heappush(candidates, (-(a_desc[next_i] + b_desc[next_j]), next_i, next_j))
    return result


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
