"""Linked lists with union by size: space and time (Problem 4).

Problem
-------
If the Union-Find ADT is implemented with **linked lists** and UNION by size, how much
space is needed to store ``n`` cities?

Solution
--------
Every set is a linked list; every element is a node holding its next element and a
pointer to the **head** of its list, which is the set name. Each list also has a
header (head, tail, size). That is one node per city plus at most one header per
set, so the space is **Theta(n)**.

``LinkedListSets``
    * ``find(x)`` returns the head pointer stored in ``x``: **O(1)**.
    * ``union(x, y)`` appends the **smaller** list to the tail of the larger one
      (O(1)) and then rewrites the head pointer of every element of the smaller list
      (O(size of the smaller list)).

    *Why this is cheap in total.* An element's head pointer is rewritten only when it
    lies in the smaller of the two lists, so its list at least **doubles**; that can
    happen at most ``log2 n`` times per element. Hence any sequence of ``n - 1`` unions
    costs at most ``n * log2(n)`` pointer updates, i.e. O(log n) amortised per union
    (without the weighted rule the total can be Theta(n^2)). ``relabelings`` counts
    the updates.
"""

from __future__ import annotations

__all__ = [
    "LinkedListSets",
]


class LinkedListSets:
    """Disjoint sets over ``0 .. n - 1`` as linked lists with weighted union.

    Examples:
        >>> sets = LinkedListSets(8)
        >>> for step in (1, 2, 4):                      # merge in rounds: 8 -> 4 -> 2 -> 1 sets
        ...     for i in range(0, 8, 2 * step):
        ...         _ = sets.union(i, i + step)
        >>> sets.members(5), sets.find(5), sets.count
        ([0, 1, 2, 3, 4, 5, 6, 7], 0, 1)
        >>> sets.relabelings                            # n * log2(n) / 2 for balanced merging
        12
        >>> sets.union(0, 7), sets.connected(3, 6)
        (False, True)
    """

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._next = [-1] * n  # next element in the list, -1 at the tail
        self._head = list(range(n))  # the head (set name) of the list holding each element
        self._tail = list(range(n))  # valid for heads
        self._size = [1] * n  # valid for heads
        self.count = n
        self.relabelings = 0

    def __len__(self) -> int:
        return len(self._head)

    def find(self, x: int) -> int:
        """Return the head of ``x``'s list, its set name. O(1)."""
        if not 0 <= x < len(self._head):
            raise IndexError(f"element {x} is out of range")
        return self._head[x]

    def connected(self, x: int, y: int) -> bool:
        """Return True if ``x`` and ``y`` are in the same set. O(1)."""
        return self.find(x) == self.find(y)

    def members(self, x: int) -> list[int]:
        """Return the elements of ``x``'s set in list order."""
        result = []
        node = self.find(x)
        while node != -1:
            result.append(node)
            node = self._next[node]
        return result

    def union(self, x: int, y: int) -> bool:
        """Append the smaller list to the larger one; rewrite the smaller list's heads."""
        head_x, head_y = self.find(x), self.find(y)
        if head_x == head_y:
            return False
        if self._size[head_x] >= self._size[head_y]:
            big, small = head_x, head_y
        else:
            big, small = head_y, head_x
        self._next[self._tail[big]] = small
        self._tail[big] = self._tail[small]
        self._size[big] += self._size[small]
        node = small
        while node != -1:
            self._head[node] = big
            self.relabelings += 1
            node = self._next[node]
        self.count -= 1
        return True


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
