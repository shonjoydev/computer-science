"""Complete bipartite graphs and matchings (Problems 44, 45 and 46).

Problem
-------
* Problem 44: how many edges does the complete bipartite graph ``K_(m,n)`` have?
* Problem 45: if ``K_(m,n)`` is ``d``-regular, what is the relation between ``m`` and ``n``?
* Problem 46: what is the maximum number of edges in a matching of a bipartite graph with
  ``n`` vertices in total?

Solutions
---------
**44.** Every one of the ``m`` vertices of ``V1`` is joined to every one of the ``n`` vertices of
``V2``: **m * n** edges.

**45.** A vertex of ``V1`` has degree ``n`` and a vertex of ``V2`` has degree ``m``. Regular
means all degrees are equal, so ``m = n = d``: only the balanced ``K_(d,d)`` is regular.

**46.** Each edge of a matching uses two different vertices (one from each side), so a
matching has at most ``floor(n / 2)`` edges. More precisely it has at most
``min(|V1|, |V2|)`` edges, and the bound ``floor(n / 2)`` is reached by the balanced
``K_(floor(n/2), ceil(n/2))``, where a perfect (or near-perfect) matching exists.

``complete_bipartite`` builds ``K_(m,n)``; ``edge_count``, ``regular_degree`` and
``max_matching_edges`` are the three answers; ``matching_size`` computes a maximum
matching by augmenting paths to confirm them.
"""

from __future__ import annotations

__all__ = [
    "complete_bipartite",
    "edge_count",
    "matching_size",
    "max_matching_edges",
    "regular_degree",
]


def complete_bipartite(m: int, n: int) -> dict[str, list[str]]:
    """Return ``K_(m,n)`` as ``{left vertex: [right vertices]}``.

    Examples:
        >>> complete_bipartite(2, 3)
        {'L0': ['R0', 'R1', 'R2'], 'L1': ['R0', 'R1', 'R2']}
    """
    right = [f"R{j}" for j in range(n)]
    return {f"L{i}": list(right) for i in range(m)}


def edge_count(m: int, n: int) -> int:
    """Return the number of edges of ``K_(m,n)`` (Problem 44).

    Examples:
        >>> edge_count(3, 4), sum(map(len, complete_bipartite(3, 4).values()))
        (12, 12)
    """
    return m * n


def regular_degree(m: int, n: int) -> int | None:
    """Return ``d`` if ``K_(m,n)`` is ``d``-regular (only when ``m == n``), else None (Problem 45).

    Examples:
        >>> regular_degree(3, 3), regular_degree(2, 3), regular_degree(0, 0)
        (3, None, 0)
    """
    return m if m == n else None


def max_matching_edges(n: int) -> int:
    """Return the largest possible matching of a bipartite graph with ``n`` vertices (Problem 46).

    Examples:
        >>> [max_matching_edges(n) for n in range(8)]
        [0, 0, 1, 1, 2, 2, 3, 3]
    """
    return n // 2


def matching_size(graph: dict[str, list[str]]) -> int:
    """Return the size of a maximum matching of ``{left: [right, ...]}`` (augmenting paths).

    Examples:
        >>> matching_size(complete_bipartite(3, 5)), matching_size(complete_bipartite(4, 4))
        (3, 4)
        >>> all(matching_size(complete_bipartite(n // 2, n - n // 2)) == max_matching_edges(n)
        ...     for n in range(2, 12))
        True
    """
    match_right: dict[str, str] = {}

    def augment(u: str, seen: set[str]) -> bool:
        for v in graph[u]:
            if v in seen:
                continue
            seen.add(v)
            if v not in match_right or augment(match_right[v], seen):
                match_right[v] = u
                return True
        return False

    return sum(augment(u, set()) for u in graph)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
