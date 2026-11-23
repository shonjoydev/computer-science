"""Priority queue applications: Huffman coding and Dijkstra's algorithm.

Problem
-------
Two of the applications of Section 7.3 shown with working code.

* **Huffman coding** (data compression). Given symbol frequencies, build a
  prefix code that minimises the total encoded length: frequent symbols get short
  codes.
* **Dijkstra's algorithm** (shortest paths). Given a weighted graph with
  non-negative weights, find the shortest distance from a source to every node.

Solutions
---------
``huffman_codes``
    Put every symbol into a min-heap by frequency. Repeatedly remove the two
    least frequent nodes and push a new node whose frequency is their sum; after
    ``k - 1`` merges one tree is left. Walking from the root, ``0`` for the left
    and ``1`` for the right child spells each symbol's code. ``k`` symbols cost
    O(k log k). A counter breaks ties, so equal frequencies never compare the
    tree nodes.
``dijkstra``
    Keep a min-heap of ``(distance, node)``. Pop the closest unfinished node and
    relax its edges, pushing improved distances. Stale heap entries are skipped
    on removal (lazy deletion), which replaces ``decrease-key``. O((V + E) log V).
"""

from __future__ import annotations

import heapq
import itertools
from collections.abc import Hashable, Mapping

__all__ = [
    "dijkstra",
    "huffman_codes",
]


def huffman_codes(frequencies: Mapping[str, int]) -> dict[str, str]:
    """Return a Huffman prefix code (symbol -> bit string) for the given frequencies.

    A single symbol gets the code ``"0"``; an empty mapping gives an empty code.

    Examples:
        >>> freq = {"a": 5, "b": 9, "c": 12, "d": 13, "e": 16, "f": 45}
        >>> codes = huffman_codes(freq)
        >>> sum(freq[s] * len(codes[s]) for s in freq)   # optimal total length
        224
        >>> len(codes["f"]), sorted(len(codes[s]) for s in "abcde")
        (1, [3, 3, 3, 4, 4])
        >>> huffman_codes({"x": 7}), huffman_codes({})
        ({'x': '0'}, {})
    """
    counter = itertools.count()
    # a heap item is (frequency, tie-breaker, tree); a tree is a symbol or a (left, right) pair
    heap = [(count, next(counter), symbol) for symbol, count in frequencies.items()]
    heapq.heapify(heap)
    if not heap:
        return {}
    if len(heap) == 1:
        return {heap[0][2]: "0"}
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        heapq.heappush(heap, (first[0] + second[0], next(counter), (first[2], second[2])))
    codes: dict[str, str] = {}
    stack = [(heap[0][2], "")]
    while stack:
        tree, prefix = stack.pop()
        if isinstance(tree, tuple):
            stack.append((tree[1], prefix + "1"))
            stack.append((tree[0], prefix + "0"))
        else:
            codes[tree] = prefix
    return codes


def dijkstra(
    graph: Mapping[Hashable, Mapping[Hashable, float]], source: Hashable
) -> dict[Hashable, float]:
    """Return the shortest distance from ``source`` to every reachable node.

    ``graph[u][v]`` is the weight of the edge ``u -> v`` (non-negative).

    Raises:
        ValueError: If an edge has a negative weight.

    Examples:
        >>> graph = {"A": {"B": 7, "C": 9, "F": 14}, "B": {"A": 7, "C": 10, "D": 15},
        ...          "C": {"A": 9, "B": 10, "D": 11, "F": 2}, "D": {"B": 15, "C": 11, "E": 6},
        ...          "E": {"D": 6, "F": 9}, "F": {"A": 14, "C": 2, "E": 9}}
        >>> distances = dijkstra(graph, "A")
        >>> [distances[node] for node in "ABCDEF"]
        [0, 7, 9, 20, 20, 11]
        >>> dijkstra({"A": {}, "B": {}}, "A")
        {'A': 0}
    """
    distances: dict[Hashable, float] = {source: 0}
    heap: list[tuple[float, int, Hashable]] = [(0, 0, source)]
    counter = itertools.count(1)
    done: set[Hashable] = set()
    while heap:
        distance, _, node = heapq.heappop(heap)
        if node in done:  # a stale entry: a shorter path was already finalised
            continue
        done.add(node)
        for neighbour, weight in graph.get(node, {}).items():
            if weight < 0:
                raise ValueError("Dijkstra's algorithm needs non-negative weights")
            candidate = distance + weight
            if candidate < distances.get(neighbour, float("inf")):
                distances[neighbour] = candidate
                heapq.heappush(heap, (candidate, next(counter), neighbour))
    return distances


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
