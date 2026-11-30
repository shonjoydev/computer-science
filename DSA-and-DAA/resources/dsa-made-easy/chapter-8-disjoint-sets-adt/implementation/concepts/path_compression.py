"""Path compression: FIND flattens the tree it walks through.

Problem
-------
Even with union by size or height a ``find`` can cost O(log n). Elements that are
looked up often should become cheaper to look up.

Solution
--------
While ``find(x)`` walks from ``x`` to the root it makes the nodes on the way point
**closer to the root**; later finds on them are shorter. Tree sizes and heights
are untouched (so heights become upper bounds, the *rank*). Three variants,
each with the same O(log n) amortised bound on its own and the inverse-Ackermann
bound together with union by size or rank:

``find_compress``  (full path compression)
    Two passes: find the root, then point *every* node of the path at it.
    The recursive textbook form ``S[X] = FIND(S[X])`` does the same in one pass but
    needs a stack as deep as the path.
``find_halving``  (path halving)
    One pass, no recursion: every node on the path is pointed at its
    grandparent, and the walk continues from there. Half of the path is compressed.
``find_splitting``  (path splitting)
    One pass: every node on the path is pointed at its grandparent, and the walk
    continues from the old parent, so *every* node is compressed by one level.

All three work on the array convention of union by size/height: a root has a
**negative** entry, every other element stores its parent's index. A root test
``parent[x] < 0`` is correct, whereas ``parent[x] <= 0`` would mistake every child
of element 0 for a root.

``QuickUnionPathCompression`` shows compression *without* any balancing rule.
"""

from __future__ import annotations

__all__ = [
    "QuickUnionPathCompression",
    "find_compress",
    "find_halving",
    "find_splitting",
]


def find_compress(parent: list[int], x: int) -> int:
    """Return the root of ``x`` and point every node on the path directly at it.

    Examples:
        >>> parent = [-1, 0, 1, 2, 3]          # a chain 4 -> 3 -> 2 -> 1 -> 0
        >>> find_compress(parent, 4), parent
        (0, [-1, 0, 0, 0, 0])
        >>> find_compress(parent, 0)           # a root: nothing to do
        0
    """
    root = x
    while parent[root] >= 0:
        root = parent[root]
    while x != root:
        parent[x], x = root, parent[x]
    return root


def find_halving(parent: list[int], x: int) -> int:
    """Return the root of ``x``; every other node on the path now points to its grandparent.

    Examples:
        >>> parent = [-1, 0, 1, 2, 3, 4]       # a chain 5 -> 4 -> 3 -> 2 -> 1 -> 0
        >>> find_halving(parent, 5), parent
        (0, [-1, 0, 1, 1, 3, 3])
    """
    while parent[x] >= 0:
        grandparent = parent[parent[x]]
        if grandparent >= 0:
            parent[x] = grandparent
        x = parent[x]
    return x


def find_splitting(parent: list[int], x: int) -> int:
    """Return the root of ``x``; every node on the path now points to its grandparent.

    Examples:
        >>> parent = [-1, 0, 1, 2, 3, 4]
        >>> find_splitting(parent, 5), parent
        (0, [-1, 0, 0, 1, 2, 3])
    """
    while parent[x] >= 0:
        old_parent = parent[x]
        grandparent = parent[old_parent]
        if grandparent >= 0:
            parent[x] = grandparent
        x = old_parent
    return x


class QuickUnionPathCompression:
    """Quick-Union with path compression only (arbitrary linking, no size or height rule).

    Examples:
        >>> sets = QuickUnionPathCompression(6)
        >>> for i in range(5):
        ...     _ = sets.union(i, i + 1)       # builds a chain 0 -> 1 -> 2 -> ... -> 5
        >>> sets.as_list()
        [1, 2, 3, 4, 5, -1]
        >>> sets.find(0), sets.as_list()       # the first find flattens the whole path
        (5, [5, 5, 5, 5, 5, -1])
        >>> QuickUnionPathCompression(3, variant="halving").union(0, 1)
        True
    """

    _FINDERS = {"full": find_compress, "halving": find_halving, "splitting": find_splitting}

    def __init__(self, n: int, variant: str = "full") -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        if variant not in self._FINDERS:
            raise ValueError(f"variant must be one of {sorted(self._FINDERS)}")
        self._find = self._FINDERS[variant]
        self._parent = [-1] * n
        self.count = n

    def __len__(self) -> int:
        return len(self._parent)

    def find(self, x: int) -> int:
        """Return the root of ``x``, compressing the path."""
        if not 0 <= x < len(self._parent):
            raise IndexError(f"element {x} is out of range")
        return self._find(self._parent, x)

    def union(self, x: int, y: int) -> bool:
        """Make the root of ``x`` a child of the root of ``y``."""
        root1, root2 = self.find(x), self.find(y)
        if root1 == root2:
            return False
        self._parent[root1] = root2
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
