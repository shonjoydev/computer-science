"""Bipartite matching and the marriage problem (Problems 42 and 43).

Problem
-------
A graph is **bipartite** if its vertices split into two sets ``V1`` and ``V2`` so that every
edge joins a vertex of ``V1`` to one of ``V2`` (equivalently: it has no odd cycle). A
**matching** is a set of edges no two of which share a vertex; a **maximum matching** has the
most edges, and a **perfect** matching covers every vertex.

* Problem 42: explain bipartite matching and compute a maximum matching.
* Problem 43: the **marriage problem**: ``M`` men and ``N`` women, and a list of which man
  and woman are compatible; can everybody (every man) be married to a compatible partner?
  Model it as a bipartite graph with men on one side, women on the other and an edge for
  each compatible pair; the question is whether a matching covering all men exists.

Solutions
---------
``bipartition``
    BFS 2-colouring: colour a vertex, give its neighbours the opposite colour, and fail on
    an edge between equal colours (an odd cycle). O(V + E).
``maximum_matching`` (Kuhn's augmenting-path algorithm, O(V * E))
    Repeatedly look for an **augmenting path**: an alternating path from an unmatched
    left vertex to an unmatched right vertex that uses non-matching, matching,
    non-matching, ... edges. Flipping the edges along it enlarges the matching by one;
    when no augmenting path exists the matching is maximum (Berge's theorem). (The
    chapter calls this the "Hungarian algorithm"; that name belongs to the *weighted*
    assignment problem. This is Kuhn's algorithm, i.e. Ford-Fulkerson on a unit-capacity
    network.)
``hopcroft_karp`` (O(E sqrt(V)))
    Finds a maximal set of shortest augmenting paths per phase (BFS layers, then DFS),
    needing only O(sqrt(V)) phases.
``hall_violator`` / ``arrange_marriages`` (Problem 43)
    **Hall's theorem**: every man can be matched iff every set ``S`` of men has at least
    ``|S|`` compatible women, ``|N(S)| >= |S|``. ``arrange_marriages`` returns a matching
    covering all men or a violating set explaining why not (brute force over subsets,
    for up to 15 men).

A bipartite graph is given as ``{left vertex: [right vertices]}``.
"""

# cspell:ignore hopcroft

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from itertools import combinations

__all__ = [
    "arrange_marriages",
    "bipartition",
    "hall_violator",
    "hopcroft_karp",
    "maximum_matching",
]


_INFINITY = float("inf")


def _undirected_adjacency(
    graph: Mapping[Hashable, Iterable[Hashable]],
) -> dict[Hashable, set[Hashable]]:
    """Return a symmetric adjacency map, including vertices that only occur as neighbours."""
    adjacency: dict[Hashable, set[Hashable]] = {v: set() for v in graph}
    for u, neighbours in graph.items():
        for v in neighbours:
            adjacency.setdefault(v, set())
            adjacency[u].add(v)
            adjacency[v].add(u)
    return adjacency


def _colour_component(
    adjacency: Mapping[Hashable, set[Hashable]], root: Hashable, colour: dict[Hashable, int]
) -> bool:
    """BFS-colour the component of ``root``; return False if it contains an odd cycle."""
    colour[root] = 0
    queue = deque([root])
    while queue:
        u = queue.popleft()
        for v in sorted(adjacency[u], key=repr):
            if v not in colour:
                colour[v] = 1 - colour[u]
                queue.append(v)
            elif colour[v] == colour[u]:
                return False
    return True


def bipartition(graph: Mapping[Hashable, Iterable[Hashable]]) -> dict[Hashable, int] | None:
    """Return a 2-colouring ``{vertex: 0 or 1}`` of an undirected graph (None: odd cycle).

    Examples:
        >>> square = {1: [2, 4], 2: [1, 3], 3: [2, 4], 4: [3, 1]}
        >>> bipartition(square)
        {1: 0, 2: 1, 4: 1, 3: 0}
        >>> bipartition({1: [2, 3], 2: [1, 3], 3: [1, 2]}) is None      # a triangle
        True
    """
    adjacency = _undirected_adjacency(graph)
    colour: dict[Hashable, int] = {}
    for root in adjacency:
        if root not in colour and not _colour_component(adjacency, root, colour):
            return None
    return colour


def _find_augmenting_path(
    adjacency: Mapping[Hashable, list[Hashable]],
    root: Hashable,
    match_right: Mapping[Hashable, Hashable],
    parent: dict[Hashable, Hashable],
) -> Hashable | None:
    """BFS for an alternating path from the free vertex ``root`` to a free right vertex.

    ``parent`` is filled with ``{right vertex: left vertex it was reached from}``. Returns the
    free right vertex that ends the path, or None if there is no augmenting path.
    """
    queue = deque([root])
    while queue:
        u = queue.popleft()
        for v in adjacency[u]:
            if v in parent:
                continue
            parent[v] = u
            if v not in match_right:  # an unmatched woman: the alternating path ends here
                return v
            queue.append(match_right[v])
    return None


def _flip_path(
    parent: Mapping[Hashable, Hashable],
    end: Hashable | None,
    match_left: dict[Hashable, Hashable],
    match_right: dict[Hashable, Hashable],
) -> None:
    """Flip the matching along the augmenting path that ends at ``end`` (no-op for None)."""
    while end is not None:
        u = parent[end]
        previous = match_left.get(u)
        match_left[u] = end
        match_right[end] = u
        end = previous


