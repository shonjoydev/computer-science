"""Stock span.

Problem
-------
Given the daily prices ``A[0..n-1]`` of a stock, the *span* of day ``i`` is
the number of consecutive days ending at ``i`` (including day ``i``) on which
the price was less than or equal to ``A[i]``. Compute the span of every day.

Solutions
---------
``stock_spans_naive``
    For each day, scan backwards while earlier prices are not higher.
    O(n^2) time in the worst case, O(1) extra space.
``stock_spans_stack``
    Keep a stack of indices whose prices have not yet been exceeded. For day
    ``i``, pop every index whose price is <= ``A[i]``; the index left on top
    is the nearest earlier day with a higher price, ``P`` (or -1 if none), and
    the span is ``i - P``. Each index is pushed and popped at most once, so
    this runs in O(n) time with O(n) space.
"""

from __future__ import annotations

from collections.abc import Sequence

__all__ = ["stock_spans_naive", "stock_spans_stack"]


def stock_spans_naive(prices: Sequence[float]) -> list[int]:
    """Compute stock spans by scanning backwards from every day.

    Args:
        prices: Daily prices, oldest first.

    Returns:
        A list where element ``i`` is the span of day ``i``.

    Examples:
        >>> stock_spans_naive([100, 80, 60, 70, 60, 75, 85])
        [1, 1, 1, 2, 1, 4, 6]
        >>> stock_spans_naive([])
        []
    """
    spans: list[int] = []
    for day, price in enumerate(prices):
        span = 1
        while span <= day and prices[day - span] <= price:
            span += 1
        spans.append(span)
    return spans


def stock_spans_stack(prices: Sequence[float]) -> list[int]:
    """Compute stock spans in linear time using a stack of indices.

    Args:
        prices: Daily prices, oldest first.

    Returns:
        A list where element ``i`` is the span of day ``i``.

    Examples:
        >>> stock_spans_stack([100, 80, 60, 70, 60, 75, 85])
        [1, 1, 1, 2, 1, 4, 6]
        >>> stock_spans_stack([])
        []
    """
    spans: list[int] = []
    higher_days: list[int] = []  # indices of days not yet exceeded by a later price
    for day, price in enumerate(prices):
        while higher_days and prices[higher_days[-1]] <= price:
            higher_days.pop()
        previous_higher = higher_days[-1] if higher_days else -1
        spans.append(day - previous_higher)
        higher_days.append(day)
    return spans


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
