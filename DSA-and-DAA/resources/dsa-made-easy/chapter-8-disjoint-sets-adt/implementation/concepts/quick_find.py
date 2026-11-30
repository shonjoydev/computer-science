"""Quick-Find: fast FIND, slow UNION.

Problem
-------
Implement the Disjoint Sets ADT so that ``FIND`` is as fast as possible.

Solution
--------
``QuickFind``
    An array ``name`` stores the set name of every element, so ``find(x)`` is the
    single lookup ``name[x]``: **O(1)**. Initially ``name[i] = i`` (every element is
    its own set). To merge the sets of ``x`` and ``y`` every entry carrying the
    old name must be rewritten, which means scanning the whole array:
    ``union`` costs **O(n)**, so ``m`` operations on ``n`` elements take
    O(m * n) in the worst case. Space is O(n).

    Use it when there are many ``FIND`` / ``connected`` calls and few unions.
"""

from __future__ import annotations

__all__ = [
    "QuickFind",
]


class QuickFind:
    """Disjoint sets over ``0 .. n - 1`` with O(1) find and O(n) union.

    Examples:
        >>> sets = QuickFind(7)
        >>> sets.union(5, 6), sets.union(1, 2), sets.union(0, 2)
        (True, True, True)
        >>> sets.as_list()
        [2, 2, 2, 3, 4, 6, 6]
        >>> sets.connected(0, 1), sets.connected(0, 5), sets.count
        (True, False, 4)
        >>> sets.union(1, 0)           # already together
        False
        >>> sets.find(7)
        Traceback (most recent call last):
            ...
        IndexError: element 7 is out of range
    """

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._name = list(range(n))
        self.count = n  # number of sets

    def __len__(self) -> int:
        return len(self._name)

    def _check(self, x: int) -> None:
        if not 0 <= x < len(self._name):
            raise IndexError(f"element {x} is out of range")

    def find(self, x: int) -> int:
        """Return the name of the set containing ``x``. O(1)."""
        self._check(x)
        return self._name[x]

    def union(self, x: int, y: int) -> bool:
        """Merge the sets of ``x`` and ``y``; the set of ``x`` takes the name of ``y``'s. O(n)."""
        old, new = self.find(x), self.find(y)
        if old == new:
            return False
        for i, name in enumerate(self._name):
            if name == old:
                self._name[i] = new
        self.count -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        """Return True if ``x`` and ``y`` are in the same set. O(1)."""
        return self.find(x) == self.find(y)

    def as_list(self) -> list[int]:
        """Return a copy of the name array."""
        return list(self._name)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
