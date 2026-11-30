"""Union by size (weighted union).

Problem
-------
Keep the trees of Quick-Union shallow so that ``FIND`` stays fast.

Solution
--------
``QuickUnionBySize``
    The root of every tree stores the **negative of the tree's size** in the parent
    array (``parent[r] == -3`` means a root with 3 elements); every other element
    stores its parent's index. ``union`` makes the root of the **smaller** tree a
    child of the root of the larger one and adds the sizes (ties: the first
    argument's root goes under the second's).

    *Why depth is O(log n).* The depth of an element grows by one only when its
    tree is attached under a tree that is at least as large, so the size of the
    element's tree at least doubles each time. Sizes never exceed ``n``, hence
    the depth is at most ``floor(log2 n)``, ``find`` is O(log n) and ``m``
    operations cost O(n + m log n).

    The size of a root must be read *before* the parent pointer is overwritten
    (``parent[small] = big`` destroys ``parent[small]``): updating the size of the
    large tree from the already overwritten entry adds a node *index* instead of
    a size.
"""

from __future__ import annotations

__all__ = [
    "QuickUnionBySize",
]


class QuickUnionBySize:
    """Quick-Union that always attaches the smaller tree under the larger one.

    Examples:
        >>> sets = QuickUnionBySize(7)
        >>> sets.union(5, 6), sets.union(1, 2), sets.union(0, 2)
        (True, True, True)
        >>> sets.as_list()                     # a negative entry is a root: -(tree size)
        [2, 2, -3, -1, -1, 6, -2]
        >>> sets.size_of(0), sets.size_of(5), sets.size_of(3)
        (3, 2, 1)
        >>> sets.union(3, 6), sets.as_list()
        (True, [2, 2, -3, 6, -1, 6, -3])
        >>> deep = QuickUnionBySize(1024)      # balanced merging: depth stays logarithmic
        >>> width = 1
        >>> while width < 1024:
        ...     for i in range(0, 1024, 2 * width):
        ...         _ = deep.union(i, i + width)
        ...     width *= 2
        >>> max(deep.depth(i) for i in range(1024))
        10
    """

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._parent = [-1] * n  # singletons: a root holding 1 element
        self.count = n

    def __len__(self) -> int:
        return len(self._parent)

    def _check(self, x: int) -> None:
        if not 0 <= x < len(self._parent):
            raise IndexError(f"element {x} is out of range")

    def find(self, x: int) -> int:
        """Return the root of ``x``'s tree. O(log n)."""
        self._check(x)
        while self._parent[x] >= 0:
            x = self._parent[x]
        return x

    def depth(self, x: int) -> int:
        """Return the number of edges between ``x`` and its root."""
        self._check(x)
        steps = 0
        while self._parent[x] >= 0:
            x = self._parent[x]
            steps += 1
        return steps

    def size_of(self, x: int) -> int:
        """Return the number of elements in ``x``'s set."""
        return -self._parent[self.find(x)]

    def union(self, x: int, y: int) -> bool:
        """Merge the sets of ``x`` and ``y`` (smaller tree under larger). O(log n)."""
        root1, root2 = self.find(x), self.find(y)
        if root1 == root2:
            return False
        size1, size2 = -self._parent[root1], -self._parent[root2]  # read BEFORE relinking
        if size1 <= size2:
            small, big = root1, root2
        else:
            small, big = root2, root1
        self._parent[big] = -(size1 + size2)
        self._parent[small] = big
        self.count -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        """Return True if ``x`` and ``y`` are in the same set."""
        return self.find(x) == self.find(y)

    def as_list(self) -> list[int]:
        """Return a copy of the parent array (negative entries are roots)."""
        return list(self._parent)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
