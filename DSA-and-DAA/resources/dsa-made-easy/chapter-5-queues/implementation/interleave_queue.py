"""Interleave the two halves of a queue.

Problem
-------
Given a queue of even length ``2h``, rearrange it so the first half and the
second half alternate: ``[a1, ..., ah, b1, ..., bh]`` becomes
``[a1, b1, a2, b2, ..., ah, bh]``. Only queue operations and one auxiliary
stack may be used.

In this module a queue is a :class:`collections.deque` (``append`` is EnQueue,
``popleft`` is DeQueue) and a stack is a ``list``.

Solution
--------
1. Move the first half to the stack and back, which reverses it behind the
   second half; rotate the second half to the rear so the reversed first half is
   at the front.
2. Move that reversed first half to the stack again. Popping it now yields the
   first-half elements in their original order, ready to be interleaved with
   the second half, which sits at the front of the queue.
3. For each popped first-half element, enqueue it, then enqueue the next
   second-half element (dequeued from the front).

O(n) time, O(n) extra space.
"""

from __future__ import annotations

from collections import deque
from typing import TypeVar

__all__ = ["interleave_halves"]

T = TypeVar("T")


def interleave_halves(queue: deque[T]) -> None:
    """Interleave the first and second halves of ``queue`` in place.

    Raises:
        ValueError: If the queue has an odd number of elements.

    Examples:
        >>> items = deque([11, 12, 13, 14])
        >>> interleave_halves(items)
        >>> list(items)
        [11, 13, 12, 14]
        >>> interleave_halves(deque([1, 2, 3]))  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        ValueError: queue length must be even
    """
    if len(queue) % 2 != 0:
        raise ValueError("queue length must be even")
    half = len(queue) // 2
    stack: list[T] = []
    for _ in range(half):  # 1. first half -> stack
        stack.append(queue.popleft())
    while stack:  # 2. stack -> queue (first half now reversed, behind the second half)
        queue.append(stack.pop())
    for _ in range(half):  # 3. rotate the second half behind the reversed first half
        queue.append(queue.popleft())
    for _ in range(half):  # 4. reversed first half -> stack
        stack.append(queue.popleft())
    while stack:  # 5. interleave first-half items with second-half items
        queue.append(stack.pop())
        queue.append(queue.popleft())


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