def maximum_matching(graph: Mapping[Hashable, Iterable[Hashable]]) -> dict[Hashable, Hashable]:
    """Return a maximum matching as ``{left vertex: right vertex}`` (Kuhn's algorithm).

    Examples:
        >>> g = {"a": ["x", "y"], "b": ["x"], "c": ["y", "z"]}
        >>> matching = maximum_matching(g)
        >>> len(matching), all(matching[u] in g[u] for u in matching)
        (3, True)
        >>> len(maximum_matching({"a": ["x"], "b": ["x"]}))       # two men want the same woman
        1
    """
    adjacency = {u: list(vs) for u, vs in graph.items()}
    match_left: dict[Hashable, Hashable] = {}
    match_right: dict[Hashable, Hashable] = {}
    for root in adjacency:
        parent: dict[Hashable, Hashable] = {}
        end = _find_augmenting_path(adjacency, root, match_right, parent)
        _flip_path(parent, end, match_left, match_right)
    return match_left


def _bfs_layers(
    adjacency: Mapping[Hashable, list[Hashable]],
    match_left: Mapping[Hashable, Hashable],
    match_right: Mapping[Hashable, Hashable],
) -> tuple[dict[Hashable, float], bool]:
    """Layer the left vertices by alternating-path distance from the free ones.

    Returns ``(layer, found)``; ``found`` says whether some free right vertex is reachable.
    """
    layer: dict[Hashable, float] = {}
    queue: deque[Hashable] = deque()
    for u in adjacency:
        if u not in match_left:
            layer[u] = 0
            queue.append(u)
    found = False
    while queue:
        u = queue.popleft()
        for v in adjacency[u]:
            w = match_right.get(v)
            if w is None:
                found = True
            elif w not in layer:
                layer[w] = layer[u] + 1
                queue.append(w)
    return layer, found


def _flip_stack(
    stack: list[Hashable],
    via: list[Hashable],
    match_left: dict[Hashable, Hashable],
    match_right: dict[Hashable, Hashable],
) -> None:
    """Match each left vertex on ``stack`` with the right vertex used to leave it."""
    for left, right in zip(stack, via):
        match_left[left] = right
        match_right[right] = left


def _dfs_augment(
    adjacency: Mapping[Hashable, list[Hashable]],
    root: Hashable,
    layer: dict[Hashable, float],
    pointer: dict[Hashable, int],
    match_left: dict[Hashable, Hashable],
    match_right: dict[Hashable, Hashable],
) -> None:
    """Try to augment from the free vertex ``root`` along a shortest layered path."""
    stack = [root]
    via: list[Hashable] = []  # the right vertex used to step from stack[i] to stack[i + 1]
    while stack:
        u = stack[-1]
        if pointer[u] < len(adjacency[u]):
            v = adjacency[u][pointer[u]]
            pointer[u] += 1
            w = match_right.get(v)
            if w is None:  # a free woman: flip the whole stack
                via.append(v)
                _flip_stack(stack, via, match_left, match_right)
                return
            if layer.get(w, _INFINITY) == layer[u] + 1:
                stack.append(w)
                via.append(v)
        else:
            layer[u] = _INFINITY  # a dead end for the rest of this phase
            stack.pop()
            if via:
                via.pop()


def hopcroft_karp(graph: Mapping[Hashable, Iterable[Hashable]]) -> dict[Hashable, Hashable]:
    """Return a maximum matching with the Hopcroft-Karp algorithm, O(E sqrt(V)).

    Examples:
        >>> g = {"a": ["x", "y"], "b": ["x"], "c": ["y", "z"], "d": ["z"]}
        >>> len(hopcroft_karp(g)) == len(maximum_matching(g)) == 3      # 4 men, only 3 women
        True
    """
    adjacency = {u: list(vs) for u, vs in graph.items()}
    match_left: dict[Hashable, Hashable] = {}
    match_right: dict[Hashable, Hashable] = {}
    while True:
        layer, found = _bfs_layers(adjacency, match_left, match_right)
        if not found:
            return match_left
        pointer = dict.fromkeys(adjacency, 0)
        for root in [u for u in adjacency if u not in match_left]:
            _dfs_augment(adjacency, root, layer, pointer, match_left, match_right)


def hall_violator(graph: Mapping[Hashable, Iterable[Hashable]]) -> tuple[Hashable, ...] | None:
    """Return a set of left vertices with fewer neighbours than members, or None (Hall's condition).

    Examples:
        >>> hall_violator({"a": ["x"], "b": ["x"], "c": ["x", "y"]})
        ('a', 'b')
        >>> hall_violator({"a": ["x"], "b": ["x", "y"]}) is None
        True
    """
    left = list(graph)
    if len(left) > 15:
        raise ValueError("limited to 15 left vertices")
    for size in range(1, len(left) + 1):
        for subset in combinations(left, size):
            if len({v for u in subset for v in graph[u]}) < size:
                return subset
    return None


def arrange_marriages(
    compatible: Mapping[Hashable, Iterable[Hashable]],
) -> tuple[dict[Hashable, Hashable], tuple[Hashable, ...] | None]:
    """Return ``(matching, violator)``: a matching and, if some man stays single, why.

    ``violator`` is a set of men whose compatible women are fewer than they are (Hall's
    theorem) and is None when every man can be married.

    Examples:
        >>> compatible = {"Al": ["Ann", "Bea"], "Bob": ["Ann"], "Cy": ["Bea", "Cat"]}
        >>> matching, why = arrange_marriages(compatible)
        >>> len(matching), why
        (3, None)
        >>> arrange_marriages({"Al": ["Ann"], "Bob": ["Ann"]})
        ({'Al': 'Ann'}, ('Al', 'Bob'))
    """
    matching = maximum_matching(compatible)
    if len(matching) == len(compatible):
        return matching, None
    return matching, hall_violator(compatible)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
