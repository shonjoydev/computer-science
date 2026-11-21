"""Segment tree: range queries with point updates.

Problem
-------
Given an array, answer many "combine the values in positions ``lo..hi``" queries
(sum, minimum, maximum, ...) while individual values are also updated. Storing
prefix sums makes queries O(1) but updates O(n); scanning the array makes
updates O(1) but queries O(n). A segment tree balances both at O(log n).

Solution
--------
``SegmentTree``
    A height-balanced binary tree with a static shape. The root covers the whole
    array ``[0, n - 1]``; a node covering ``[i, j]`` with ``i < j`` has the
    children ``[i, m]`` and ``[m + 1, j]`` for ``m = (i + j) // 2``, and a leaf
    covers a single element. Each node stores the combination of its interval.
    The tree lives in an array (node ``p`` has the children ``2p`` and
    ``2p + 1``).

    * building: O(n) time, O(n) space;
    * ``query(lo, hi)``: O(log n); intervals fully inside the query are used
      whole, partially overlapping ones are split;
    * ``update(index, value)``: O(log n); only the nodes on the path from the
      leaf to the root are recomputed.

    ``combine`` must be associative and ``identity`` its neutral element
    (``operator.add`` and ``0`` for sums, ``min`` and ``float("inf")`` for
    minima, ...).
"""

from __future__ import annotations

import operator
from collections.abc import Callable, Sequence
from typing import TypeVar

__all__ = [
    "SegmentTree",
]


T = TypeVar("T")


class SegmentTree:
    """Range-combine queries and point updates over a fixed-length sequence.

    Examples:
        >>> sums = SegmentTree([2, 4, 5, 7, 9, 11])
        >>> sums.query(1, 3), sums.query(0, 5), sums.query(4, 4)
        (16, 38, 9)
        >>> sums.update(2, 10)
        >>> sums.query(1, 3)
        21
        >>> minima = SegmentTree([5, 2, 8, 1, 9], combine=min, identity=float("inf"))
        >>> minima.query(0, 2), minima.query(2, 4)
        (2, 1)
        >>> SegmentTree([1, 2, 3]).query(2, 1)
        Traceback (most recent call last):
            ...
        ValueError: invalid range
    """

    def __init__(
        self,
        values: Sequence,
        combine: Callable = operator.add,
        identity=0,
    ) -> None:
        if len(values) == 0:
            raise ValueError("a segment tree needs at least one value")
        self._n = len(values)
        self._combine = combine
        self._identity = identity
        self._tree = [identity] * (4 * self._n)
        self._build(1, 0, self._n - 1, values)

    def _build(self, node: int, lo: int, hi: int, values: Sequence) -> None:
        if lo == hi:
            self._tree[node] = values[lo]
            return
        mid = (lo + hi) // 2
        self._build(2 * node, lo, mid, values)
        self._build(2 * node + 1, mid + 1, hi, values)
        self._tree[node] = self._combine(self._tree[2 * node], self._tree[2 * node + 1])

    def query(self, lo: int, hi: int):
        """Combine the values at positions ``lo..hi`` (inclusive) in O(log n)."""
        if not 0 <= lo <= hi < self._n:
            raise ValueError("invalid range")
        return self._query(1, 0, self._n - 1, lo, hi)

    def _query(self, node: int, node_lo: int, node_hi: int, lo: int, hi: int):
        if hi < node_lo or node_hi < lo:  # disjoint
            return self._identity
        if lo <= node_lo and node_hi <= hi:  # fully covered
            return self._tree[node]
        mid = (node_lo + node_hi) // 2
        return self._combine(
            self._query(2 * node, node_lo, mid, lo, hi),
            self._query(2 * node + 1, mid + 1, node_hi, lo, hi),
        )

    def update(self, index: int, value) -> None:
        """Set the value at ``index`` in O(log n)."""
        if not 0 <= index < self._n:
            raise IndexError("index out of range")
        self._update(1, 0, self._n - 1, index, value)

    def _update(self, node: int, lo: int, hi: int, index: int, value) -> None:
        if lo == hi:
            self._tree[node] = value
            return
        mid = (lo + hi) // 2
        if index <= mid:
            self._update(2 * node, lo, mid, index, value)
        else:
            self._update(2 * node + 1, mid + 1, hi, index, value)
        self._tree[node] = self._combine(self._tree[2 * node], self._tree[2 * node + 1])


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
