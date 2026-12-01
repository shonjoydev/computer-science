"""Planar graphs and Euler's formula (Problems 47 and 48).

Problem
-------
* Problem 47: discuss planar graphs: a graph is **planar** if it can be drawn in the plane
  without two edges crossing (they may meet only at a common vertex). Any such drawing is a
  *plane embedding*; it divides the plane into **faces** (regions, including the outer one).
* Problem 48: how many faces does a plane drawing of ``K_(2,3)`` have?

Facts
-----
* **Euler's formula.** For a connected plane graph ``V - E + F = 2``; with ``C`` components,
  ``V - E + F = 1 + C``.
* For a simple planar graph with ``V >= 3``: ``E <= 3V - 6``; if it also has **no triangles**
  (e.g. bipartite), ``E <= 2V - 4``. (The original notes wrote these as equalities, but
  they are upper bounds: a tree is planar with ``E = V - 1``.) Every simple planar graph
  has a vertex of degree at most 5.
* **Kuratowski / Wagner**: a graph is planar **iff** it contains no subdivision of ``K_5`` or
  ``K_(3,3)`` (equivalently, no ``K_5`` or ``K_(3,3)`` minor). The bounds above are only
  *necessary* conditions: ``K_(3,3)`` has ``E = 9 <= 2V - 4 = 8`` is false, so it fails the
  bipartite bound, but the Petersen graph (``E = 15 <= 24``) passes the bound and is still
  non-planar.

Problem 48: ``V = 2 + 3 = 5``, ``E = 2 * 3 = 6``, so ``F = 2 - V + E = 3``.

Solutions
---------
``euler_faces`` and ``planar_edge_bound`` are the formulas. A planarity *test* by brute
force is also given, to make the notions concrete: a **rotation system** (the cyclic order of
the neighbours around every vertex) describes an embedding on some surface, and its faces
are found by tracing darts; a connected graph is planar iff some rotation system has
``V - E + F = 2``. ``planar_embedding_faces`` searches all rotation systems (``prod (deg - 1)!``
of them, limited to a couple of million) and ``is_planar_bruteforce`` applies it to each
component. (Linear-time planarity algorithms of Hopcroft-Tarjan and Boyer-Myrvold exist;
they are far more intricate.)
"""

from __future__ import annotations

from itertools import permutations, product
from math import prod

__all__ = [
    "euler_faces",
    "is_planar_bruteforce",
    "planar_edge_bound",
    "planar_embedding_faces",
]


def euler_faces(v: int, e: int, components: int = 1) -> int:
    """Return the number of faces of a plane graph: ``F = E - V + 1 + C`` (Euler's formula).

    Examples:
        >>> euler_faces(5, 6)                        # K_(2,3): Problem 48
        3
        >>> euler_faces(4, 6), euler_faces(4, 3)     # K4 and a tree (one outer face)
        (4, 1)
    """
    return e - v + 1 + components


def planar_edge_bound(v: int, triangle_free: bool = False) -> int:
    """Return the maximum number of edges of a simple planar graph with ``v`` vertices.

    Examples:
        >>> [planar_edge_bound(v) for v in range(1, 7)]
        [0, 1, 3, 6, 9, 12]
        >>> planar_edge_bound(6, triangle_free=True)
        8
    """
    if v < 3:
        return v * (v - 1) // 2
    return 2 * v - 4 if triangle_free else 3 * v - 6


def _components(graph: dict[int, list[int]]) -> list[list[int]]:
    seen: set[int] = set()
    parts = []
    for root in graph:
        if root in seen:
            continue
        seen.add(root)
        part, stack = [root], [root]
        while stack:
            u = stack.pop()
            for v in graph[u]:
                if v not in seen:
                    seen.add(v)
                    part.append(v)
                    stack.append(v)
        parts.append(part)
    return parts


def _faces(rotation: dict[int, list[int]]) -> int:
    position = {u: {v: i for i, v in enumerate(order)} for u, order in rotation.items()}
    visited: set[tuple[int, int]] = set()
    faces = 0
    for u, neighbours in rotation.items():
        for v in neighbours:
            if (u, v) in visited:
                continue
            faces += 1
            a, b = u, v
            while (a, b) not in visited:  # follow the face boundary
                visited.add((a, b))
                order = rotation[b]
                a, b = b, order[(position[b][a] + 1) % len(order)]
    return faces


def planar_embedding_faces(graph: dict[int, list[int]]) -> int | None:
    """Return the face count of a plane embedding of a *connected* graph (None: non-planar).

    Examples:
        >>> k23 = {0: [2, 3, 4], 1: [2, 3, 4], 2: [0, 1], 3: [0, 1], 4: [0, 1]}
        >>> planar_embedding_faces(k23)              # Problem 48
        3
        >>> k5 = {u: [v for v in range(5) if v != u] for u in range(5)}
        >>> planar_embedding_faces(k5) is None
        True
    """
    vertices = list(graph)
    edges = sum(len(graph[v]) for v in vertices) // 2
    target = edges - len(vertices) + 2
    choices = []
    for v in vertices:
        first, *rest = graph[v] or [None]
        choices.append(
            [[first, *order] if first is not None else [] for order in permutations(rest)]
        )
    if prod(len(c) for c in choices) > 3_000_000:
        raise ValueError("too many rotation systems to try")
    for system in product(*choices):
        if _faces(dict(zip(vertices, system))) == target:
            return target
    return None


def is_planar_bruteforce(graph: dict[int, list[int]]) -> bool:
    """Return True if every component of the simple undirected graph is planar (small graphs).

    Examples:
        >>> k4 = {u: [v for v in range(4) if v != u] for u in range(4)}
        >>> k33 = {u: [3, 4, 5] for u in range(3)} | {u: [0, 1, 2] for u in range(3, 6)}
        >>> is_planar_bruteforce(k4), is_planar_bruteforce(k33)
        (True, False)
    """
    for part in _components(graph):
        sub = {v: list(graph[v]) for v in part}
        if len(part) >= 2 and planar_embedding_faces(sub) is None:
            return False
    return True


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
