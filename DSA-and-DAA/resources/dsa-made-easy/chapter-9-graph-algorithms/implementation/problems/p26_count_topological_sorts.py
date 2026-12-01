"""Number of topological sorts of a DAG (Problem 26).

Problem
-------
How many topological sorts exist for a DAG consisting of **3 stages with 2 independent
vertices each**? (Figure: a chain of three "diamonds": a hub, two independent vertices,
the next hub, two more, ..., so each pair of independent vertices sits between two hubs.)

Solution
--------
The hubs fix the order of the stages, and the two independent vertices of each stage can
appear in either order (``2! = 2``), independently of the other stages:
``2 * 2 * 2 = 2**3 = 8`` topological orders. (If the independent pairs were *not* separated by
hubs, the pairs could interleave and there would be more.)

In general the number of topological sorts is the number of **linear extensions** of the
partial order, which is #P-complete to count. For a DAG with ``V`` vertices the subset
dynamic programme counts them in O(2^V * V): let ``ways(S)`` be the number of ways to
order a set ``S`` of vertices closed under predecessors; then ``ways(S) =
sum(ways(S - {v}))`` over vertices ``v`` of ``S`` with no successor inside ``S``.

``count_topological_sorts`` is the DP (``V <= 20``), ``all_topological_sorts`` enumerates
the orders by backtracking, and ``diamond_chain(k)`` builds the chapter's graph with ``k``
stages (``2**k`` orders).
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Iterator, Mapping
from typing import TypeVar

__all__ = [
    "all_topological_sorts",
    "count_topological_sorts",
    "diamond_chain",
]


V = TypeVar("V", bound=Hashable)


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def diamond_chain(stages: int) -> dict[str, list[str]]:
    """Return a chain of ``stages`` diamonds ``h0 -> {a_i, b_i} -> h_i``.

    Examples:
        >>> sorted(diamond_chain(1).items())
        [('a1', ['h1']), ('b1', ['h1']), ('h0', ['a1', 'b1']), ('h1', [])]
        >>> count_topological_sorts(diamond_chain(3))     # the chapter's graph
        8
    """
    graph: dict[str, list[str]] = {"h0": []}
    for i in range(1, stages + 1):
        graph[f"h{i - 1}"] = [f"a{i}", f"b{i}"]
        graph[f"a{i}"] = [f"h{i}"]
        graph[f"b{i}"] = [f"h{i}"]
        graph[f"h{i}"] = []
    return graph


def count_topological_sorts(graph: Mapping[V, Iterable[V]]) -> int:
    """Return the number of topological orders (0 if the graph has a cycle).

    Examples:
        >>> count_topological_sorts({1: [], 2: [], 3: []})                 # 3! orders
        6
        >>> count_topological_sorts({1: [2], 2: [3], 3: []})               # a chain: only one
        1
        >>> count_topological_sorts({1: [2], 2: [1]})
        0
    """
    nodes = _vertices(graph)
    if len(nodes) > 20:
        raise ValueError("limited to 20 vertices (2^V states)")
    index = {v: i for i, v in enumerate(nodes)}
    predecessors = [0] * len(nodes)  # bit mask of the predecessors of each vertex
    for u, successors in graph.items():
        for v in successors:
            predecessors[index[v]] |= 1 << index[u]
    ways = [0] * (1 << len(nodes))
    ways[0] = 1
    for placed in range(1 << len(nodes)):  # `placed` = set of vertices already ordered
        if ways[placed] == 0:
            continue
        for v in range(len(nodes)):
            if not placed >> v & 1 and predecessors[v] & placed == predecessors[v]:
                ways[placed | 1 << v] += ways[placed]
    return ways[-1]


def all_topological_sorts(graph: Mapping[V, Iterable[V]]) -> Iterator[list[V]]:
    """Yield every topological order (backtracking over the vertices of in-degree 0).

    Examples:
        >>> sorted(all_topological_sorts({"a": ["c"], "b": ["c"], "c": []}))
        [['a', 'b', 'c'], ['b', 'a', 'c']]
    """
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    order: list[V] = []
    remaining = set(nodes)

    def extend() -> Iterator[list[V]]:
        if not remaining:
            yield list(order)
            return
        for v in [x for x in nodes if x in remaining and indegree[x] == 0]:
            remaining.discard(v)
            order.append(v)
            for w in graph.get(v, ()):
                indegree[w] -= 1
            yield from extend()
            for w in graph.get(v, ()):
                indegree[w] += 1
            order.pop()
            remaining.add(v)

    yield from extend()


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
