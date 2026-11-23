"""A practical priority queue: ties, updates and removal.

Problem
-------
The textbook ADT only needs ``insert`` and ``delete_min``. Real programs also
need to *change* the priority of an item that is already queued (Dijkstra's
algorithm, schedulers), to *remove* an arbitrary item, and to serve items of
equal priority in insertion order. A binary heap cannot find an arbitrary item
quickly, and Python's ``heapq`` compares whole tuples, so equal priorities fall
through to comparing the items themselves (which may not be comparable).

Solution
--------
``PriorityQueue``
    Entries are ``[priority, sequence number, item]`` lists in a ``heapq`` heap.

    * The *sequence number* breaks ties first-in-first-out and keeps items from
      ever being compared.
    * A dictionary maps every queued item to its entry, so ``update`` and
      ``remove`` find it in O(1).
    * Neither operation restructures the heap. They *mark* the old entry as
      removed (**lazy deletion**); ``update`` also pushes a fresh entry. Marked
      entries are discarded when they reach the top.

    ``push``, ``update`` and ``remove`` are O(log n) (``remove`` is O(1)),
    ``pop`` is O(log n) amortised, ``peek`` amortised O(log n). The heap can hold
    stale entries, so memory is O(n + number of updates) until they surface.
    Items must be hashable. For a max-priority queue use ``-priority``.
"""

from __future__ import annotations

import heapq
import itertools
from collections.abc import Hashable
from typing import Any

__all__ = [
    "PriorityQueue",
]


_REMOVED = object()  # marks an entry that was updated or removed


class PriorityQueue:
    """A min-priority queue with FIFO tie-breaking, ``update`` and ``remove``.

    Examples:
        >>> queue = PriorityQueue()
        >>> queue.push("write report", 2)
        >>> queue.push("fix bug", 1)
        >>> queue.push("answer mail", 2)
        >>> queue.update("answer mail", 0)    # more urgent now
        >>> len(queue), queue.peek()
        (3, 'answer mail')
        >>> queue.remove("fix bug")
        >>> [queue.pop() for _ in range(len(queue))]
        ['answer mail', 'write report']
        >>> queue.pop()
        Traceback (most recent call last):
            ...
        IndexError: pop from an empty priority queue
        >>> queue.push("a", 1); queue.push("b", 1); queue.push("c", 1)
        >>> [queue.pop() for _ in range(3)]    # equal priorities leave in FIFO order
        ['a', 'b', 'c']
    """

    def __init__(self) -> None:
        self._heap: list[list[Any]] = []
        self._entries: dict[Hashable, list[Any]] = {}
        self._counter = itertools.count()

    def __len__(self) -> int:
        return len(self._entries)

    def __contains__(self, item: Hashable) -> bool:
        return item in self._entries

    def push(self, item: Hashable, priority: float) -> None:
        """Add ``item``, or change its priority if it is already queued. O(log n)."""
        if item in self._entries:
            self.remove(item)
        entry = [priority, next(self._counter), item]
        self._entries[item] = entry
        heapq.heappush(self._heap, entry)

    update = push  # changing a priority is the same operation

    def remove(self, item: Hashable) -> None:
        """Remove ``item``. O(1); the stale entry is dropped later.

        Raises:
            KeyError: If ``item`` is not queued.
        """
        entry = self._entries.pop(item)
        entry[-1] = _REMOVED

    def _discard_stale(self) -> None:
        while self._heap and self._heap[0][-1] is _REMOVED:
            heapq.heappop(self._heap)

    def peek(self) -> Hashable:
        """Return the item with the smallest priority without removing it.

        Raises:
            IndexError: If the queue is empty.
        """
        self._discard_stale()
        if not self._heap:
            raise IndexError("peek at an empty priority queue")
        return self._heap[0][-1]

    def pop(self) -> Hashable:
        """Remove and return the item with the smallest priority (oldest first on ties).

        Raises:
            IndexError: If the queue is empty.
        """
        self._discard_stale()
        if not self._heap:
            raise IndexError("pop from an empty priority queue")
        item = heapq.heappop(self._heap)[-1]
        del self._entries[item]
        return item


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
