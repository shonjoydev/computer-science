"""Euler circuits and paths (Problem 17).

Problem
-------
An **Euler circuit** is a closed walk that uses every edge exactly once; an **Euler path**
is an open one. Decide whether a graph has one and construct it.

Conditions
----------
* **Undirected graph**: a circuit exists iff all edges lie in one connected component and
  **every vertex has even degree**; a path exists iff exactly **zero or two** vertices have
  odd degree (a path then starts and ends at the odd ones). A self-loop adds 2 to the degree.
* **Directed graph**: a circuit exists iff all edges lie in one (weakly) connected
  component and **in-degree = out-degree** at every vertex; a path iff exactly one vertex
  has out - in = 1 (the start) and exactly one has in - out = 1 (the end).

(The chapter's example, with the circuit ``0 1 3 4 1 2 3 5 4 2 0``, is a *directed*
graph; "every vertex has an even number of neighbours" is the undirected condition.)

Solution
--------
**Hierholzer's algorithm**: walk along unused edges from the start, pushing vertices on a
stack, until stuck (necessarily back at the start); then pop vertices to the output while
they have no unused edge, resuming walks from vertices that still do. The popped sequence,
reversed, is the circuit. Every edge is used once: **O(E)**. Edges are given as a list
``[(u, v), ...]`` so parallel edges (Koenigsberg's bridges) are allowed.

``euler_circuit`` and ``euler_path`` return the vertex sequence or ``None``;
``is_euler_trail`` verifies a sequence.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Hashable, Sequence
from itertools import pairwise

__all__ = [
    "euler_circuit",
    "euler_path",
    "is_euler_trail",
]


_Edge = tuple[Hashable, Hashable]


def _hierholzer(edges: Sequence[_Edge], directed: bool, start: Hashable) -> list[Hashable] | None:
    adjacency: dict[Hashable, list[tuple[Hashable, int]]] = defaultdict(list)
    for i, (u, v) in enumerate(edges):
        adjacency[u].append((v, i))
        if not directed:
            adjacency[v].append((u, i))
    used = [False] * len(edges)
    pointer: dict[Hashable, int] = defaultdict(int)
    stack = [start]
    trail: list[Hashable] = []
    while stack:
        u = stack[-1]
        options = adjacency[u]
        while pointer[u] < len(options) and used[options[pointer[u]][1]]:
            pointer[u] += 1
        if pointer[u] < len(options):
            v, i = options[pointer[u]]
            used[i] = True
            pointer[u] += 1
            stack.append(v)
        else:
            trail.append(stack.pop())
    trail.reverse()
    return trail if len(trail) == len(edges) + 1 else None  # None: edges in several components


def _degrees(edges: Sequence[_Edge], directed: bool) -> tuple[dict, dict]:
    out_degree: dict[Hashable, int] = defaultdict(int)
    in_degree: dict[Hashable, int] = defaultdict(int)
    for u, v in edges:
        out_degree[u] += 1
        in_degree[v] += 1
        if not directed:
            out_degree[v] += 1
            in_degree[u] += 1
    return out_degree, in_degree


def euler_circuit(edges: Sequence[_Edge], directed: bool = False) -> list[Hashable] | None:
    """Return an Euler circuit as a closed vertex sequence, or None if none exists.

    Examples:
        >>> directed = [(0, 1), (1, 3), (1, 2), (2, 0), (2, 3),
        ...             (3, 4), (3, 5), (4, 1), (4, 2), (5, 4)]
        >>> circuit = euler_circuit(directed, directed=True)
        >>> len(circuit), circuit[0] == circuit[-1], is_euler_trail(directed, circuit, True)
        (11, True, True)
        >>> k5 = [(a, b) for a in range(5) for b in range(a + 1, 5)]       # every degree is 4
        >>> is_euler_trail(k5, euler_circuit(k5), False)
        True
        >>> euler_circuit([(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]) is None   # two odd vertices
        True
        >>> euler_circuit([(0, 1), (1, 0), (2, 3), (3, 2)]) is None           # two components
        True
    """
    if not edges:
        return []
    out_degree, in_degree = _degrees(edges, directed)
    if directed:
        if any(out_degree[v] != in_degree[v] for v in set(out_degree) | set(in_degree)):
            return None
    elif any(d % 2 for d in out_degree.values()):
        return None
    return _hierholzer(edges, directed, edges[0][0])


def euler_path(edges: Sequence[_Edge], directed: bool = False) -> list[Hashable] | None:
    """Return an Euler path (or circuit) as a vertex sequence, or None if none exists.

    Examples:
        >>> euler_path([(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)])     # starts at an odd vertex
        [0, 1, 2, 3, 0, 2]
        >>> koenigsberg = [("A", "B"), ("A", "B"), ("A", "C"), ("A", "C"), ("A", "D"),
        ...                ("B", "D"), ("C", "D")]
        >>> euler_path(koenigsberg) is None, euler_circuit(koenigsberg) is None
        (True, True)
    """
    if not edges:
        return []
    out_degree, in_degree = _degrees(edges, directed)
    nodes = set(out_degree) | set(in_degree)
    if directed:
        starts = [v for v in nodes if out_degree[v] - in_degree[v] == 1]
        ends = [v for v in nodes if in_degree[v] - out_degree[v] == 1]
        balanced = all(abs(out_degree[v] - in_degree[v]) <= 1 for v in nodes)
        if not balanced or len(starts) != len(ends) or len(starts) > 1:
            return None
        start = starts[0] if starts else edges[0][0]
    else:
        odd = [v for v in nodes if out_degree[v] % 2]
        if len(odd) not in (0, 2):
            return None
        start = odd[0] if odd else edges[0][0]
    return _hierholzer(edges, directed, start)


def _edge_key(a: Hashable, b: Hashable, directed: bool) -> tuple | frozenset:
    """Return a comparable key for the edge ``a - b`` (ordered if directed, else unordered)."""
    if directed:
        return (a, b)
    if a == b:  # a self-loop: frozenset((a, a)) would collapse to a 1-element set anyway
        return (a,)
    return frozenset((a, b))


def is_euler_trail(edges: Sequence[_Edge], trail: Sequence[Hashable], directed: bool) -> bool:
    """Return True if ``trail`` uses every edge exactly once, in order.

    Examples:
        >>> line = [(0, 1), (1, 2)]
        >>> is_euler_trail(line, [0, 1, 2], True), is_euler_trail(line, [0, 1], True)
        (True, False)
    """
    if len(trail) != len(edges) + 1:
        return False
    remaining = [_edge_key(u, v, directed) for u, v in edges]
    for a, b in pairwise(trail):
        step = _edge_key(a, b, directed)
        if step not in remaining:
            return False
        remaining.remove(step)
    return not remaining


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
