"""Number of elements in a circular array queue.

Problem
-------
A queue is stored in a circular array of capacity ``n``, with ``front`` the
index of the first element and ``rear`` the index of the last (both ``-1`` for
an empty queue). Compute the number of elements in O(1) time.

Solution
--------
Subtract ``front`` from ``rear`` and add ``n`` to cancel a possible wrap-around
(``rear`` may be numerically smaller than ``front``), add 1 because both ends
are inclusive, and take the result modulo ``n``::

    size = (n - front + rear + 1) % n

The modulo maps a *full* queue (``n`` elements) to 0, the same as an empty one,
so for a non-empty queue a result of 0 means the queue holds exactly ``n``
elements. The empty queue is recognised by ``front == -1``.
"""

from __future__ import annotations

__all__ = ["circular_queue_size"]


def circular_queue_size(front: int, rear: int, capacity: int) -> int:
    """Return the number of elements in a circular array queue.

    Args:
        front: Index of the first element, or ``-1`` if the queue is empty.
        rear: Index of the last element.
        capacity: Size of the underlying array; must be positive.

    Raises:
        ValueError: If ``capacity`` is not positive, or an index is outside the
            array for a non-empty queue.

    Examples:
        >>> circular_queue_size(-1, -1, 3)  # empty
        0
        >>> circular_queue_size(0, 1, 3)
        2
        >>> circular_queue_size(2, 0, 3)  # wraps around: indices 2 and 0
        2
        >>> circular_queue_size(1, 0, 3)  # indices 1, 2, 0: the queue is full
        3
    """
    if capacity <= 0:
        raise ValueError("capacity must be positive")
    if front == -1:
        return 0
    if not (0 <= front < capacity and 0 <= rear < capacity):
        raise ValueError("front and rear must be valid array indices")
    return (capacity - front + rear + 1) % capacity or capacity


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
