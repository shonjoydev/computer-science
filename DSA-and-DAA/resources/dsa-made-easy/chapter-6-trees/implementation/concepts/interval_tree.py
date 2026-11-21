"""Interval tree: which stored intervals contain a query point?

Problem
-------
Store ``n`` closed intervals so that all intervals containing a query point can
be found quickly. For ``S = {[2,5], [6,7], [6,10], [8,9], [12,15], [15,23],
[25,30]}`` the query 9 returns ``[6,10]`` and ``[8,9]``; the query 23 returns
``[15,23]``.

Solution
--------
``IntervalTree`` (a *centred* interval tree)
    Sort the ``2n`` endpoints and take the median ``x_mid`` as the centre of a
    node. Intervals entirely to the left of ``x_mid`` go to the left subtree,
    those entirely to the right to the right subtree, and the intervals that
    contain ``x_mid`` stay in the node, kept twice: sorted by left end and
    sorted by right end (descending). Every level halves the endpoints, so the
    tree has O(log n) levels and is built in O(n log n).

    A query for ``q`` visits one root-to-leaf path. At a node with ``q < x_mid``
    the stored intervals all end at or after ``x_mid > q``, so those that
    contain ``q`` are exactly the ones whose left end is ``<= q``: scan the
    list sorted by left end until it fails, then continue in the left subtree.
    ``q > x_mid`` is symmetric, and ``q == x_mid`` reports all stored intervals.
    Total O(log n + k) for ``k`` reported intervals.
"""

from __future__ import annotations

from collections.abc import Iterable
from itertools import takewhile

__all__ = [
    "IntervalTree",
]


Interval = tuple[int, int]


class _Node:
    __slots__ = ("by_high", "by_low", "center", "left", "right")

    def __init__(self, intervals: list[Interval]) -> None:
        endpoints = sorted(point for interval in intervals for point in interval)
        self.center = endpoints[len(endpoints) // 2]
        left = [iv for iv in intervals if iv[1] < self.center]
        right = [iv for iv in intervals if iv[0] > self.center]
        here = [iv for iv in intervals if iv[0] <= self.center <= iv[1]]
        self.by_low = sorted(here)
        self.by_high = sorted(here, key=lambda iv: iv[1], reverse=True)
        self.left = _Node(left) if left else None
        self.right = _Node(right) if right else None


class IntervalTree:
    """Stabbing queries over closed intervals ``(low, high)``.

    Examples:
        >>> tree = IntervalTree([(2, 5), (6, 7), (6, 10), (8, 9), (12, 15), (15, 23), (25, 30)])
        >>> tree.stab(9)
        [(6, 10), (8, 9)]
        >>> tree.stab(23), tree.stab(11), tree.stab(15)
        ([(15, 23)], [], [(12, 15), (15, 23)])
        >>> IntervalTree([]).stab(3)
        []
    """

    def __init__(self, intervals: Iterable[Interval]) -> None:
        items = list(intervals)
        if any(low > high for low, high in items):
            raise ValueError("every interval needs low <= high")
        self._root = _Node(items) if items else None

    def stab(self, point: int) -> list[Interval]:
        """Return the intervals containing ``point``, sorted."""
        found: list[Interval] = []
        node = self._root
        while node is not None:
            if point < node.center:
                found.extend(takewhile(lambda iv: iv[0] <= point, node.by_low))
                node = node.left
            elif point > node.center:
                found.extend(takewhile(lambda iv: iv[1] >= point, node.by_high))
                node = node.right
            else:
                found.extend(node.by_low)
                break
        return sorted(found)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
