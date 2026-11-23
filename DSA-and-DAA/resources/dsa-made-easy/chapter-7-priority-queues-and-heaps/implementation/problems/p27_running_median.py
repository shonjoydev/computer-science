"""Dynamic median finding (Problems 27 and 33).

Problem
-------
Numbers arrive one at a time (Problem 33 says: from an infinite stream). After each
arrival report the median of the numbers so far. ``median`` raises ``IndexError``
before the first number.

Solution
--------
``RunningMedian``
    Split the numbers into a smaller half and a larger half held in two heaps:
    a **max**-heap ``lower`` (its root is the largest of the small half) and a
    **min**-heap ``upper`` (its root is the smallest of the large half). Keep
    ``len(lower) == len(upper)`` or ``len(lower) == len(upper) + 1`` by moving one
    root across after every insertion. The median is then the root of ``lower``
    (odd count) or the average of the two roots (even count). ``insert`` is
    O(log n) and ``median`` is O(1); memory is O(n), because every number must be
    remembered for an exact answer.
"""

from __future__ import annotations

import heapq

__all__ = [
    "RunningMedian",
]


class _TwoHeaps:
    """A max-heap of the lower half and a min-heap of the upper half, kept balanced."""

    def __init__(self) -> None:
        self._lower: list[float] = []  # negated values: a max-heap
        self._upper: list[float] = []  # a min-heap

    def __len__(self) -> int:
        return len(self._lower) + len(self._upper)

    def insert(self, value: float) -> None:
        """Add ``value``. O(log n)."""
        if not self._lower or value <= -self._lower[0]:
            heapq.heappush(self._lower, -value)
        else:
            heapq.heappush(self._upper, value)
        self._rebalance()

    def _rebalance(self) -> None:
        if len(self._lower) > len(self._upper) + 1:
            heapq.heappush(self._upper, -heapq.heappop(self._lower))
        elif len(self._upper) > len(self._lower):
            heapq.heappush(self._lower, -heapq.heappop(self._upper))


class RunningMedian(_TwoHeaps):
    """Maintain the median of the numbers inserted so far.

    Examples:
        >>> stream = RunningMedian()
        >>> for number in (5, 15, 1, 3):
        ...     stream.insert(number)
        ...     print(stream.median())
        5.0
        10.0
        5.0
        4.0
    """

    def median(self) -> float:
        """Return the current median. O(1).

        Raises:
            IndexError: If no number has been inserted.
        """
        if not self._lower:
            raise IndexError("median of an empty stream")
        if len(self._lower) > len(self._upper):
            return float(-self._lower[0])
        return (-self._lower[0] + self._upper[0]) / 2.0


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
