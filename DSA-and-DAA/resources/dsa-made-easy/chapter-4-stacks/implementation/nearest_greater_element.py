"""Replace each element with its nearest greater element to the right.

Problem
-------
Given a sequence of numbers, replace every element with the closest element to
its right that is strictly greater than it, or with ``-1`` if there is none.

Solutions
---------
``nearest_greater_naive``
    For each position, scan the elements to its right until a greater one is
    found. O(n^2) time, O(1) extra space.
``nearest_greater_stack``
    Scan left to right with a stack of indices still waiting for a greater
    element. When the current element exceeds the element at the top of the
    stack, pop that index and record the current element as its answer. Each
    index is pushed and popped at most once: O(n) time, O(n) space.
"""

from __future__ import annotations

from collections.abc import Sequence

__all__ = ["NO_GREATER_ELEMENT", "nearest_greater_naive", "nearest_greater_stack"]

NO_GREATER_ELEMENT = -1


def nearest_greater_naive(values: Sequence[int]) -> list[int]:
    """Find each element's nearest greater right neighbour by scanning.

    Args:
        values: The input sequence.

    Returns:
        A list where element ``i`` is the nearest value to the right of
        ``values[i]`` that is greater than it, or ``NO_GREATER_ELEMENT``.

    Examples:
        >>> nearest_greater_naive([11, 13, 21, 3])
        [13, 21, -1, -1]
    """
    result: list[int] = []
    for index, value in enumerate(values):
        greater = NO_GREATER_ELEMENT
        for later in range(index + 1, len(values)):
            if values[later] > value:
                greater = values[later]
                break
        result.append(greater)
    return result


def nearest_greater_stack(values: Sequence[int]) -> list[int]:
    """Find each element's nearest greater right neighbour using a stack.

    Args:
        values: The input sequence.

    Returns:
        A list where element ``i`` is the nearest value to the right of
        ``values[i]`` that is greater than it, or ``NO_GREATER_ELEMENT``.

    Examples:
        >>> nearest_greater_stack([11, 13, 21, 3])
        [13, 21, -1, -1]
        >>> nearest_greater_stack([5, 4, 3])
        [-1, -1, -1]
    """
    result = [NO_GREATER_ELEMENT] * len(values)
    waiting: list[int] = []  # indices still waiting for a greater element
    for index, value in enumerate(values):
        while waiting and values[waiting[-1]] < value:
            result[waiting.pop()] = value
        waiting.append(index)
    return result


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
