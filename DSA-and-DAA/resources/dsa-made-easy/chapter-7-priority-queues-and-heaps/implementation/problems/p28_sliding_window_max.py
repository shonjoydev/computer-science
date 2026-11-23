"""Maximum of every sliding window (Problems 28, 29 and 30).

Problem
-------
For an array ``A`` and a window size ``w`` report the **maximum** of each window of
``w`` consecutive elements as the window slides one position at a time (``n - w + 1``
windows). A window size outside ``1..n`` raises ``ValueError``.

Solutions
---------
``sliding_window_max_naive`` (Problem 28)
    Scan every window. O(n * w).
``sliding_window_max_heap`` (Problem 29)
    A max-heap of ``(-value, index)``. After each new element, entries whose index
    has left the window are discarded lazily when they reach the top.
    O(n log n) worst case (the heap may keep up to ``n`` entries), O(n) space.
``sliding_window_max_deque`` (Problem 30)
    A double-ended queue of indices whose values are decreasing: before adding
    index ``i`` pop smaller values from the back (they can never be a maximum
    again), and pop the front if it left the window. The front is the maximum.
    Each index enters and leaves once: O(n) time, O(w) space.
"""

from __future__ import annotations

import heapq
from collections import deque
from collections.abc import Sequence

__all__ = [
    "sliding_window_max_deque",
    "sliding_window_max_heap",
    "sliding_window_max_naive",
]


def _validate(values: Sequence[float], window: int) -> None:
    if window < 1:
        raise ValueError("window must be at least 1")
    if window > len(values):
        raise ValueError("window cannot be larger than the input")


def sliding_window_max_naive(values: Sequence[float], window: int) -> list[float]:
    """Return every window's maximum by scanning each window. O(n * w).

    Raises:
        ValueError: If ``window`` is not in ``1..len(values)``.

    Examples:
        >>> sliding_window_max_naive([1, 3, -1, -3, 5, 3], 3)
        [3, 3, 5, 5]
    """
    _validate(values, window)
    return [max(values[start : start + window]) for start in range(len(values) - window + 1)]


def sliding_window_max_heap(values: Sequence[float], window: int) -> list[float]:
    """Return every window's maximum using a max-heap with lazy deletion.

    Raises:
        ValueError: If ``window`` is not in ``1..len(values)``.

    Examples:
        >>> sliding_window_max_heap([1, 3, -1, -3, 5, 3], 3)
        [3, 3, 5, 5]
    """
    _validate(values, window)
    heap: list[tuple[float, int]] = []  # (-value, index)
    maxima: list[float] = []
    for index, value in enumerate(values):
        heapq.heappush(heap, (-value, index))
        if index >= window - 1:
            while heap[0][1] <= index - window:  # the top left the window
                heapq.heappop(heap)
            maxima.append(-heap[0][0])
    return maxima


def sliding_window_max_deque(values: Sequence[float], window: int) -> list[float]:
    """Return every window's maximum in O(n) with a monotonic deque of indices.

    Raises:
        ValueError: If ``window`` is not in ``1..len(values)``.

    Examples:
        >>> sliding_window_max_deque([1, 3, -1, -3, 5, 3], 3)
        [3, 3, 5, 5]
    """
    _validate(values, window)
    candidates: deque[int] = deque()  # indices; their values are in decreasing order
    maxima: list[float] = []
    for index, value in enumerate(values):
        if candidates and candidates[0] <= index - window:  # the front left the window
            candidates.popleft()
        while candidates and values[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(index)
        if index >= window - 1:
            maxima.append(values[candidates[0]])
    return maxima


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
