"""The Disjoint Sets ADT and a reference model.

Problem
-------
Maintain a collection of non-overlapping sets (a partition of the elements into
equivalence classes) under three operations:

* ``MAKESET(x)``: create the singleton set ``{x}``;
* ``FIND(x)``: return the *representative* (the name) of the set containing ``x``;
* ``UNION(x, y)``: replace the sets containing ``x`` and ``y`` by their union.

Two elements are in the same set exactly when ``FIND`` returns the same
representative for both. The representative itself is arbitrary: the ADT only
promises that it is the same for every member of a set until the next union.

Solution
--------
``DisjointSetsADT``
    The interface as a ``Protocol``; every implementation in this chapter has
    these methods. Instead of the C convention of returning ``-1`` for a bad
    element, invalid elements raise an exception, and ``union`` returns whether
    two *different* sets were merged. (The array classes take elements
    ``0 .. n - 1`` that all exist from the start, which is ``MAKESET`` for each
    of them; ``DisjointSets`` in ``disjoint_sets.py`` accepts any hashable
    elements and has an explicit, idempotent ``make_set``.)
``ReferenceDisjointSets``
    The simplest possible correct implementation: it stores every set explicitly
    and merges by copying. FIND is O(1), UNION is O(size of the smaller set)
    and nothing is clever, so it is used as the oracle against which the faster
    structures are tested. Calling ``make_set`` on an element that already
    exists changes nothing; resetting its parent to itself, as a naive
    ``S[X] = X`` would, silently detaches ``X`` from its tree and corrupts every
    member whose path went through it.
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable
from typing import Generic, Protocol, TypeVar

__all__ = [
    "DisjointSetsADT",
    "ReferenceDisjointSets",
]


T = TypeVar("T", bound=Hashable)


class DisjointSetsADT(Protocol):
    """The operations every disjoint-sets structure in this chapter provides."""

    def find(self, x: int) -> int:
        """Return the representative of the set containing ``x``."""

    def union(self, x: int, y: int) -> bool:
        """Merge the sets of ``x`` and ``y``; return True if they were different sets."""

    def connected(self, x: int, y: int) -> bool:
        """Return True if ``x`` and ``y`` are in the same set."""


class ReferenceDisjointSets(Generic[T]):
    """Explicit sets with a representative: slow to merge but obviously correct.

    Examples:
        >>> sets = ReferenceDisjointSets(range(5))
        >>> sets.union(0, 1), sets.union(1, 0), sets.union(3, 4)
        (True, False, True)
        >>> sets.connected(0, 1), sets.connected(1, 3)
        (True, False)
        >>> sorted(sorted(group) for group in sets.groups())
        [[0, 1], [2], [3, 4]]
        >>> sets.make_set(0)        # already present: no effect
        False
        >>> sets.connected(0, 1)
        True
        >>> sets.find(99)
        Traceback (most recent call last):
            ...
        KeyError: 99
    """

    def __init__(self, elements: Iterable[T] = ()) -> None:
        self._members: dict[T, set[T]] = {}  # element -> its (shared) set object
        self._representative: dict[int, T] = {}  # id(set object) -> representative
        for element in elements:
            self.make_set(element)

    def make_set(self, x: T) -> bool:
        """Create the singleton ``{x}``; return False (and do nothing) if ``x`` exists."""
        if x in self._members:
            return False
        group = {x}
        self._members[x] = group
        self._representative[id(group)] = x
        return True

    def find(self, x: T) -> T:
        """Return the representative of ``x``'s set (``KeyError`` for an unknown ``x``)."""
        return self._representative[id(self._members[x])]

    def union(self, x: T, y: T) -> bool:
        """Merge the two sets by copying the smaller into the larger."""
        a, b = self._members[x], self._members[y]
        if a is b:
            return False
        if len(a) < len(b):
            a, b = b, a
        del self._representative[id(b)]
        for element in b:
            self._members[element] = a
        a |= b
        return True

    def connected(self, x: T, y: T) -> bool:
        """Return True if ``x`` and ``y`` are in the same set."""
        return self._members[x] is self._members[y]

    def groups(self) -> list[set[T]]:
        """Return the sets as a list (in no particular order)."""
        return [set(group) for group in {id(g): g for g in self._members.values()}.values()]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
