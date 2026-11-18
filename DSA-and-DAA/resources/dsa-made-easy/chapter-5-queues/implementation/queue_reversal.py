"""Reversing queues and moving queue contents to a stack.

In this module a queue is a :class:`collections.deque` (``append`` is EnQueue,
``popleft`` is DeQueue) and a stack is a ``list`` (``append`` pushes, ``pop``
pops).

Problems
--------
1. Reverse a queue in place.
2. Transfer a queue to a stack so that the *front* of the queue ends up on top
   of the stack, preserving the queue's order.
3. Produce the elements of a queue in reverse order (the chapter prints them),
   leaving the queue unchanged.
4. Reverse only the first ``k`` elements of a queue, leaving the rest in their
   original relative order.

Solutions
---------
All four use an auxiliary stack, because its LIFO behavior reverses the FIFO
order of the queue, and all run in O(n) time with O(n) extra space.

``reverse_queue``
    Move every item to the stack, then back to the queue.
``transfer_queue_to_stack``
    Three phases: queue to stack (reverses), stack back to queue (restores the
    queue order but reverses the transfer order), queue to stack again. The
    queue is emptied.
``values_in_reverse``
    Rotate the queue once while pushing each item on a stack, then pop the
    stack. The queue is left as it was.
``reverse_first_k_elements``
    Move ``k`` items to the stack and back, then rotate the remaining
    ``n - k`` items to the rear.
"""

from __future__ import annotations

from collections import deque
from typing import TypeVar

__all__ = [
    "reverse_first_k_elements",
    "reverse_queue",
    "transfer_queue_to_stack",
    "values_in_reverse",
]

T = TypeVar("T")


def reverse_queue(queue: deque[T]) -> None:
    """Reverse ``queue`` in place using an auxiliary stack.

    Examples:
        >>> items = deque([10, 20, 30])
        >>> reverse_queue(items)
        >>> list(items)
        [30, 20, 10]
    """
    stack: list[T] = []
    while queue:
        stack.append(queue.popleft())
    while stack:
        queue.append(stack.pop())


def transfer_queue_to_stack(queue: deque[T]) -> list[T]:
    """Move ``queue`` into a new stack so the queue's front is on top.

    The queue is emptied.

    Returns:
        A list used as a stack (the last element is the top).

    Examples:
        >>> stack = transfer_queue_to_stack(deque([10, 20, 30]))
        >>> stack.pop(), stack.pop(), stack.pop()
        (10, 20, 30)
    """
    stack: list[T] = []
    while queue:  # phase 1: the stack holds the queue reversed
        stack.append(queue.popleft())
    while stack:  # phase 2: the queue now holds the original order reversed
        queue.append(stack.pop())
    while queue:  # phase 3: the front of the original queue is on top
        stack.append(queue.popleft())
    return stack


def values_in_reverse(queue: deque[T]) -> list[T]:
    """Return the queue's items from rear to front; the queue is left unchanged.

    Examples:
        >>> items = deque([10, 20, 30])
        >>> values_in_reverse(items), list(items)
        ([30, 20, 10], [10, 20, 30])
    """
    stack: list[T] = []
    for _ in range(len(queue)):  # rotate once so the queue ends up as it began
        item = queue.popleft()
        stack.append(item)
        queue.append(item)
    reversed_items: list[T] = []
    while stack:
        reversed_items.append(stack.pop())
    return reversed_items


def reverse_first_k_elements(queue: deque[T], k: int) -> None:
    """Reverse the first ``k`` elements of ``queue`` in place.

    Raises:
        ValueError: If ``k`` is negative or larger than the queue.

    Examples:
        >>> items = deque([10, 20, 30, 40, 50])
        >>> reverse_first_k_elements(items, 3)
        >>> list(items)
        [30, 20, 10, 40, 50]
    """
    size = len(queue)
    if not 0 <= k <= size:
        raise ValueError(f"k must be between 0 and {size}")
    stack: list[T] = []
    for _ in range(k):
        stack.append(queue.popleft())
    while stack:
        queue.append(stack.pop())
    for _ in range(size - k):  # rotate the untouched items behind the reversed ones
        queue.append(queue.popleft())


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
