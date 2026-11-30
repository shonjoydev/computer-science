"""All UNIONs before all FINDs (Problem 8).

Problem
-------
Explain why, if all ``UNION`` operations of a sequence of ``n`` operations are executed
before all ``FIND`` operations, the sequence is guaranteed to take O(n) time.

Answer
------
The claim is true **with path compression** (and false without it). Let the ``u`` unions
(O(1) each, on set names) build any forest of ``n`` elements, then run ``m`` finds, with
``u + m = n``.

* Without compression, a chain of depth ``n - 1`` queried ``m`` times costs
  ``m * (n - 1) = Theta(n^2)`` pointer follows for ``m = n / 2``.
* With path compression, a ``find`` that follows ``k >= 1`` pointers visits the
  nodes ``v_0 .. v_(k-1)`` below the root. The last one already points at the root;
  the other ``k - 1`` nodes pointed at a *non-root* parent and are now pointed at the
  **root**. No union happens any more, so the root never changes and such a node can
  be re-pointed **only once**: at most ``n`` re-pointings in the whole run. Summing,
  the total number of pointers followed is at most ``n + m``, plus O(1) per operation:
  **O(n)** in total, for every forest shape.

(Union by rank alone gives only O(n log n) here; compression is what makes it linear.)

``unions_then_finds_cost``
    Counts the work of a union phase followed by a find phase, with optional
    compression and optional union by height.
``chain_unions`` / ``random_unions``
    Union sequences that build the worst-case chain and random forests.
"""

from __future__ import annotations

import random
from collections.abc import Sequence

__all__ = [
    "chain_unions",
    "random_unions",
    "unions_then_finds_cost",
]


def chain_unions(n: int) -> list[tuple[int, int]]:
    """Return the unions ``(i, i + 1)`` that, on roots and without balancing, build a chain.

    Examples:
        >>> chain_unions(4)
        [(0, 1), (1, 2), (2, 3)]
    """
    return [(i, i + 1) for i in range(n - 1)]


def random_unions(n: int, count: int, rng: random.Random) -> list[tuple[int, int]]:
    """Return ``count`` unions of random distinct roots (``a`` goes under ``b``)."""
    roots = list(range(n))
    unions = []
    for _ in range(min(count, n - 1)):
        a, b = rng.sample(roots, 2)
        unions.append((a, b))
        roots.remove(a)
    return unions


def unions_then_finds_cost(
    n: int,
    unions: Sequence[tuple[int, int]],
    finds: Sequence[int],
    *,
    compress: bool,
    by_height: bool = False,
) -> int:
    """Return the number of parent pointers followed by ``finds`` after ``unions`` on roots.

    ``by_height=True`` links the shorter tree under the taller one (the roles of the two
    arguments may then be swapped); ``compress=True`` points every node of a find path at
    the root.

    Examples:
        >>> n = 100
        >>> chain, queries = chain_unions(n), [0] * n          # query the deepest element
        >>> unions_then_finds_cost(n, chain, queries, compress=False)
        9900
        >>> unions_then_finds_cost(n, chain, queries, compress=True)   # (n - 1) + (m - 1)
        198
        >>> unions_then_finds_cost(n, chain, queries, compress=False, by_height=True)
        100
        >>> forest = random_unions(500, 300, random.Random(3))
        >>> rng = random.Random(4)
        >>> asked = [rng.randrange(500) for _ in range(200)]
        >>> unions_then_finds_cost(500, forest, asked, compress=True) <= 500 + 200
        True
    """
    parent = list(range(n))
    height = [1] * n
    for a, b in unions:
        if by_height and height[a] > height[b]:
            a, b = b, a
        parent[a] = b
        if by_height and height[a] == height[b]:
            height[b] += 1
    follows = 0
    for x in finds:
        root = x
        while parent[root] != root:
            root = parent[root]
            follows += 1
        if compress:
            while parent[x] != root and x != root:
                parent[x], x = root, parent[x]
    return follows


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
