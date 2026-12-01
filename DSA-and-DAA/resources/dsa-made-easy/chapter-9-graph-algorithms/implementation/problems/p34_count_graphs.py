"""Number of simple undirected graphs on n vertices (Problem 34).

Problem
-------
How many simple undirected graphs with ``n`` vertices exist: (a) when the vertices are
**labelled**, and (b) counting **non-isomorphic** graphs (the chapter's title)?

Solution
--------
**(a) Labelled graphs.** An ``n``-vertex graph has ``C(n, 2)`` possible edges, each present or
absent independently: **2 ** C(n, 2)** graphs (1, 2, 8, 64, 1024, ... for ``n = 1, 2, 3, 4, 5``).

**(b) Non-isomorphic graphs.** Isomorphic labelled graphs are related by a permutation of the
vertices, so we count orbits of the symmetric group ``S_n`` acting on the ``2 ** C(n, 2)``
labelled graphs. **Burnside's lemma**: the number of orbits is the average, over the ``n!``
permutations, of the number of graphs the permutation leaves unchanged. A permutation with
cycle lengths ``c_1, ..., c_k`` leaves a graph fixed iff the graph is a union of whole
orbits of vertex *pairs*; there are ``sum floor(c_i / 2) + sum_(i<j) gcd(c_i, c_j)`` such pair
orbits, so ``2 ** (that many)`` fixed graphs. The permutations with the same cycle type
contribute equally and are counted by ``n! / prod(c ** m_c * m_c!)`` (``m_c`` cycles of length
``c``), so only the *partitions* of ``n`` have to be visited. The result is 1, 2, 4, 11, 34,
156, 1044, 12346 for ``n = 1 .. 8``.

``labelled_graphs`` and ``unlabelled_graphs`` give the two counts; ``unlabelled_bruteforce``
checks the second by canonical forms for ``n <= 5``.
"""

from __future__ import annotations

from itertools import combinations, permutations
from math import comb, factorial, gcd, prod

__all__ = [
    "labelled_graphs",
    "unlabelled_bruteforce",
    "unlabelled_graphs",
]


def labelled_graphs(n: int) -> int:
    """Return ``2 ** C(n, 2)``, the number of graphs on the labelled vertices ``1 .. n``.

    Examples:
        >>> [labelled_graphs(n) for n in range(1, 6)]
        [1, 2, 8, 64, 1024]
    """
    return 2 ** comb(n, 2)


def _partitions(n: int, largest: int | None = None):
    largest = n if largest is None else largest
    if n == 0:
        yield []
        return
    for part in range(min(n, largest), 0, -1):
        for rest in _partitions(n - part, part):
            yield [part, *rest]


def unlabelled_graphs(n: int) -> int:
    """Return the number of non-isomorphic simple graphs on ``n`` vertices (Burnside).

    Examples:
        >>> [unlabelled_graphs(n) for n in range(1, 9)]
        [1, 2, 4, 11, 34, 156, 1044, 12346]
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    total = 0
    for cycles in _partitions(n):
        multiplicity: dict[int, int] = {}
        for c in cycles:
            multiplicity[c] = multiplicity.get(c, 0) + 1
        permutations_of_type = factorial(n) // prod(
            c**m * factorial(m) for c, m in multiplicity.items()
        )
        pair_orbits = sum(c // 2 for c in cycles) + sum(
            gcd(cycles[i], cycles[j]) for i in range(len(cycles)) for j in range(i)
        )
        total += permutations_of_type * 2**pair_orbits
    return total // factorial(n)


def unlabelled_bruteforce(n: int) -> int:
    """Count the non-isomorphic graphs directly: canonical form = smallest relabelled edge mask.

    Examples:
        >>> [unlabelled_bruteforce(n) for n in range(1, 5)]
        [1, 2, 4, 11]
    """
    if n > 5:
        raise ValueError("limited to n <= 5")
    pairs = list(combinations(range(n), 2))
    index = {pair: i for i, pair in enumerate(pairs)}
    relabellings = [
        [index[tuple(sorted((p[a], p[b])))] for a, b in pairs] for p in permutations(range(n))
    ]
    canonical = set()
    for mask in range(1 << len(pairs)):
        edges = [i for i in range(len(pairs)) if mask >> i & 1]
        canonical.add(min(sum(1 << r[i] for i in edges) for r in relabellings))
    return len(canonical)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
