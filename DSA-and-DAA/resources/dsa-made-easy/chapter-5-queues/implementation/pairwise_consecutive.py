"""Pairwise consecutive stack elements (using a queue).

Problem
-------
Given a stack of integers, check whether each successive pair of elements,
taken from the bottom of the stack, consists of consecutive integers (the pair
differs by exactly 1, in either order). If the stack has an odd number of
elements, the element at the top is left unpaired and ignored. The stack must
be left unchanged, and only a single auxiliary queue may be used.

Solution
--------
Move the stack into the queue and back, which reverses it so the bottom
element is on top. Then pop elements two at a time, compare each pair, and
enqueue them. The queue now holds the original bottom-to-top order, so
dequeuing everything back onto the stack restores it.

The stack is modelled as a ``list`` whose last element is the top.

Complexity: O(n) time, O(n) extra space.
"""

from __future__ import annotations

from collections import deque

__all__ = ["are_pairs_consecutive"]


def are_pairs_consecutive(stack: list[int]) -> bool:
    """Check that successive pairs from the bottom of ``stack`` are consecutive.

    The stack is restored to its original state before returning.

    Args:
        stack: A list used as a stack (the last element is the top).

    Returns:
        ``True`` if every pair of elements differs by exactly 1. An empty or
        single-element stack has no pairs and so returns ``True``.

    Examples:
        >>> items = [4, 5, -2, -3, 11, 10]
        >>> are_pairs_consecutive(items)
        True
        >>> items
        [4, 5, -2, -3, 11, 10]
        >>> are_pairs_consecutive([1, 2, 4])  # (1, 2) is consecutive; 4 is unpaired
        True
        >>> are_pairs_consecutive([1, 3])
        False
    """
    queue: deque[int] = deque()
    all_consecutive = True

    # Reverse the stack through the queue so the bottom element is on top.
    while stack:
        queue.append(stack.pop())
    while queue:
        stack.append(queue.popleft())

    # Examine pairs from the (original) bottom, recording them in the queue.
    while stack:
        first = stack.pop()
        queue.append(first)
        if stack:
            second = stack.pop()
            queue.append(second)
            if abs(first - second) != 1:
                all_consecutive = False

    # The queue holds the original bottom-to-top order: restore the stack.
    while queue:
        stack.append(queue.popleft())
    return all_consecutive


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
