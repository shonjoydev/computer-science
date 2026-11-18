"""Maximum of every sliding window.

Problem
-------
Given a sequence ``A`` of ``n`` numbers and a window size ``w``, slide a window
of ``w`` consecutive elements from the left end to the right end of ``A`` and
report the maximum element of every window position. (The chapter calls this
"maximum sum in sliding window"; it is the maximum *element* of each window.)

Solution
--------
Keep a double-ended queue of *indices* whose values are in decreasing order.
For each new element, drop indices from the back while their values are not
greater than the new value (they can never be a window maximum again), append
the new index, and drop the front index if it has slid out of the window. The
front of the deque is then the maximum of the current window. Each index is
added and removed at most once, so the algorithm runs in O(n) time with O(w)
extra space. A brute-force scan of every window would take O(n * w).
"""

from __future__ import annotations

from collections import deque
from collections.abc import Sequence

__all__ = ["max_sliding_window"]


def max_sliding_window(values: Sequence[int], window: int) -> list[int]:
    """Return the maximum of every window of ``window`` consecutive elements.

    Args:
        values: The input sequence.
        window: The window size; must satisfy ``1 <= window <= len(values)``.

    Returns:
        A list of ``len(values) - window + 1`` maxima, one per window position.

    Raises:
        ValueError: If ``window`` is smaller than 1 or larger than ``values``.

    Examples:
        >>> max_sliding_window([1, 3, -1, -3, 5, 3], 3)
        [3, 3, 5, 5]
        >>> max_sliding_window([4, 2], 1)
        [4, 2]
    """
    if window < 1:
        raise ValueError("window must be at least 1")
    if window > len(values):
        raise ValueError("window cannot be larger than the input")
    candidates: deque[int] = deque()  # indices; their values are in decreasing order
    maxima: list[int] = []
    for index, value in enumerate(values):
        while candidates and values[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(index)
        if candidates[0] <= index - window:  # the front index left the window
            candidates.popleft()
        if index >= window - 1:
            maxima.append(values[candidates[0]])
    return maxima


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
