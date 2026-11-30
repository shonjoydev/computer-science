"""Union by height (union by rank).

Problem
-------
Keep the trees of Quick-Union shallow by comparing *heights* instead of sizes.

Solution
--------
``QuickUnionByHeight``
    The root of every tree stores the **negative of the tree's height** (a single
    element has height 1, so ``parent[r] == -2`` means a root of height 2); other
    elements store their parent. ``union`` attaches the *shorter* tree under the
    taller one, which leaves the height unchanged; only when the two heights are
    **equal** does the height of the result grow, by exactly one (ties: the first
    argument's root goes under the second's, whose height is increased).

    *Why depth is O(log n).* A tree of height ``h`` is only created by merging two
    trees of height ``h - 1``, so it contains at least ``2**(h - 1)`` elements.
    Hence ``n >= 2**(h - 1)``, i.e. ``h <= floor(log2 n) + 1``, and ``find`` is
    O(log n), like union by size. Heights are stored exactly only as long as
    paths are *not* compressed; once path compression is added (the next module)
    the stored number is an upper bound called the **rank**.
"""

from __future__ import annotations

__all__ = [
    "QuickUnionByHeight",
]


class QuickUnionByHeight:
    """Quick-Union that attaches the shorter tree under the taller one.

    Examples:
        >>> sets = QuickUnionByHeight(7)
        >>> sets.union(5, 6), sets.union(1, 2), sets.union(0, 2)
        (True, True, True)
        >>> sets.as_list()                     # a negative entry is a root: -(tree height)
        [2, 2, -2, -1, -1, 6, -2]
        >>> sets.height_of(0), sets.height_of(3)
        (2, 1)
        >>> sets.union(6, 2), sets.as_list()    # equal heights: the result is one level taller
        (True, [2, 2, -3, -1, -1, 6, 2])
        >>> chain = QuickUnionByHeight(64)
        >>> for i in range(63):
        ...     _ = chain.union(i, i + 1)       # worst case for Quick-Union without balancing
        >>> max(chain.depth(i) for i in range(64))
        1
    """

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._parent = [-1] * n  # singletons: a root of height 1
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

    def height_of(self, x: int) -> int:
        """Return the height (in nodes) of the tree containing ``x``."""
        return -self._parent[self.find(x)]

    def union(self, x: int, y: int) -> bool:
        """Merge the sets of ``x`` and ``y`` (shorter tree under taller). O(log n)."""
        root1, root2 = self.find(x), self.find(y)
        if root1 == root2:
            return False
        height1, height2 = -self._parent[root1], -self._parent[root2]
        if height1 < height2:
            self._parent[root1] = root2
        elif height1 > height2:
            self._parent[root2] = root1
        else:  # equal heights: root1 goes under root2, which becomes one level taller
            self._parent[root1] = root2
            self._parent[root2] = -(height2 + 1)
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
