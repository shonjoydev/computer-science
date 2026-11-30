"""Union-Find in practice: union by size + path halving.

Problem
-------
A disjoint-sets structure for real programs: arbitrary hashable elements that
appear over time, near-constant cost per operation, and the queries programs
actually ask (are two elements connected? how big is a set? how many sets?).

Solution
--------
``DisjointSets``
    Elements are added with ``make_set`` (idempotent: adding an existing element
    changes nothing). Each element has a ``parent``; a root is its own parent and
    stores the size of its set.

    * ``find`` uses **path halving** (one pass, no recursion);
    * ``union`` attaches the **smaller** tree under the larger one.

    Together they give an amortised cost of **O(alpha(n))** per operation, where
    ``alpha`` is the inverse Ackermann function (``alpha(n) <= 4`` for every
    ``n`` that fits in the universe), so ``m`` operations on ``n`` elements take
    O(m * alpha(n)) plus O(n) to create the elements. Space is O(n).
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable
from typing import Generic, TypeVar

__all__ = [
    "DisjointSets",
]


T = TypeVar("T", bound=Hashable)


class DisjointSets(Generic[T]):
    """Union-Find over hashable elements (union by size, path halving).

    Examples:
        >>> sets = DisjointSets("abcdef")
        >>> sets.union("a", "b"), sets.union("c", "d"), sets.union("b", "d")
        (True, True, True)
        >>> sets.connected("a", "c"), sets.connected("a", "e")
        (True, False)
        >>> sets.size_of("a"), sets.num_sets, len(sets)
        (4, 3, 6)
        >>> sorted(sorted(group) for group in sets.groups())
        [['a', 'b', 'c', 'd'], ['e'], ['f']]
        >>> sets.make_set("a"), sets.make_set("g")      # idempotent
        (False, True)
        >>> sets.find("zzz")
        Traceback (most recent call last):
            ...
        KeyError: 'zzz'
    """

    def __init__(self, elements: Iterable[T] = ()) -> None:
        self._parent: dict[T, T] = {}
        self._size: dict[T, int] = {}  # valid for roots only
        self.num_sets = 0
        for element in elements:
            self.make_set(element)

    def __len__(self) -> int:
        return len(self._parent)

    def __contains__(self, x: object) -> bool:
        return x in self._parent

    def make_set(self, x: T) -> bool:
        """Create the singleton ``{x}``; return False if ``x`` already exists. O(1)."""
        if x in self._parent:
            return False
        self._parent[x] = x
        self._size[x] = 1
        self.num_sets += 1
        return True

    def find(self, x: T) -> T:
        """Return the representative of ``x``'s set (path halving). Amortised O(alpha(n))."""
        parent = self._parent
        if x not in parent:
            raise KeyError(x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # point x at its grandparent
            x = parent[x]
        return x

    def union(self, x: T, y: T) -> bool:
        """Merge the sets of ``x`` and ``y``; return True if they were different sets."""
        root1, root2 = self.find(x), self.find(y)
        if root1 == root2:
            return False
        if self._size[root1] < self._size[root2]:
            root1, root2 = root2, root1
        self._parent[root2] = root1
        self._size[root1] += self._size.pop(root2)
        self.num_sets -= 1
        return True

    def connected(self, x: T, y: T) -> bool:
        """Return True if ``x`` and ``y`` are in the same set."""
        return self.find(x) == self.find(y)

    def size_of(self, x: T) -> int:
        """Return the number of elements in ``x``'s set."""
        return self._size[self.find(x)]

    def groups(self) -> list[set[T]]:
        """Return all sets (in no particular order). O(n alpha(n))."""
        result: dict[T, set[T]] = {}
        for element in self._parent:
            result.setdefault(self.find(element), set()).add(element)
        return list(result.values())


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
