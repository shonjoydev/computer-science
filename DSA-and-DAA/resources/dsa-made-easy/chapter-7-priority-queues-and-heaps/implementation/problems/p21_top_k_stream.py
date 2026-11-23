"""The 10 largest numbers out of billions (Problem 21).

Problem
-------
Find the 10 largest numbers in a stream or file too large to fit in memory.

Solution
--------
``top_k_largest``
    Keep a **min**-heap of the ``k`` largest numbers seen so far (``k = 10``). Its
    root is the smallest of the ten, so a new number only matters if it exceeds
    the root: then it replaces the root. Each of the ``n`` numbers costs
    O(log k), so the total is O(n log k) = O(n) for a constant ``k``, with O(k)
    memory and a single pass over the input (it may be a generator or a file).
"""

from __future__ import annotations

import heapq
from collections.abc import Iterable

__all__ = [
    "top_k_largest",
]


def top_k_largest(stream: Iterable[float], k: int = 10) -> list[float]:
    """Return the ``k`` largest numbers of ``stream``, in descending order.

    Fewer than ``k`` numbers are returned if the stream is shorter.

    Raises:
        ValueError: If ``k`` is less than 1.

    Examples:
        >>> top_k_largest(iter([5, 1, 9, 3, 7, 2, 8]), k=3)
        [9, 8, 7]
        >>> top_k_largest([4, 2])
        [4, 2]
    """
    if k < 1:
        raise ValueError("k must be at least 1")
    smallest_of_the_largest: list[float] = []
    for number in stream:
        if len(smallest_of_the_largest) < k:
            heapq.heappush(smallest_of_the_largest, number)
        elif number > smallest_of_the_largest[0]:
            heapq.heapreplace(smallest_of_the_largest, number)
    return sorted(smallest_of_the_largest, reverse=True)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
