"""Graph representations: adjacency matrix, adjacency list and adjacency set.

Problem
-------
Store a graph with ``V`` vertices (the integers ``0 .. V - 1``) and ``E`` edges so that
the operations an algorithm needs are fast: add an edge, ask whether an edge exists,
list the neighbours of a vertex.

Solutions
---------
Three classes share one interface (``add_edge``, ``has_edge``, ``weight``,
``neighbors``, ``degree``, ``edges``, ``to_adjacency_dict``), differing in cost:

==================  ============  ==============  ==================  ==============
Class               Space         ``has_edge``    ``neighbors(u)``    ``add_edge``
==================  ============  ==============  ==================  ==============
``AdjacencyMatrixGraph``  O(V^2)  O(1)            O(V)                O(1)
``AdjacencyListGraph``    O(V+E)  O(deg(u))       O(deg(u))           O(1)
``AdjacencySetGraph``     O(V+E)  O(1) average    O(deg(u))           O(1) average
==================  ============  ==============  ==================  ==============

* Every edge has a weight (``1.0`` by default); a missing edge is ``None`` in the
  matrix, so an edge of weight ``0`` is a real edge (``Adj[u][v] == 0`` is *not* "absent").
* An undirected edge is stored in both directions but counted once in ``num_edges``.
* The matrix and the set graph are **simple**: adding an existing edge only updates its
  weight and returns ``False``. The list graph appends blindly in O(1) and therefore
  allows **parallel edges** (a multigraph); it returns ``True`` every time.
* The "adjacency set" keeps a hash map ``neighbour -> weight`` per vertex, so weights
  fit in the same structure.

Choose the matrix for dense graphs or when ``has_edge`` dominates, the list for sparse
graphs and traversals (DFS and BFS are O(V + E) on it but O(V^2) on a matrix), and the
set when you need both a compact structure and O(1) edge tests.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator

__all__ = [
    "AdjacencyListGraph",
    "AdjacencyMatrixGraph",
    "AdjacencySetGraph",
    "Graph",
]


class Graph(ABC):
    """Common interface and bookkeeping of the three representations.

    Raises:
        ValueError: If the number of vertices is negative.
        IndexError: If an operation names a vertex outside ``0 .. n - 1``.
    """

    def __init__(self, n: int, directed: bool = False) -> None:
        if n < 0:
            raise ValueError("the number of vertices must be non-negative")
        self.n = n
        self.directed = directed
        self.num_edges = 0

    def _check(self, *vertices: int) -> None:
        for v in vertices:
            if not 0 <= v < self.n:
                raise IndexError(f"vertex {v} is out of range")

    def add_edge(self, u: int, v: int, weight: float = 1.0) -> bool:
        """Add the edge ``u -> v`` (and ``v -> u`` if undirected); return True if it is new."""
        self._check(u, v)
        is_new = self._insert(u, v, weight)
        if not self.directed and u != v:
            self._insert(v, u, weight)
        if is_new:
            self.num_edges += 1
        return is_new

    @abstractmethod
    def _insert(self, u: int, v: int, weight: float) -> bool: ...

    @abstractmethod
    def weight(self, u: int, v: int) -> float | None:
        """Return the weight of the edge ``u -> v`` or ``None`` if it does not exist."""

    @abstractmethod
    def _out(self, u: int) -> list[tuple[int, float]]: ...

    def has_edge(self, u: int, v: int) -> bool:
        """Return True if the edge ``u -> v`` exists."""
        self._check(u, v)
        return self.weight(u, v) is not None

    def neighbors(self, u: int) -> list[int]:
        """Return the vertices reachable from ``u`` by one edge."""
        self._check(u)
        return [v for v, _ in self._out(u)]

    def degree(self, u: int) -> int:
        """Return the out-degree of ``u`` (the degree, for undirected graphs)."""
        self._check(u)
        return len(self._out(u))

    def edges(self) -> Iterator[tuple[int, int, float]]:
        """Yield every edge once as ``(u, v, weight)`` (``u <= v`` for undirected graphs)."""
        for u in range(self.n):
            for v, w in self._out(u):
                if self.directed or u <= v:
                    yield (u, v, w)

    def to_adjacency_dict(self) -> dict[int, list[int]]:
        """Return the graph as ``{vertex: [neighbours]}``, the input of the algorithms."""
        return {u: self.neighbors(u) for u in range(self.n)}


class AdjacencyMatrixGraph(Graph):
    """A ``V x V`` table; ``None`` marks a missing edge.

    Examples:
        >>> g = AdjacencyMatrixGraph(4, directed=True)     # A=0, B=1, C=2, D=3
        >>> for u, v in [(0, 1), (0, 3), (1, 2), (2, 0), (2, 3)]:
        ...     _ = g.add_edge(u, v)
        >>> [[int(g.has_edge(u, v)) for v in range(4)] for u in range(4)]
        [[0, 1, 0, 1], [0, 0, 1, 0], [1, 0, 0, 1], [0, 0, 0, 0]]
        >>> g.num_edges, g.add_edge(0, 1, 5.0), g.weight(0, 1)   # simple: an update, not a new edge
        (5, False, 5.0)
        >>> g.add_edge(0, 4)
        Traceback (most recent call last):
            ...
        IndexError: vertex 4 is out of range
    """

    def __init__(self, n: int, directed: bool = False) -> None:
        super().__init__(n, directed)
        self._matrix: list[list[float | None]] = [[None] * n for _ in range(n)]

    def _insert(self, u: int, v: int, weight: float) -> bool:
        is_new = self._matrix[u][v] is None
        self._matrix[u][v] = weight
        return is_new

    def weight(self, u: int, v: int) -> float | None:
        self._check(u, v)
        return self._matrix[u][v]

    def _out(self, u: int) -> list[tuple[int, float]]:
        return [(v, w) for v, w in enumerate(self._matrix[u]) if w is not None]


class AdjacencyListGraph(Graph):
    """An array of lists of ``(neighbour, weight)``; parallel edges are allowed.

    Examples:
        >>> g = AdjacencyListGraph(4)
        >>> for u, v in [(0, 1), (0, 3), (1, 2), (2, 3)]:
        ...     _ = g.add_edge(u, v)
        >>> g.to_adjacency_dict()
        {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
        >>> g.degree(0), g.num_edges
        (2, 4)
        >>> g.add_edge(0, 1), g.degree(0), g.num_edges    # a parallel edge is accepted
        (True, 3, 5)
        >>> sorted(g.edges())[:2]
        [(0, 1, 1.0), (0, 1, 1.0)]
    """

    def __init__(self, n: int, directed: bool = False) -> None:
        super().__init__(n, directed)
        self._adj: list[list[tuple[int, float]]] = [[] for _ in range(n)]

    def _insert(self, u: int, v: int, weight: float) -> bool:
        self._adj[u].append((v, weight))
        return True

    def weight(self, u: int, v: int) -> float | None:
        self._check(u, v)
        for neighbour, w in self._adj[u]:
            if neighbour == v:
                return w
        return None

    def _out(self, u: int) -> list[tuple[int, float]]:
        return list(self._adj[u])


class AdjacencySetGraph(Graph):
    """Per-vertex hash maps ``neighbour -> weight``: O(1) edge tests, O(V + E) space.

    Examples:
        >>> g = AdjacencySetGraph(5)
        >>> for u, v, w in [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 5)]:
        ...     _ = g.add_edge(u, v, w)
        >>> g.has_edge(2, 1), g.has_edge(2, 3), g.weight(1, 2)
        (True, False, 2)
        >>> sorted(g.neighbors(1)), g.degree(4)
        ([0, 2, 3], 0)
        >>> g.add_edge(1, 0, 9), g.weight(0, 1), g.num_edges      # undirected update
        (False, 9, 4)
    """

    def __init__(self, n: int, directed: bool = False) -> None:
        super().__init__(n, directed)
        self._adj: list[dict[int, float]] = [{} for _ in range(n)]

    def _insert(self, u: int, v: int, weight: float) -> bool:
        is_new = v not in self._adj[u]
        self._adj[u][v] = weight
        return is_new

    def weight(self, u: int, v: int) -> float | None:
        self._check(u, v)
        return self._adj[u].get(v)

    def _out(self, u: int) -> list[tuple[int, float]]:
        return list(self._adj[u].items())


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
