"""Largest rectangle under a histogram.

Problem
-------
Given the non-negative bar heights of a histogram whose bars all have width 1,
find the area of the largest rectangle that fits entirely under the bars.

Solutions
---------
``largest_rectangle_naive``
    For every starting bar, extend to the right while tracking the minimum
    height, and keep the best area seen. O(n^2) time, O(1) space.
``largest_rectangle_stack``
    Keep a stack of bar indices with strictly non-decreasing heights. When a
    shorter bar arrives, each taller bar on the stack can no longer be
    extended: pop it and compute the rectangle whose height is that bar and
    whose width spans from the new stack top to the current bar. A virtual bar
    of height 0 at the end flushes the stack. O(n) time, O(n) space.
"""

from __future__ import annotations

from collections.abc import Sequence
from itertools import chain

__all__ = ["largest_rectangle_naive", "largest_rectangle_stack"]


def _validate_heights(heights: Sequence[int]) -> None:
    if any(height < 0 for height in heights):
        raise ValueError("bar heights must be non-negative")


def largest_rectangle_naive(heights: Sequence[int]) -> int:
    """Find the largest rectangle area by trying every pair of bars.

    Args:
        heights: Non-negative bar heights.

    Returns:
        The largest rectangular area under the histogram (0 if it is empty).

    Raises:
        ValueError: If any height is negative.

    Examples:
        >>> largest_rectangle_naive([2, 1, 5, 6, 2, 3])
        10
        >>> largest_rectangle_naive([])
        0
    """
    _validate_heights(heights)
    max_area = 0
    for start in range(len(heights)):
        min_height = heights[start]
        for end in range(start, len(heights)):
            min_height = min(min_height, heights[end])
            max_area = max(max_area, min_height * (end - start + 1))
    return max_area


def largest_rectangle_stack(heights: Sequence[int]) -> int:
    """Find the largest rectangle area in linear time using a stack.

    Args:
        heights: Non-negative bar heights.

    Returns:
        The largest rectangular area under the histogram (0 if it is empty).

    Raises:
        ValueError: If any height is negative.

    Examples:
        >>> largest_rectangle_stack([2, 1, 5, 6, 2, 3])
        10
        >>> largest_rectangle_stack([3, 3, 3])
        9
        >>> largest_rectangle_stack([])
        0
    """
    _validate_heights(heights)
    max_area = 0
    open_bars: list[int] = []  # indices of bars that can still be extended
    for index, current in enumerate(chain(heights, (0,))):  # trailing 0 flushes the stack
        while open_bars and heights[open_bars[-1]] > current:
            height = heights[open_bars.pop()]
            left_boundary = open_bars[-1] if open_bars else -1
            max_area = max(max_area, height * (index - left_boundary - 1))
        open_bars.append(index)
    return max_area


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
