"""Quick-Union: fast UNION, slow FIND.

Problem
-------
Make ``UNION`` cheap by not touching every element of a set.

Solution
--------
``QuickUnion``
    Every set is a **tree** and the array ``parent`` stores, for every element, its
    parent; a *root* is its own parent (``parent[r] == r``) and the root is the set
    name. ``find(x)`` follows parent pointers up to the root, which takes time
    proportional to the **depth** of ``x``. ``link(root1, root2)`` joins two trees by
    making one root point to the other: **O(1)**. ``union(x, y)`` first finds both
    roots, so it costs two ``find`` operations.

    Nothing keeps the trees shallow, so in the worst case (union of a growing tree
    under a new element, over and over) a tree degenerates into a chain, ``find``
    is **O(n)** and ``m`` operations cost O(m * n). The next modules fix that.

``find`` is a loop, not a recursion: the recursive version is natural to write but
hits Python's recursion limit on a chain of a thousand elements.
"""

from __future__ import annotations

__all__ = [
    "QuickUnion",
]


class QuickUnion:
    """Disjoint sets over ``0 .. n - 1`` as a forest in a parent array (no balancing).

    Examples:
        >>> sets = QuickUnion(7)
        >>> sets.union(5, 6), sets.union(1, 2), sets.union(0, 2)
        (True, True, True)
        >>> sets.as_list()
        [2, 2, 2, 3, 4, 6, 6]
        >>> sets.find(0), sets.find(5), sets.connected(0, 1), sets.count
        (2, 6, True, 4)
        >>> chain = QuickUnion(5)            # worst case: a chain
        >>> for i in range(4):
        ...     chain.union(i, i + 1)
        True
        True
        True
        True
        >>> chain.depth(0), chain.depth(4)
        (4, 0)
        >>> chain.link(0, 3)                 # not roots
        Traceback (most recent call last):
            ...
        ValueError: link needs two roots
    """

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._parent = list(range(n))
        self.count = n

    def __len__(self) -> int:
        return len(self._parent)

    def _check(self, x: int) -> None:
        if not 0 <= x < len(self._parent):
            raise IndexError(f"element {x} is out of range")

    def find(self, x: int) -> int:
        """Return the root of ``x``'s tree. O(depth of x)."""
        self._check(x)
        while self._parent[x] != x:
            x = self._parent[x]
        return x

    def depth(self, x: int) -> int:
        """Return the number of edges between ``x`` and its root."""
        self._check(x)
        steps = 0
        while self._parent[x] != x:
            x = self._parent[x]
            steps += 1
        return steps

    def link(self, root1: int, root2: int) -> None:
        """Make ``root1`` a child of ``root2``. O(1); both arguments must be roots."""
        self._check(root1)
        self._check(root2)
        if self._parent[root1] != root1 or self._parent[root2] != root2:
            raise ValueError("link needs two roots")
        if root1 != root2:
            self._parent[root1] = root2
            self.count -= 1

    def union(self, x: int, y: int) -> bool:
        """Merge the sets of ``x`` and ``y``: the root of ``x``'s tree goes under ``y``'s."""
        root1, root2 = self.find(x), self.find(y)
        if root1 == root2:
            return False
        self.link(root1, root2)
        return True

    def connected(self, x: int, y: int) -> bool:
        """Return True if ``x`` and ``y`` are in the same set."""
        return self.find(x) == self.find(y)

    def as_list(self) -> list[int]:
        """Return a copy of the parent array."""
        return list(self._parent)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
