# Chapter 9: Graph Algorithms

## Contents <!-- omit from toc -->

- [9.1 Introduction](#91-introduction)
- [9.2 Glossary](#92-glossary)
- [9.3 Applications of Graphs](#93-applications-of-graphs)
- [9.4 Graph Representation](#94-graph-representation)
- [9.5 Graph Traversals](#95-graph-traversals)
- [9.6 Topological Sort](#96-topological-sort)
- [9.7 Shortest Path Algorithms](#97-shortest-path-algorithms)
- [9.8 Minimum Spanning Tree](#98-minimum-spanning-tree)
- [9.9 Graph Algorithms: Problems \& Solutions](#99-graph-algorithms-problems--solutions)
- [9.10 Chapter Summary](#910-chapter-summary)

---

## How to use this chapter <!-- omit from toc -->

All code lives in [`implementation/`](implementation/) and is split in two:

| Folder                                  | Contains                                                                                                                                                                                          |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`concepts/`](implementation/concepts/) | The code that goes with the explanations: graph representations, traversals, topological sort, shortest paths (BFS, Dijkstra, Bellman-Ford, DAG, A\*) and minimum spanning trees (Prim, Kruskal). |
| [`problems/`](implementation/problems/) | **One file per problem** (`pNN_short_name.py`): the statement, the solution(s), and runnable checks.                                                                                              |

- A file named after problem _N_ also contains the follow-up problems that reuse the same idea (`p19_connected_components.py` solves Problems 19 and 20). Each section names its file. Problem numbers follow the original chapter.
- Every file is standalone: `python implementation/problems/p19_connected_components.py` runs the `doctest` examples in its docstrings and exits with a non-zero status on failure. Python 3.10 or newer is needed.
- Code blocks in this README are copied from those files with the docstrings removed; open the file for the full documentation and the examples.
- Complexities are worst case. `V` is the number of vertices and `E` the number of edges.

### How graphs are passed to the algorithms

The original code stored every graph as a $V \times V$ matrix, which makes even a traversal $O(V^2)$ instead of the $O(V + E)$ the text claims. The code here uses plain Python dictionaries, which makes the stated bounds true and lets vertices be anything hashable (the letters of the figures, names, tuples):

| Graph      | Type                            | Example                                              |
| ---------- | ------------------------------- | ---------------------------------------------------- |
| unweighted | `{vertex: [neighbours]}`        | `{"A": ["B", "D"], "B": ["C"], "C": ["A"], "D": []}` |
| weighted   | `{vertex: {neighbour: weight}}` | `{"A": {"B": 4, "C": 1}, "C": {"B": 2}}`             |

- For an **undirected** graph list every edge in both directions.
- A vertex that only appears as a neighbour is a vertex with no outgoing edges.
- Algorithms return only the vertices they reach: an unreachable vertex is _absent_ from a distance table instead of carrying a sentinel such as `-1` or `inf`.
- Where the original returned `-1` for "none", the code returns `None` or raises an exception, and every search is **iterative** (Python's recursion limit is about 1,000 frames, and a graph can easily have a path that long).

---

## 9.1 Introduction

In the real world, many problems are expressed in terms of objects and the connections between them. In an airline route map we might ask: "What is the fastest way to go from Hyderabad to New York?" or "What is the cheapest way?" To answer, we need information about the connections (airline routes) between the objects (towns). **Graphs** are non-linear data structures for modelling and solving exactly this kind of problem.

Trees (Chapter 6) are the special case of graphs that are connected and have no cycles. General graphs drop those restrictions, so they can describe networks, dependencies, maps and relationships, and the algorithms of this chapter (searching, ordering, shortest paths, spanning trees, matching, colouring) become correspondingly richer.

---

Here is an upgraded version. I merged the two overlapping halves of your note, made the definitions formal, added the key theorems, and added representation and complexity material. I also corrected a few imprecise statements (listed at the end). I kept your image links where they still apply.

---

## 9.2 Glossary

A **graph** is an ordered pair $G = (V, E)$, where $V$ is a finite set of **vertices** (nodes) and $E$ is a collection of **edges**, each joining a pair of vertices. We write $|V|$ for the number of vertices and $|E|$ for the number of edges.

### Notation

| Symbol                  | Meaning                                                     |
| :---------------------- | :---------------------------------------------------------- |
| $G = (V, E)$            | graph with vertex set $V$ and edge set $E$                  |
| $(u, v)$                | edge between $u$ and $v$ (ordered if the graph is directed) |
| $\deg(v)$               | degree of $v$ (number of incident edges)                    |
| $\deg^-(v),\ \deg^+(v)$ | in-degree and out-degree of $v$ in a directed graph         |
| $w(u, v)$               | weight (cost) of edge $(u, v)$                              |
| $K_n,\ K_{m,n}$         | complete graph on $n$ vertices; complete bipartite graph    |

### Edges and graph types

**Directed edge** — an _ordered_ pair $(u, v)$. Vertex $u$ is the **origin** (tail) and $v$ is the **destination** (head). Example: one-way road traffic.

![directed_edge show-in-dark](assets/glossary_directed_edge_dark.svg#gh-light-mode-only)
![directed_edge show-in-light](assets/glossary_directed_edge_light.svg#gh-dark-mode-only)

**Undirected edge** — an _unordered_ pair $\{u, v\}$; it can be traversed in both directions. Example: railway lines.

![undirected_edge show-in-dark](assets/glossary_undirected_edge_dark.svg#gh-light-mode-only)
![undirected_edge show-in-light](assets/glossary_undirected_edge_light.svg#gh-dark-mode-only)

**Directed graph (digraph)** — every edge is directed. Example: route network.

![directed_graph show-in-dark](assets/glossary_directed_graph_dark.svg#gh-light-mode-only)
![directed_graph show-in-light](assets/glossary_directed_graph_light.svg#gh-dark-mode-only)

**Undirected graph** — every edge is undirected. Example: flight network.

![undirected_graph show-in-dark](assets/glossary_undirected_graph_dark.svg#gh-light-mode-only)
![undirected_graph show-in-light](assets/glossary_undirected_graph_light.svg#gh-dark-mode-only)

When an edge connects two vertices, the vertices are **adjacent** and the edge is **incident** on both.

### Degree

The **degree** $\deg(v)$ is the number of edges incident on $v$. In a directed graph, **in-degree** $\deg^-(v)$ counts edges entering $v$ and **out-degree** $\deg^+(v)$ counts edges leaving it, so $\deg(v) = \deg^-(v) + \deg^+(v)$.

![degree show-in-dark](assets/glossary_degree_dark.svg#gh-light-mode-only)
![degree show-in-light](assets/glossary_degree_light.svg#gh-dark-mode-only)

Two identities are used constantly:

$$\sum_{v \in V} \deg(v) = 2|E| \quad \text{(handshaking lemma, undirected)} \qquad \sum_{v \in V} \deg^-(v) = \sum_{v \in V} \deg^+(v) = |E| \quad \text{(directed)}$$

A consequence of the first identity is that every undirected graph has an **even** number of odd-degree vertices.

### Special edges

**Self-loop** — an edge that connects a vertex to itself. A self-loop adds $2$ to the degree of its vertex in an undirected graph.

![self_loop show-in-dark](assets/glossary_self_loop_dark.svg#gh-light-mode-only)
![self_loop show-in-light](assets/glossary_self_loop_light.svg#gh-dark-mode-only)

**Parallel edges** — two or more edges that join the same pair of vertices. A graph with parallel edges is a **multigraph**; a graph with neither self-loops nor parallel edges is a **simple graph**.

![parallel_edges show-in-dark](assets/glossary_parallel_edges_dark.svg#gh-light-mode-only)
![parallel_edges show-in-light](assets/glossary_parallel_edges_light.svg#gh-dark-mode-only)

### Paths, cycles and connectivity

**Path** — a sequence of vertices $v_0, v_1, \dots, v_k$ in which each consecutive pair is joined by an edge. Its **length** is the number of edges, $k$. A **simple path** repeats no vertex. In the graph below, the highlighted edges form a path from G to E.

![path_example show-in-dark](assets/glossary_path_example_dark.svg#gh-light-mode-only)
![path_example show-in-light](assets/glossary_path_example_light.svg#gh-dark-mode-only)

**Cycle** — a path whose first and last vertices are the same. A **simple cycle** repeats no vertex or edge, except that the first and last vertex coincide.

![cycle_example show-in-dark](assets/glossary_cycle_example_dark.svg#gh-light-mode-only)
![cycle_example show-in-light](assets/glossary_cycle_example_light.svg#gh-dark-mode-only)

**Connected** — vertex $u$ is connected to $v$ if a path contains both. A graph is **connected** if every pair of vertices is connected. Otherwise it splits into **connected components**, the maximal connected subgraphs.

![connected_components show-in-dark](assets/glossary_connected_components_dark.svg#gh-light-mode-only)
![connected_components show-in-light](assets/glossary_connected_components_light.svg#gh-dark-mode-only)

For directed graphs there are two notions: **weakly connected** (connected after ignoring edge directions) and **strongly connected** (a directed path exists from every vertex to every other vertex). Maximal strongly connected subgraphs are the **strongly connected components** (SCCs, see problem 18).

### Subgraphs, trees and forests

**Subgraph** — a graph $H = (V', E')$ with $V' \subseteq V$ and $E' \subseteq E$, where every edge in $E'$ has both endpoints in $V'$.

![subgraph show-in-dark](assets/glossary_subgraph_dark.svg#gh-light-mode-only)
![subgraph show-in-light](assets/glossary_subgraph_light.svg#gh-dark-mode-only)

**Directed acyclic graph (DAG)** — a directed graph with no directed cycle. DAGs admit a topological ordering (section 9.6).

![dag show-in-dark](assets/glossary_dag_dark.svg#gh-light-mode-only)
![dag show-in-light](assets/glossary_dag_light.svg#gh-dark-mode-only)

**Tree** — a connected, acyclic, undirected graph. For a tree, $|E| = |V| - 1$; adding any edge creates exactly one cycle, and removing any edge disconnects it.

**Forest** — a disjoint union of trees (an acyclic graph that need not be connected). A forest with $c$ components has $|E| = |V| - c$.

![forest show-in-dark](assets/glossary_forest_dark.svg#gh-light-mode-only)
![forest show-in-light](assets/glossary_forest_light.svg#gh-dark-mode-only)

**Spanning tree** — a subgraph of a connected graph $G$ that contains _all_ vertices of $G$ and is a tree, so it has exactly $|V| - 1$ edges. A **spanning forest** is the union of spanning trees of each connected component.

![spanning_tree show-in-dark](assets/glossary_spanning_tree_dark.svg#gh-light-mode-only)
![spanning_tree show-in-light](assets/glossary_spanning_tree_light.svg#gh-dark-mode-only)

### Special graph families

**Bipartite graph** — the vertices can be split into two sets $V_1, V_2$ so that every edge joins a vertex in $V_1$ to a vertex in $V_2$. Equivalent test: a graph is bipartite if and only if it has no odd-length cycle.

![bipartite_graph show-in-dark](assets/glossary_bipartite_graph_dark.svg#gh-light-mode-only)
![bipartite_graph show-in-light](assets/glossary_bipartite_graph_light.svg#gh-dark-mode-only)

**Complete graph $K_n$** — every pair of distinct vertices is joined by an edge. An undirected simple complete graph has $\binom{n}{2} = \frac{n(n-1)}{2}$ edges.

![complete_graph show-in-dark](assets/glossary_complete_graph_dark.svg#gh-light-mode-only)
![complete_graph show-in-light](assets/glossary_complete_graph_light.svg#gh-dark-mode-only)

### Weighted graphs

In a **weighted graph** each edge carries a weight $w(u, v)$ (a distance, cost or capacity). The weight of a path is the sum of the weights of its edges. A **network** is a directed weighted graph.

![weighted_graph show-in-dark](assets/weighted_graph_example_dark.svg#gh-light-mode-only)
![weighted_graph show-in-light](assets/weighted_graph_example_light.svg#gh-dark-mode-only)

### Sparse vs. dense

For an undirected simple graph, $0 \le |E| \le \frac{|V|(|V|-1)}{2}$, so $|E| = O(|V|^2)$.

| Class      | Condition                                                                                                | Typical representation |
| :--------- | :------------------------------------------------------------------------------------------------------- | :--------------------- |
| **Sparse** | $\lvert E \rvert \ll \lvert V \rvert^2$ (often $\lvert E \rvert < \lvert V \rvert \log \lvert V \rvert$) | adjacency list / set   |
| **Dense**  | $\lvert E \rvert \approx \lvert V \rvert^2$                                                              | adjacency matrix       |

## 9.3 Applications of Graphs

| Domain                    | What the graph models                                                                       |
| ------------------------- | ------------------------------------------------------------------------------------------- |
| **Circuit layout**        | Components of a printed circuit board and the wires between them (planarity, Section 9.9).  |
| **Transportation**        | Highway maps, flight routes, rail scheduling (shortest paths, Euler and Hamiltonian tours). |
| **Computer networks**     | LAN topologies, Internet routing (shortest paths, spanning trees), the web as a link graph. |
| **Databases**             | Entity-relationship diagrams and table dependencies.                                        |
| **Scheduling**            | Job pipelines and course prerequisites: a DAG, ordered by topological sort (Problem 28).    |
| **Matching / assignment** | Workers and tasks, students and projects: bipartite matching (Problem 42).                  |
| **Maps and timetables**   | Graph colouring: regions of a map, exams that must not clash (Problem 49).                  |
| **Social networks**       | Connected components, shortest chains of acquaintances, centrality.                         |

---

## 9.4 Graph Representation

A graph must be stored so that the operations an algorithm needs are cheap: _is there an edge $(u, v)$?_ and _list the neighbours of $u$_. There are three standard structures, all in [`graph_representations.py`](implementation/concepts/graph_representations.py) with one shared interface (`add_edge`, `has_edge`, `weight`, `neighbors`, `degree`, `edges`, `to_adjacency_dict`).

Common conventions of the code: vertices are the integers $0 \dots V-1$ (invalid ones raise `IndexError`), every edge has a weight (default `1.0`, and a _missing_ edge is `None`, so an edge of weight **0** is a real edge, unlike the original `Adj[u][v] == 0` test), an undirected edge is stored in both directions but counted once, and `add_edge` returns `True` if the edge is new.

```python
class Graph(ABC):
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
        self._check(u, v)
        return self.weight(u, v) is not None

    def neighbors(self, u: int) -> list[int]:
        self._check(u)
        return [v for v, _ in self._out(u)]

    def degree(self, u: int) -> int:
        self._check(u)
        return len(self._out(u))

    def edges(self) -> Iterator[tuple[int, int, float]]:
        for u in range(self.n):
            for v, w in self._out(u):
                if self.directed or u <= v:
                    yield (u, v, w)

    def to_adjacency_dict(self) -> dict[int, list[int]]:
        return {u: self.neighbors(u) for u in range(self.n)}
```

### Adjacency matrix

An **adjacency matrix** is a $V \times V$ table: entry `[u][v]` holds the edge weight (or `1`) when there is an edge from `u` to `v` and "nothing" otherwise. For an undirected graph the matrix is symmetric. For the directed graph below (edges A→B, A→D, B→C, C→A, C→D) it is:

![directed_graph show-in-dark](assets/glossary_directed_graph_dark.svg#gh-light-mode-only)
![directed_graph show-in-light](assets/glossary_directed_graph_light.svg#gh-dark-mode-only)

![adjacency_matrix show-in-dark](assets/representation_adjacency_matrix_dark.svg#gh-light-mode-only)
![adjacency_matrix show-in-light](assets/representation_adjacency_matrix_light.svg#gh-dark-mode-only)

Edge tests are $O(1)$, but the table always takes $O(V^2)$ space, and listing the neighbours of a vertex scans a whole row, $O(V)$. It suits dense graphs and algorithms such as Floyd-Warshall that need constant-time weight look-ups.

```python
class AdjacencyMatrixGraph(Graph):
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
```

### Adjacency list

An **adjacency list** keeps, for every vertex, a list of its neighbours (with weights). Vertex A has edges to B and D, so its list contains B and D. An undirected edge appears twice, once in each endpoint's list. The space is $O(V + E)$, listing neighbours costs exactly their number, and a traversal is $O(V + E)$; an edge test costs $O(\deg(u))$. It is the default for sparse graphs.

![adjacency_list show-in-dark](assets/representation_adjacency_list_dark.svg#gh-light-mode-only)
![adjacency_list show-in-light](assets/representation_adjacency_list_light.svg#gh-dark-mode-only)

`add_edge` appends blindly in $O(1)$, so this class allows **parallel edges** (a multigraph) and always returns `True`; the other two classes are simple graphs.

```python
class AdjacencyListGraph(Graph):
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
```

### Adjacency set

An **adjacency set** replaces each list by a hash set (here a hash _map_ from neighbour to weight, so weights fit too). The space is still $O(V + E)$ but an edge test drops to $O(1)$ on average (or $O(\log \deg(u))$ with a balanced search tree).

```python
class AdjacencySetGraph(Graph):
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
```

### Comparison

| Representation       | Space      | Edge test $(u, v)$                    | Neighbours of $u$ | Add edge    | Best for                           |
| :------------------- | :--------- | :------------------------------------ | :---------------- | :---------- | :--------------------------------- |
| **Edge list**        | $O(E)$     | $O(E)$                                | $O(E)$            | $O(1)$      | sorting edges (Kruskal)            |
| **Adjacency matrix** | $O(V^2)$   | $O(1)$                                | $O(V)$            | $O(1)$      | dense graphs, all-pairs algorithms |
| **Adjacency list**   | $O(V + E)$ | $O(\deg(u))$                          | $O(\deg(u))$      | $O(1)$      | sparse graphs, traversals          |
| **Adjacency set**    | $O(V + E)$ | $O(1)$ average (or $O(\log \deg(u))$) | $O(\deg(u))$      | $O(1)$ avg. | sparse graphs with many edge tests |

The choice changes asymptotics: **DFS and BFS are $O(V + E)$ on lists but $O(V^2)$ on a matrix**, and an isolated-vertex test is $O(1)$ on a list but $O(V)$ on a matrix (Problem 4). For a graph with $E = \Theta(V^2)$ both representations cost about the same.

---

## 9.5 Graph Traversals

A **graph traversal** (search) visits every vertex reachable from a start vertex exactly once, in a systematic order. The two fundamental techniques are **Depth First Search (DFS)** and **Breadth First Search (BFS)**. They are all in [`traversals.py`](implementation/concepts/traversals.py); every function takes the dictionary graphs of "How graphs are passed to the algorithms".

### Depth First Search (DFS)

DFS works like the preorder traversal of a tree and uses a **stack** (the call stack, or an explicit one).

Imagine a person trapped in a maze who marks each intersection with paint. A newly discovered intersection is marked **grey** and the person goes deeper. At a "dead end" (an intersection already marked grey or black, or a path leading nowhere) there is no unexplored path from the current intersection; it is finished and marked **black**, and the person **backtracks** to the preceding grey intersection. The intersections are the vertices and the paths the edges.

So a vertex is in one of three states, and DFS uses all three when it needs to tell an ancestor from a finished vertex:

| Colour    | State                                                               |
| --------- | ------------------------------------------------------------------- |
| **white** | not discovered yet                                                  |
| **grey**  | discovered, still exploring its descendants (it is on the DFS path) |
| **black** | finished: everything reachable from it has been explored            |

For plain reachability two states (visited or not) are enough. Starting at a vertex $u$, DFS looks at every edge $u \to v$: if $v$ was already visited it just continues with the next edge; otherwise it makes $v$ the current vertex and repeats. When a vertex has no unvisited neighbour left, DFS backtracks, and the search ends when it backtracks out of the start vertex.

The recursive form is the textbook one. The iterative form keeps an explicit stack of _neighbour iterators_ and visits **exactly the same order**, but cannot hit Python's recursion limit (the stack is as deep as the longest DFS path, which is $V$ for a path graph; the recursive version overflows at about 1,000 vertices).

```python
def dfs_recursive(graph: Graph, start: V) -> list[V]:
    visited: set[V] = set()
    order: list[V] = []

    def visit(u: V) -> None:
        visited.add(u)
        order.append(u)
        for v in graph.get(u, ()):
            if v not in visited:
                visit(v)

    visit(start)
    return order


def dfs_iterative(graph: Graph, start: V) -> list[V]:
    visited = {start}
    order = [start]
    stack = [iter(graph.get(start, ()))]
    while stack:
        for v in stack[-1]:
            if v not in visited:
                visited.add(v)
                order.append(v)
                stack.append(iter(graph.get(v, ())))
                break
        else:  # every neighbour handled: backtrack
            stack.pop()
    return order
```

**Example.** The graph below has the edges A-B, B-C, B-H, C-D, C-E, E-F, E-G and E-H. Starting at A and trying neighbours in alphabetical order, DFS visits $A, B, C, D, E, F, G, H$: it goes down to D, backtracks to C, goes to E, visits F and G, and from E reaches H, whose neighbour B is already discovered. That edge $H - B$ (dashed in the figures) leads to an already visited vertex; it is a **back edge**. Deleting the back edges leaves a tree, the **DFS tree**, and the order in which vertices are discovered gives the **DFS numbers**.

![dfs_traversal show-in-dark](assets/traversal_dfs_example_dark.svg#gh-light-mode-only)
![dfs_traversal show-in-light](assets/traversal_dfs_example_light.svg#gh-dark-mode-only)

The search above covers one connected component. To cover **all** vertices of a graph that may be disconnected, restart from every unvisited vertex (the chapter's `DFSTraversal`/`BFSTraversal`); `traverse_all` does this for either search.

```python
def traverse_all(graph: Graph, method: str = "dfs") -> list[V]:
    if method not in ("dfs", "bfs"):
        raise ValueError("method must be 'dfs' or 'bfs'")
    search = dfs_iterative if method == "dfs" else bfs
    visited: set[V] = set()
    order: list[V] = []
    for v in vertices_of(graph):
        if v not in visited:
            component = search(graph, v)
            visited.update(component)
            order.extend(component)
    return order
```

**Time.** Every vertex is entered once and every adjacency list is scanned once: $O(V + E)$ with adjacency lists. With an adjacency matrix, finding the neighbours of a vertex means scanning a whole row, so the total is $O(V^2)$. Space is $O(V)$ for the visited set and the stack.

#### Edge classification and timestamps

When DFS examines an edge $u \to v$ it falls into one of four classes, which depend on the **colour of $v$**:

| Edge class  | $v$ is...                      | Meaning                               | What it tells you                                 |
| ----------- | ------------------------------ | ------------------------------------- | ------------------------------------------------- |
| **Tree**    | white                          | encounters a new vertex               | the edges of the DFS tree                         |
| **Back**    | grey                           | from a descendant to an **ancestor**  | **a directed cycle exists** (Problem 24)          |
| **Forward** | black, discovered _after_ $u$  | from an ancestor to a **descendant**  | a second route to a vertex already in the subtree |
| **Cross**   | black, discovered _before_ $u$ | between different subtrees (or trees) | a route to a finished, unrelated vertex           |

In an **undirected** graph every edge is examined from both ends, there are no forward or cross edges, and every non-tree edge is a back edge: a cycle exists iff there is a back edge (Problem 23).

`dfs_forest` also records the **discovery time** and **finish time** of every vertex (a clock that ticks at each discovery and each finish). They obey the **parenthesis theorem**: for two vertices the intervals $[\text{disc}, \text{fin}]$ are either disjoint or one contains the other, and $v$ is a descendant of $u$ exactly when $v$'s interval lies inside $u$'s. Finish times drive topological sort (Section 9.6), strongly connected components (Problem 18) and the cut-vertex/bridge low-link numbers (Problems 14 and 16).

```python
class DfsForest(NamedTuple):
    discovery: dict
    finish: dict
    parent: dict
    edge_class: dict


def dfs_forest(graph: Graph, directed: bool = True) -> DfsForest:
    discovery: dict[V, int] = {}
    finish: dict[V, int] = {}
    parent: dict[V, V | None] = {}
    edge_class: dict[tuple[V, V], str] = {}
    clock = 0
    for root in vertices_of(graph):
        if root in discovery:
            continue
        clock += 1
        discovery[root] = clock
        parent[root] = None
        stack = [(root, iter(graph.get(root, ())))]
        while stack:
            u, neighbours = stack[-1]
            for v in neighbours:
                if v not in discovery:
                    edge_class[(u, v)] = "tree"
                    clock += 1
                    discovery[v] = clock
                    parent[v] = u
                    stack.append((v, iter(graph.get(v, ()))))
                    break
                if directed:
                    if v not in finish:
                        edge_class[(u, v)] = "back"
                    elif discovery[u] < discovery[v]:
                        edge_class[(u, v)] = "forward"
                    else:
                        edge_class[(u, v)] = "cross"
                elif v != parent[u] and v not in finish and (v, u) not in edge_class:
                    edge_class[(u, v)] = "back"  # undirected: to an ancestor, listed once
            else:
                clock += 1
                finish[u] = clock
                stack.pop()
    return DfsForest(discovery, finish, parent, edge_class)
```

### Breadth First Search (BFS)

BFS works like the level-order traversal of a tree (level-order traversal was in fact inspired by BFS) and uses a **queue**. It starts at the start vertex (level 0), visits all vertices at distance 1, then all at distance 2, and so on: the queue holds the vertices of the current level and of the next one, in the order they were first reached.

As in DFS, vertices start unvisited; a vertex is marked as soon as it is _put on the queue_, so it is queued once. Because it explores by increasing distance, **the first time BFS reaches a vertex is along a path with the fewest edges**, so BFS computes shortest paths in unweighted graphs (Section 9.7).

```python
def bfs(graph: Graph, start: V) -> list[V]:
    return list(bfs_levels(graph, start))


def bfs_levels(graph: Graph, start: V) -> dict[V, int]:
    from collections import deque

    level = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph.get(u, ()):
            if v not in level:
                level[v] = level[u] + 1
                queue.append(v)
    return level
```

For the same graph as the DFS example, BFS from A visits $A, B, C, H, D, E, F, G$: level 0 is A; level 1 is B; level 2 is C and H; level 3 is D and E; level 4 is F and G. `bfs_levels` returns exactly these distances.

![bfs_traversal show-in-dark](assets/traversal_bfs_example_dark.svg#gh-light-mode-only)
![bfs_traversal show-in-light](assets/traversal_bfs_example_light.svg#gh-dark-mode-only)

The time is $O(V + E)$ with adjacency lists and $O(V^2)$ with an adjacency matrix.

### Comparing DFS and BFS

| Feature               | Depth First Search (DFS)                                                                | Breadth First Search (BFS)                                       |
| :-------------------- | :-------------------------------------------------------------------------------------- | :--------------------------------------------------------------- |
| **Data structure**    | stack (recursion or explicit)                                                           | queue                                                            |
| **Search trajectory** | as deep as possible along one path, then backtrack                                      | level by level (rings of equal distance)                         |
| **Shortest paths**    | **not** guaranteed (Problem 53)                                                         | **fewest edges** in unweighted graphs                            |
| **Extra space**       | $O(\text{depth})$: tiny on bushy graphs, $O(V)$ on a path                               | $O(\text{width})$: $O(V)$ on a star or a complete binary tree    |
| **Time**              | $O(V + E)$                                                                              | $O(V + E)$                                                       |
| **Typical uses**      | cycle detection, topological sort, strongly connected components, cut vertices, bridges | shortest paths, connected components, bipartiteness, level order |

The memory difference is large: on a complete binary tree of height $h$, DFS keeps $h + 1$ vertices on its stack while BFS must hold a whole level of $2^h$ vertices; on a path graph it is the other way round (Problems 8 and 52).

---

## 9.6 Topological Sort

A **topological sort** is an ordering of the vertices of a directed acyclic graph (DAG) in which every vertex comes **before all vertices it has an edge to**: for every edge $u \to v$, $u$ precedes $v$.

As an example, take the course prerequisites of a university: an edge $(v, w)$ means course $v$ must be completed before course $w$, and a topological order is a sequence of courses that violates no prerequisite. A DAG has **one or more** topological orders; if the graph has a **cycle** there is none, because for two vertices $v, w$ on a cycle $v$ would have to precede $w$ and $w$ precede $v$.

For the DAG below, $7, 5, 3, 11, 8, 2, 9, 10$ and $3, 5, 7, 8, 11, 2, 9, 10$ are both topological orders.

![topological_sort show-in-dark](assets/topological_sort_example_dark.svg#gh-light-mode-only)
![topological_sort show-in-light](assets/topological_sort_example_light.svg#gh-dark-mode-only)

**Unique or not?** If _every pair of consecutive vertices_ of a topological order is joined by an edge, these edges form a directed **Hamiltonian path**, and then the order is **unique**; otherwise two unrelated consecutive vertices can swap and there are at least two orders (Problems 27 and 35).

Both algorithms below are in [`topological_sort.py`](implementation/concepts/topological_sort.py) and raise `CycleError` when no order exists.

### Kahn's algorithm (in-degrees and a queue)

First compute the **in-degree** of every vertex (the number of unmet prerequisites). Vertices with in-degree 0 have no prerequisite, so they can come first: put them on a queue. While the queue is not empty, remove a vertex, append it to the order and **decrement the in-degree of every successor**; a vertex joins the queue as soon as its in-degree falls to 0. The topological order is the order in which the vertices leave the queue. If fewer than $V$ vertices were output, the rest lie on or behind a cycle. The time is $O(V + E)$ with adjacency lists (the original matrix version was $O(V^2)$).

```python
def topological_sort_kahn(graph: Graph) -> list[V]:
    indegree = {v: 0 for v in _vertices(graph)}
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    queue = deque(v for v, degree in indegree.items() if degree == 0)
    order: list[V] = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, ()):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(indegree):
        raise CycleError("the graph has a directed cycle")
    return order
```

### DFS-based algorithm (reverse finishing order)

Run DFS and list the vertices in **decreasing finish time**. A vertex finishes only after everything reachable from it has finished, so it appears _before_ all its successors in the reversed list. A back edge (an edge to a vertex that is still grey) proves a cycle. Also $O(V + E)$.

```python
def topological_sort_dfs(graph: Graph) -> list[V]:
    state: dict[V, int] = {}  # 1 = on the DFS stack, 2 = finished
    finished: list[V] = []
    for root in _vertices(graph):
        if root in state:
            continue
        state[root] = 1
        stack = [(root, iter(graph.get(root, ())))]
        while stack:
            u, successors = stack[-1]
            for v in successors:
                if state.get(v) == 1:
                    raise CycleError("the graph has a directed cycle")
                if v not in state:
                    state[v] = 1
                    stack.append((v, iter(graph.get(v, ()))))
                    break
            else:
                state[u] = 2
                finished.append(u)
                stack.pop()
    return finished[::-1]


def is_topological_order(graph: Graph, order: list[V]) -> bool:
    position = {v: i for i, v in enumerate(order)}
    if len(position) != len(order) or set(position) != set(_vertices(graph)):
        return False
    return all(position[u] < position[v] for u, successors in graph.items() for v in successors)
```

| Property            | Kahn (in-degree + queue)                         | DFS (reverse finish order)                   |
| ------------------- | ------------------------------------------------ | -------------------------------------------- |
| Idea                | repeatedly remove vertices without prerequisites | a vertex is placed after all its descendants |
| Cycle detection     | output shorter than $V$                          | back edge to a grey vertex                   |
| Natural by-products | the "level" of every vertex (Problem 28)         | finish times, reuse for SCCs                 |
| Time / space        | $O(V + E)$ / $O(V)$                              | $O(V + E)$ / $O(V)$                          |

---

## 9.7 Shortest Path Algorithms

In a **weighted** graph the _length_ of a path is the sum of the weights of its edges (in an unweighted graph, the number of edges). The **shortest path problem** asks for a cheapest path between vertices. It comes in three forms:

- **single-source**: from one vertex to every other (this section);
- **single-pair**: from one vertex to one target (a single-source search that stops early, or A\*);
- **all-pairs**: between every pair of vertices (Problems 12 and 13).

For example, an airline can use the weights for the distance between cities, the cost of a flight or its duration. All algorithms are in [`shortest_paths.py`](implementation/concepts/shortest_paths.py). Every function returns two dictionaries, `dist` (the distance to each _reachable_ vertex) and `parent` (the previous vertex on a shortest path); `reconstruct_path` rebuilds the path itself by following the parents back from the target.

```python
def reconstruct_path(parent: Mapping[V, V | None], source: V, target: V) -> list[V] | None:
    if target not in parent:
        return None
    path = [target]
    while path[-1] != source:
        path.append(parent[path[-1]])
    return path[::-1]
```

### Shortest path in unweighted graphs (BFS)

Given an unweighted graph and a source $s$, find the shortest path from $s$ to every other vertex. Since all edges have the same cost, the shortest path is the one with the **fewest edges**, which BFS finds level by level. The graph below has the adjacency lists A: B, D; B: D, E; C: A, F; D: F, G; E: G; F: none; G: F.

![directed_graph_c show-in-dark](assets/shortest_path_unweighted_graph_dark.svg#gh-light-mode-only)
![directed_graph_c show-in-light](assets/shortest_path_unweighted_graph_light.svg#gh-dark-mode-only)

For source C the distance table is:

| Vertex | Distance from C | Previous vertex |
| :----: | :-------------: | :-------------: |
|   C    |        0        |        -        |
|   A    |        1        |        C        |
|   F    |        1        |        C        |
|   B    |        2        |        A        |
|   D    |        2        |        A        |
|   E    |        3        |        B        |
|   G    |        3        |        D        |

(The original table had an unused third column; a vertex not reached would simply be absent here.) The shortest path from C to G is $C \to A \to D \to G$. The time is $O(V + E)$ and the space $O(V)$.

```python
def bfs_shortest_paths(
    graph: Mapping[V, Iterable[V]], source: V
) -> tuple[dict[V, int], dict[V, V | None]]:
    dist = {source: 0}
    parent: dict[V, V | None] = {source: None}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in graph.get(u, ()):
            if v not in dist:
                dist[v] = dist[u] + 1
                parent[v] = u
                queue.append(v)
    return dist, parent
```

### Dijkstra's algorithm

BFS counts edges, so it fails when edges have different weights. **Dijkstra's algorithm** solves the single-source problem for **non-negative** weights with a **greedy** strategy:

1. Keep a _tentative distance_ for every vertex (infinity, except 0 for the source), in a **priority queue** keyed by distance.
2. Repeatedly remove the unfinished vertex $u$ with the **smallest** tentative distance: its distance is now final (no other route can be shorter, because every remaining route starts with an edge of non-negative weight from a vertex that is at least as far away).
3. **Relax** every edge $(u, v)$: if $\text{dist}[u] + w(u, v) < \text{dist}[v]$, update $\text{dist}[v]$ and remember $u$ as its parent.

Compared with the unweighted algorithm it (a) stores weights next to the neighbours, (b) uses a priority queue instead of a plain queue, (c) computes a distance as the _sum of the weights_ along the path, and (d) lowers a vertex's distance whenever a cheaper route is found.

**Implementation notes.** Instead of `decrease-key`, a cheaper distance is simply **pushed again** and stale heap entries are skipped when they are popped (lazy deletion), which `heapq` supports directly; the heap items carry a counter so vertices never have to be comparable. Edges are looked up in the dictionary, so **an edge of weight 0 is a normal edge**. (The original code tested `weights[v][w] > 0` to decide whether an edge exists, which silently ignored zero-weight edges, and scanned all $V$ cells of a row for every vertex.) Negative weights are rejected up front. With `target`, the search stops as soon as that vertex is finished.

```python
def dijkstra(
    graph: WeightedGraph, source: V, target: V | None = None
) -> tuple[dict[V, float], dict[V, V | None]]:
    if any(w < 0 for edges in graph.values() for w in edges.values()):
        raise ValueError("Dijkstra's algorithm needs non-negative edge weights")
    dist: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    finished: set[V] = set()
    counter = itertools.count(1)  # tie-breaker: vertices need not be comparable
    heap: list[tuple[float, int, V]] = [(0, 0, source)]
    while heap:
        d, _, u = heapq.heappop(heap)
        if u in finished:  # a stale entry
            continue
        finished.add(u)
        if u == target:
            break
        for v, w in graph.get(u, {}).items():
            if d + w < dist.get(v, _INF):
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(heap, (d + w, next(counter), v))
    return dist, parent
```

**Example.** The weighted graph below has the edges A→B (4), A→C (1), C→B (2), C→D (4), B→E (4) and D→E (4). The edge cost between A and C is 1. Find the shortest paths from source A.

![shortest_path_graph show-in-dark](assets/dijkstra_example_graph_dark.svg#gh-light-mode-only)
![shortest_path_graph show-in-light](assets/dijkstra_example_graph_light.svg#gh-dark-mode-only)

Initially only A has a distance (0). The table shows the tentative distances and the previous vertex after each step (`-` = not reached yet):

| Step | Vertex finished | A   | B     | C     | D     | E     |
| :--: | :-------------- | :-- | :---- | :---- | :---- | :---- |
|  0   | (start)         | 0   | -     | -     | -     | -     |
|  1   | A (0)           | 0   | 4 (A) | 1 (A) | -     | -     |
|  2   | C (1)           | 0   | 3 (C) | 1 (A) | 5 (C) | -     |
|  3   | B (3)           | 0   | 3 (C) | 1 (A) | 5 (C) | 7 (B) |
|  4   | D (5)           | 0   | 3 (C) | 1 (A) | 5 (C) | 7 (B) |

After step 1, from A we can reach B and C.

![shortest_path_step1 show-in-dark](assets/dijkstra_step_1_dark.svg#gh-light-mode-only)
![shortest_path_step1 show-in-light](assets/dijkstra_step_1_light.svg#gh-dark-mode-only)

The minimum is now C. B can be reached from A (cost 4) and from C; reaching B through C costs $1 + 2 = 3$, which is cheaper, so B is updated to 3 with parent C (and D becomes reachable at cost 5).

![shortest_path_step2 show-in-dark](assets/dijkstra_step_2_dark.svg#gh-light-mode-only)
![shortest_path_step2 show-in-light](assets/dijkstra_step_2_light.svg#gh-dark-mode-only)

E can be reached through B (cost $3 + 4 = 7$) or through D (cost $5 + 4 = 9$); the cheaper path goes through B, which was itself reached through C.

![shortest_path_step3 show-in-dark](assets/dijkstra_step_3_dark.svg#gh-light-mode-only)
![shortest_path_step3 show-in-light](assets/dijkstra_step_3_light.svg#gh-dark-mode-only)

The final shortest-path tree that Dijkstra's algorithm generates (the path to E is $A \to C \to B \to E$, cost 7):

![shortest_path_step4 show-in-dark](assets/dijkstra_step_4_dark.svg#gh-light-mode-only)
![shortest_path_step4 show-in-light](assets/dijkstra_step_4_light.svg#gh-dark-mode-only)

**Performance.** There are $V$ `DeleteMin` operations and at most $E$ pushes, so with a binary heap the time is $O((V + E) \log V)$, i.e. $O(E \log V)$ for a connected graph. The variants:

| Priority queue | Time                | Best for                        |
| -------------- | ------------------- | ------------------------------- |
| unsorted array | $O(V^2)$            | dense graphs                    |
| binary heap    | $O((V + E) \log V)$ | sparse graphs                   |
| Fibonacci heap | $O(E + V \log V)$   | theory; very large dense graphs |

#### Disadvantages of Dijkstra's algorithm

- It does a **blind search**: it expands vertices in every direction in order of their distance from the source, even those leading away from the destination, wasting time when only one target is wanted. **A\*** fixes this with a heuristic.
- It cannot handle **negative edges**. Once a vertex is finished its distance is final, but a later, very negative edge could still improve it; the greedy argument breaks and the answer can be wrong. (It is not that negative edges make the graph "acyclic", as the original text said.) Use Bellman-Ford.

#### A\* search: Dijkstra with a sense of direction

A\* orders the heap by $f(v) = g(v) + h(v)$, where $g(v)$ is the cost found so far and $h(v)$ is a **heuristic** estimate of the remaining cost to the target (straight-line distance on a map, Manhattan distance on a grid). If $h$ is **admissible** (never overestimates), the first time the target leaves the heap its path is optimal; vertices are re-expanded if a cheaper path is found, which keeps this true even for admissible heuristics that are not consistent. With $h = 0$ it is exactly Dijkstra; the better $h$ is, the fewer vertices are expanded. Code: [`a_star.py`](implementation/concepts/a_star.py).

```python
def a_star(
    graph: Mapping[V, Mapping[V, float]],
    source: V,
    target: V,
    heuristic: Callable[[V], float],
    expanded: list[V] | None = None,
) -> tuple[float, list[V]] | None:
    counter = itertools.count()
    best: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    heap = [(heuristic(source), next(counter), 0, source)]
    while heap:
        _, _, g, u = heapq.heappop(heap)
        if g > best.get(u, float("inf")):  # a stale entry
            continue
        if expanded is not None:
            expanded.append(u)
        if u == target:
            path = [u]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return g, path[::-1]
        for v, w in graph.get(u, {}).items():
            if g + w < best.get(v, float("inf")):
                best[v] = g + w
                parent[v] = u
                heapq.heappush(heap, (g + w + heuristic(v), next(counter), g + w, v))
    return None
```

#### Relatives of Dijkstra's algorithm

- **Bellman-Ford** computes single-source shortest paths in a weighted digraph with the same relaxation idea but can handle negative edges; it is slower.
- **Prim's algorithm** (Section 9.8) has the same structure but chooses edges by their _own_ weight and builds a minimum spanning tree (Problem 39).

### Bellman-Ford algorithm

If the graph has negative edge costs, Dijkstra's algorithm does not work. The problem is that once a vertex $u$ is declared finished, there may be a path from some other, unfinished vertex $v$ back to $u$ that is very negative, so going from $s$ to $v$ and back to $u$ beats going from $s$ to $u$ directly. **Bellman-Ford** fixes this by never "finishing" a vertex early.

A shortest path without a cycle has at most $V - 1$ edges, so relaxing **every edge $V - 1$ times** is enough: after pass $k$ every vertex whose shortest path has at most $k$ edges is correct. If a $V$-th pass can _still_ improve some distance, a **negative cycle** is reachable from the source (going around it again and again lowers the distance without limit), and no shortest path exists: `NegativeCycleError` is raised. Time $O(V \cdot E)$, space $O(V)$; the loop stops early when a whole pass changes nothing.

```python
class NegativeCycleError(ValueError):
    """Raised when a negative-weight cycle is reachable from the source."""


def bellman_ford(
    graph: WeightedGraph, source: V
) -> tuple[dict[V, float], dict[V, V | None]]:
    edges = [(u, v, w) for u, neighbours in graph.items() for v, w in neighbours.items()]
    dist: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    for _ in range(len(_vertices(graph)) - 1):
        changed = False
        for u, v, w in edges:
            if u in dist and dist[u] + w < dist.get(v, _INF):
                dist[v] = dist[u] + w
                parent[v] = u
                changed = True
        if not changed:
            break
    for u, v, w in edges:
        if u in dist and dist[u] + w < dist.get(v, _INF):
            raise NegativeCycleError("a negative cycle is reachable from the source")
    return dist, parent
```

**The queue-based variant** (the one described in the chapter, often called SPFA) combines Dijkstra's idea and the unweighted algorithm: initialise a queue with $s$; at each stage dequeue a vertex $v$ and look for neighbours $w$ with

$$\text{dist}(v) + \text{weight}(v, w) < \text{dist}(w)$$

update their distance and parent and enqueue $w$ if it is not already waiting (a flag per vertex records that). Only vertices whose distance just changed are re-examined, so it is usually much faster, with the same $O(V \cdot E)$ worst case. A vertex entering the queue more than $V$ times signals a negative cycle.

```python
def bellman_ford_queue(
    graph: WeightedGraph, source: V
) -> tuple[dict[V, float], dict[V, V | None]]:
    limit = len(_vertices(graph))
    dist: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    queue = deque([source])
    queued = {source}
    entries = {source: 1}
    while queue:
        u = queue.popleft()
        queued.discard(u)
        for v, w in graph.get(u, {}).items():
            if dist[u] + w < dist.get(v, _INF):
                dist[v] = dist[u] + w
                parent[v] = u
                if v not in queued:
                    entries[v] = entries.get(v, 0) + 1
                    if entries[v] > limit:
                        raise NegativeCycleError("a negative cycle is reachable from the source")
                    queue.append(v)
                    queued.add(v)
    return dist, parent
```

### Shortest paths in a DAG

In a directed acyclic graph, relax the edges in **topological order**: when a vertex is reached, every path to it has already been considered, so its distance is final. This works with **negative weights** too and costs only $O(V + E)$; it is also the way to compute _longest_ paths in a DAG (negate the weights; Problem 25).

```python
def dag_shortest_paths(
    graph: WeightedGraph, source: V
) -> tuple[dict[V, float], dict[V, V | None]]:
    vertices = _vertices(graph)
    indegree = dict.fromkeys(vertices, 0)
    for neighbours in graph.values():
        for v in neighbours:
            indegree[v] += 1
    queue = deque(v for v in vertices if indegree[v] == 0)
    order: list[V] = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, {}):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(vertices):
        raise ValueError("the graph has a directed cycle")
    dist: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    for u in order:
        if u not in dist:
            continue
        for v, w in graph.get(u, {}).items():
            if dist[u] + w < dist.get(v, _INF):
                dist[v] = dist[u] + w
                parent[v] = u
    return dist, parent
```

### Overview of shortest path algorithms

| Algorithm            | Graph type                           | Time                           | Space    |
| :------------------- | :----------------------------------- | :----------------------------- | :------- |
| **BFS** (unweighted) | unweighted                           | $O(V + E)$                     | $O(V)$   |
| **Dijkstra**         | non-negative edge weights            | $O((V + E) \log V)$            | $O(V)$   |
| **A\***              | non-negative, one target + heuristic | $O((V + E) \log V)$ worst case | $O(V)$   |
| **Bellman-Ford**     | negative edges allowed               | $O(V \cdot E)$                 | $O(V)$   |
| **DAG relaxation**   | directed acyclic graph               | $O(V + E)$                     | $O(V)$   |
| **Floyd-Warshall**   | all pairs, negative edges allowed    | $O(V^3)$                       | $O(V^2)$ |
| **Johnson**          | all pairs, sparse, negative edges    | $O(V E \log V)$                | $O(V^2)$ |

For all pairs see Problems 12 and 13 (Dijkstra from every vertex, Floyd-Warshall, Johnson).

---

## 9.8 Minimum Spanning Tree

A **spanning tree** of a graph is a subgraph that contains all the vertices and is a tree. A graph may have many spanning trees: the example below, a graph on 4 corner vertices, has several.

![spanning_tree_forms show-in-dark](assets/mst_spanning_trees_dark.svg#gh-light-mode-only)
![spanning_tree_forms show-in-light](assets/mst_spanning_trees_light.svg#gh-dark-mode-only)

A **minimum spanning tree (MST)** of a weighted, undirected, connected graph $G = (V, E)$ is a set of $V - 1$ edges that connects all vertices without a cycle and has the minimum possible total weight. (If the graph is not connected, the analogue is a minimum spanning _forest_; for an unweighted graph treat all weights as equal.) There are two famous algorithms, **Prim's** and **Kruskal's**; both are greedy, and both are in [`minimum_spanning_tree.py`](implementation/concepts/minimum_spanning_tree.py).

**Why greedy works.**

- **Cut property.** For any partition of the vertices into two groups, the lightest edge crossing the partition belongs to _some_ MST (to _every_ MST if it is the unique lightest). Prim's algorithm applies it to "tree vs. rest".
- **Cycle property.** The heaviest edge of any cycle, if unique, is in no MST. Kruskal's algorithm rejects exactly such edges.
- If all edge weights are **distinct**, the MST is **unique**; with ties there may be several, of equal total weight (Problem 55).
- A _maximum_ spanning tree is the MST of the negated weights (Problem 9), and the number of spanning trees of $K_n$ is $n^{n-2}$ (Problem 36).

### Prim's algorithm

Prim's algorithm grows a single tree from an arbitrary start vertex: repeatedly add the **lightest edge connecting a vertex of the tree to a vertex outside it**, found with a priority queue of candidate edges (stale candidates whose far end joined the tree meanwhile are skipped). It has the same structure as Dijkstra's algorithm, but the heap is keyed by the **edge weight**, not by the path length from the source (Problem 39). The graph is `{u: {v: weight}}` with each edge listed in both directions. Without a start vertex it spans every component (a forest).

```python
def mst_weight(edges: Iterable[Edge]) -> float:
    return sum(w for _, _, w in edges)


def prim_mst(graph: Mapping[V, Mapping[V, float]], start: V | None = None) -> list[Edge]:
    vertices: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            vertices.setdefault(v)
    roots = [start] if start is not None else list(vertices)
    in_tree: set[V] = set()
    tree: list[Edge] = []
    counter = itertools.count()
    for root in roots:
        if root in in_tree:
            continue
        in_tree.add(root)
        heap = [(w, next(counter), root, v) for v, w in graph.get(root, {}).items()]
        heapq.heapify(heap)
        while heap:
            w, _, u, v = heapq.heappop(heap)
            if v in in_tree:  # this edge would close a cycle
                continue
            in_tree.add(v)
            tree.append((u, v, w))
            for x, wx in graph.get(v, {}).items():
                if x not in in_tree:
                    heapq.heappush(heap, (wx, next(counter), v, x))
    return tree
```

Time $O(E \log V)$ with a binary heap; $O(V^2)$ with an array and no heap, which is better for dense graphs; $O(E + V \log V)$ with a Fibonacci heap.

### Kruskal's algorithm

Kruskal's algorithm starts with $V$ different single-vertex trees (a forest). Taking the edges **in order of increasing weight**, it accepts an edge if its ends are in different trees (adding it merges two trees into one) and rejects it otherwise, since it would close a cycle. When it finishes there is a single tree: the MST (after $V - 1$ accepted edges it can stop early). The tests "same tree?" and "merge two trees" are exactly the `FIND` and `UNION` of the Disjoint Sets ADT (Chapter 8): two vertices are in the same set iff they are connected in the current forest. The alternative is to keep the edges in a priority queue instead of sorting them.

**Example.** Take the weighted graph below.

![weighted_graph_a show-in-dark](assets/weighted_graph_example_dark.svg#gh-light-mode-only)
![weighted_graph_a show-in-light](assets/weighted_graph_example_light.svg#gh-dark-mode-only)

Its edges are A-C 7, B-C 8, A-D 5, C-D 9, C-E 7, B-E 5, D-E 15, E-F 8, D-F 6, E-G 9 and F-G 11. Sorted by weight (ties in the order listed): A-D 5, B-E 5, D-F 6, A-C 7, C-E 7, B-C 8, E-F 8, C-D 9, E-G 9, F-G 11, D-E 15. Scanning them:

| Edge | Weight | Decision                                      |
| ---- | ------ | --------------------------------------------- |
| A-D  | 5      | accept                                        |
| B-E  | 5      | accept                                        |
| D-F  | 6      | accept                                        |
| A-C  | 7      | accept                                        |
| C-E  | 7      | accept (joins {A, C, D, F} with {B, E})       |
| B-C  | 8      | reject: B and C are already connected (cycle) |
| E-F  | 8      | reject: cycle                                 |
| C-D  | 9      | reject: cycle                                 |
| E-G  | 9      | accept: now all 7 vertices are connected      |

The MST has 6 edges (A-D, B-E, D-F, A-C, C-E, E-G) and total weight $5 + 5 + 6 + 7 + 7 + 9 = 39$. (The original text rejected "BD", but the edge between C and D is the one of weight 9.) The figures show the selected edges as dotted lines, one step at a time:

![weighted_graph_b show-in-dark](assets/mst_kruskal_step_1_dark.svg#gh-light-mode-only)
![weighted_graph_b show-in-light](assets/mst_kruskal_step_1_light.svg#gh-dark-mode-only)

![weighted_graph_c show-in-dark](assets/mst_kruskal_step_2_dark.svg#gh-light-mode-only)
![weighted_graph_c show-in-light](assets/mst_kruskal_step_2_light.svg#gh-dark-mode-only)

![weighted_graph_d show-in-dark](assets/mst_kruskal_step_3_dark.svg#gh-light-mode-only)
![weighted_graph_d show-in-light](assets/mst_kruskal_step_3_light.svg#gh-dark-mode-only)

![weighted_graph_e show-in-dark](assets/mst_kruskal_step_4_dark.svg#gh-light-mode-only)
![weighted_graph_e show-in-light](assets/mst_kruskal_step_4_light.svg#gh-dark-mode-only)

![weighted_graph_f show-in-dark](assets/mst_kruskal_step_5_dark.svg#gh-light-mode-only)
![weighted_graph_f show-in-light](assets/mst_kruskal_step_5_light.svg#gh-dark-mode-only)

![weighted_graph_g show-in-dark](assets/mst_kruskal_step_6_dark.svg#gh-light-mode-only)
![weighted_graph_g show-in-light](assets/mst_kruskal_step_6_light.svg#gh-dark-mode-only)

![weighted_graph_h show-in-dark](assets/mst_kruskal_step_7_dark.svg#gh-light-mode-only)
![weighted_graph_h show-in-light](assets/mst_kruskal_step_7_light.svg#gh-dark-mode-only)

> **Figure note.** The figures take D-F (6) _before_ B-E (5), which is not the sorted order. The two edges do not touch each other, so the order does not matter here and the final tree is the same; the table above follows the true sorted order.

The code below keeps a small union-find (union by size, path halving) inside the function so the file stands alone; Chapter 8 develops the structure in full.

```python
def kruskal_mst(vertices: Iterable[V], edges: Iterable[Edge]) -> list[Edge]:
    parent: dict[V, V] = {v: v for v in vertices}
    size = dict.fromkeys(parent, 1)

    def find(x: V) -> V:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    tree: list[Edge] = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        root_u, root_v = find(u), find(v)
        if root_u == root_v:  # the edge would close a cycle
            continue
        if size[root_u] < size[root_v]:
            root_u, root_v = root_v, root_u
        parent[root_v] = root_u
        size[root_u] += size[root_v]
        tree.append((u, v, w))
    return tree
```

**Time.** Sorting the edges costs $O(E \log E)$, which dominates; the $E$ union-find operations add only $O(E \, \alpha(V))$. Since $E \le V^2$, $\log E = O(\log V)$, so this is the same as $O(E \log V)$. (The original attributed the cost to "heap operations"; with the sorted-list version it is the sort.)

### Comparing Prim and Kruskal

| Feature             | Prim's algorithm                                     | Kruskal's algorithm                               |
| ------------------- | ---------------------------------------------------- | ------------------------------------------------- |
| Strategy            | grow one tree from a start vertex                    | merge a forest of trees by increasing edge weight |
| Data structure      | priority queue of candidate edges                    | sorted edge list + disjoint sets                  |
| Time                | $O(E \log V)$ ($O(V^2)$ array version)               | $O(E \log E)$                                     |
| Better for          | **dense** graphs                                     | **sparse** graphs; edges already sorted           |
| Intermediate result | always a single connected tree                       | a forest that becomes a tree at the end           |
| Needs               | adjacency structure (neighbour access)               | edge list                                         |
| Ties                | may give a _different_ MST than Kruskal (Problem 55) | may give a different MST than Prim                |

---

## 9.9 Graph Algorithms: Problems & Solutions

Every problem has a short name, a one-line statement (**Problem**), the file that solves it, the solution with its complexity, and the code. Problems that are variants of one task share a file. Most claims are checked in the files: counting formulas by brute-force enumeration, algorithms against exhaustive search.

| Problems   | Short name                       | File                                                                                                   |
| ---------- | -------------------------------- | ------------------------------------------------------------------------------------------------------ |
| 1          | Max edges (undirected)           | [`p01_max_edges_undirected.py`](implementation/problems/p01_max_edges_undirected.py)                   |
| 2          | Adjacency matrices count         | [`p02_adjacency_matrices_count.py`](implementation/problems/p02_adjacency_matrices_count.py)           |
| 3          | Adjacency lists count            | [`p03_adjacency_lists_count.py`](implementation/problems/p03_adjacency_lists_count.py)                 |
| 4          | Isolated vertex test             | [`p04_isolated_vertex.py`](implementation/problems/p04_isolated_vertex.py)                             |
| 5          | Path check: disjoint sets or DFS | [`p05_path_check.py`](implementation/problems/p05_path_check.py)                                       |
| 6          | Max edges in a DAG               | [`p06_max_edges_dag.py`](implementation/problems/p06_max_edges_dag.py)                                 |
| 7          | Count directed graphs            | [`p07_count_directed_graphs.py`](implementation/problems/p07_count_directed_graphs.py)                 |
| 8          | DFS vs. BFS                      | [`p08_dfs_vs_bfs.py`](implementation/problems/p08_dfs_vs_bfs.py)                                       |
| 9          | Max-weight spanning tree         | [`p09_max_spanning_tree.py`](implementation/problems/p09_max_spanning_tree.py)                         |
| 10         | Simple path (matrix)             | [`p10_simple_path_matrix.py`](implementation/problems/p10_simple_path_matrix.py)                       |
| 11         | Count simple paths               | [`p11_count_simple_paths.py`](implementation/problems/p11_count_simple_paths.py)                       |
| 12         | All pairs, non-negative          | [`p12_all_pairs_nonnegative.py`](implementation/problems/p12_all_pairs_nonnegative.py)                 |
| 13         | All pairs, negative edges        | [`p13_all_pairs_negative.py`](implementation/problems/p13_all_pairs_negative.py)                       |
| 14         | Cut vertices                     | [`p14_cut_vertices.py`](implementation/problems/p14_cut_vertices.py)                                   |
| 15         | Max cut vertices                 | [`p15_max_cut_vertices.py`](implementation/problems/p15_max_cut_vertices.py)                           |
| 16         | Bridges                          | [`p16_bridges.py`](implementation/problems/p16_bridges.py)                                             |
| 17         | Euler circuit                    | [`p17_euler_circuit.py`](implementation/problems/p17_euler_circuit.py)                                 |
| 18         | Strongly connected components    | [`p18_strongly_connected_components.py`](implementation/problems/p18_strongly_connected_components.py) |
| 19, 20     | Connected components (DFS, BFS)  | [`p19_connected_components.py`](implementation/problems/p19_connected_components.py)                   |
| 21, 22     | Spanning tree (DFS, BFS)         | [`p21_spanning_tree.py`](implementation/problems/p21_spanning_tree.py)                                 |
| 23         | Cycle (undirected)               | [`p23_cycle_undirected.py`](implementation/problems/p23_cycle_undirected.py)                           |
| 24         | Cycle (directed)                 | [`p24_cycle_directed.py`](implementation/problems/p24_cycle_directed.py)                               |
| 25         | DAG depth                        | [`p25_depth_in_dag.py`](implementation/problems/p25_depth_in_dag.py)                                   |
| 26         | Count topological sorts          | [`p26_count_topological_sorts.py`](implementation/problems/p26_count_topological_sorts.py)             |
| 27         | Unique topological order         | [`p27_unique_topological_order.py`](implementation/problems/p27_unique_topological_order.py)           |
| 28, 29, 30 | Course scheduling                | [`p28_course_schedule.py`](implementation/problems/p28_course_schedule.py)                             |
| 31         | LCA in a DAG                     | [`p31_lca_dag.py`](implementation/problems/p31_lca_dag.py)                                             |
| 32         | Shortest ancestral path          | [`p32_shortest_ancestral_path.py`](implementation/problems/p32_shortest_ancestral_path.py)             |
| 33         | Graph isomorphism                | [`p33_graph_isomorphism.py`](implementation/problems/p33_graph_isomorphism.py)                         |
| 34         | Count graphs                     | [`p34_count_graphs.py`](implementation/problems/p34_count_graphs.py)                                   |
| 35         | Hamiltonian path in a DAG        | [`p35_hamiltonian_path_dag.py`](implementation/problems/p35_hamiltonian_path_dag.py)                   |
| 36, 37     | Cayley's formula                 | [`p36_cayley_formula.py`](implementation/problems/p36_cayley_formula.py)                               |
| 38         | Hamiltonian cycle                | [`p38_hamiltonian_cycle.py`](implementation/problems/p38_hamiltonian_cycle.py)                         |
| 39         | Dijkstra vs. Prim                | [`p39_dijkstra_vs_prim.py`](implementation/problems/p39_dijkstra_vs_prim.py)                           |
| 40         | Reverse graph                    | [`p40_reverse_graph.py`](implementation/problems/p40_reverse_graph.py)                                 |
| 41         | Travelling salesman              | [`p41_travelling_salesman.py`](implementation/problems/p41_travelling_salesman.py)                     |
| 42, 43     | Bipartite matching / marriage    | [`p42_bipartite_matching.py`](implementation/problems/p42_bipartite_matching.py)                       |
| 44, 45, 46 | Complete bipartite graphs        | [`p44_complete_bipartite.py`](implementation/problems/p44_complete_bipartite.py)                       |
| 47, 48     | Planar graphs                    | [`p47_planar_graphs.py`](implementation/problems/p47_planar_graphs.py)                                 |
| 49, 50     | Colouring / four colour theorem  | [`p49_graph_coloring.py`](implementation/problems/p49_graph_coloring.py)                               |
| 51         | Universal sink                   | [`p51_universal_sink.py`](implementation/problems/p51_universal_sink.py)                               |
| 52         | DFS memory                       | [`p52_dfs_memory.py`](implementation/problems/p52_dfs_memory.py)                                       |
| 53         | DFS and shortest paths           | [`p53_dfs_shortest_path.py`](implementation/problems/p53_dfs_shortest_path.py)                         |
| 54         | One Dijkstra run, all pairs?     | [`p54_dijkstra_all_pairs.py`](implementation/problems/p54_dijkstra_all_pairs.py)                       |
| 55         | Prim vs. Kruskal trees           | [`p55_prim_vs_kruskal.py`](implementation/problems/p55_prim_vs_kruskal.py)                             |

(Problems 4 and 5 of the original ask which structure to use, so their files measure the cost instead of only asserting it.)

---

### 1. Max Edges (Undirected)

**Problem:** In an undirected simple graph (no self-loops, no parallel edges) with $n$ vertices, what is the maximum number of edges?
**File:** [`p01_max_edges_undirected.py`](implementation/problems/p01_max_edges_undirected.py)

An edge is an unordered pair of different vertices, so the maximum is the number of pairs, $\binom{n}{2} = \dfrac{n(n-1)}{2}$, reached by the complete graph $K_n$. (Each vertex has at most $n - 1$ neighbours, the degrees add up to at most $n(n-1)$, and each edge is counted by two vertices.)

```python
def max_edges(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    return n * (n - 1) // 2


def complete_graph(n: int) -> dict[int, list[int]]:
    return {u: [v for v in range(n) if v != u] for u in range(n)}
```

### 2. Adjacency Matrices Count

**Problem:** How many different adjacency matrices does a graph with $n$ vertices have?
**File:** [`p02_adjacency_matrices_count.py`](implementation/problems/p02_adjacency_matrices_count.py)

The matrix depends on the order in which the vertices are numbered. There are $n!$ orderings, so **at most $n!$** matrices (the original said exactly $n!$). Two orderings give the same matrix exactly when they differ by an **automorphism** of the graph, so the exact number is $n! / |\mathrm{Aut}(G)|$: $n!$ for a graph with no symmetry, and 1 for the complete graph or the empty graph. For the path $a - b - c$ it is $3! / 2 = 3$. The file tries every ordering to confirm this.

```python
def max_matrices(n: int) -> int:
    return factorial(n)


def count_distinct_matrices(n: int, edges: _Edges) -> int:
    if n > 8:
        raise ValueError("this brute-force count is limited to n <= 8")
    return len({_matrix(order, edges) for order in permutations(range(n))})


def automorphisms(n: int, edges: _Edges) -> int:
    edge_set = {frozenset(e) for e in edges}
    return sum(
        1
        for p in permutations(range(n))
        if {frozenset((p[u], p[v])) for u, v in edges} == edge_set
    )
```

### 3. Adjacency Lists Count

**Problem:** How many different adjacency lists does a graph with $n$ vertices and $E$ edges have?
**File:** [`p03_adjacency_lists_count.py`](implementation/problems/p03_adjacency_lists_count.py)

With the order of the array fixed, each vertex $v$ may list its neighbours in any of $\deg(v)!$ orders, independently, so a given graph has

$$\prod_{v \in V} \deg(v)!$$

different adjacency-list representations. It depends on the **degrees**, not on $E$ alone; the original guess $E!$ is wrong: for a triangle $E! = 6$ but the answer is $2!\,2!\,2! = 8$. The file enumerates all representations to verify the product.

```python
def count_adjacency_lists(n: int, edges: list[tuple[int, int]]) -> int:
    return prod(factorial(len(neighbours)) for neighbours in _neighbours(n, edges))


def enumerate_adjacency_lists(
    n: int, edges: list[tuple[int, int]]
) -> set[tuple[tuple[int, ...], ...]]:
    adjacency = _neighbours(n, edges)
    choices = [list(permutations(neighbours)) for neighbours in adjacency]
    return {tuple(combination) for combination in product(*choices)}
```

### 4. Isolated Vertex Test

**Problem:** Which graph representation is most appropriate for deciding whether a vertex is isolated (has no edges)?
**File:** [`p04_isolated_vertex.py`](implementation/problems/p04_isolated_vertex.py)

The **adjacency list**: a vertex is isolated iff its list is empty, an $O(1)$ test. A matrix has to scan the whole row for a 1, $O(V)$ (and the column too, for a directed graph). The two functions return the number of probes so the difference is visible: one for the list, up to $V$ for the matrix.

```python
def is_isolated_list(adjacency: list[list[int]], v: int) -> tuple[bool, int]:
    return (len(adjacency[v]) == 0, 1)


def is_isolated_matrix(matrix: list[list[int]], v: int) -> tuple[bool, int]:
    probes = 0
    for cell in matrix[v]:
        probes += 1
        if cell:
            return (False, probes)
    return (True, probes)
```

### 5. Path Check: Disjoint Sets or DFS

**Problem:** To check whether there is a path from a source $s$ to a target $t$, which is better: disjoint sets or DFS?
**File:** [`p05_path_check.py`](implementation/problems/p05_path_check.py)

It depends on how often you ask and whether the graph changes.

- **One query on a fixed graph:** DFS (or BFS), $O(V + E)$; building a union-find first answers nothing more.
- **Many queries, or edges that keep arriving** (undirected): disjoint sets. A new edge is one `union`, a query two `find`s, nearly $O(1)$ amortised, while DFS restarts every time at $O(V + E)$.
- **Directed graphs:** union-find only knows symmetric connectivity, so it cannot answer "is there a path from $s$ to $t$?"; use a search.
- Edge deletions are not supported by union-find.

```python
def has_path_dfs(graph: Mapping[V, Iterable[V]], s: V, t: V) -> bool:
    seen = {s}
    stack = [s]
    while stack:
        u = stack.pop()
        if u == t:
            return True
        for v in graph.get(u, ()):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return False


class PathQueries(Generic[V]):
    def __init__(self, vertices: Iterable[V]) -> None:
        self._parent: dict[V, V] = {v: v for v in vertices}
        self._size = dict.fromkeys(self._parent, 1)

    def _find(self, x: V) -> V:
        while self._parent[x] != x:
            self._parent[x] = self._parent[self._parent[x]]
            x = self._parent[x]
        return x

    def add_edge(self, u: V, v: V) -> None:
        a, b = self._find(u), self._find(v)
        if a != b:
            if self._size[a] < self._size[b]:
                a, b = b, a
            self._parent[b] = a
            self._size[a] += self._size[b]

    def has_path(self, s: V, t: V) -> bool:
        return self._find(s) == self._find(t)
```

### 6. Max Edges in a DAG

**Problem:** What is the maximum number of edges a directed graph on $n$ vertices can have and still be acyclic?
**File:** [`p06_max_edges_dag.py`](implementation/problems/p06_max_edges_dag.py)

$\dfrac{n(n-1)}{2}$. For every pair of vertices at most one direction can be present (both would form a 2-cycle), which gives the bound. It is reached by numbering the vertices and adding every edge $i \to j$ with $i < j$ (a transitive tournament): all edges point "forward", so there is no cycle. The file confirms the formula for $n \le 4$ by trying every edge set.

```python
def max_dag_edges(n: int) -> int:
    return n * (n - 1) // 2


def transitive_tournament(n: int) -> dict[int, list[int]]:
    return {i: list(range(i + 1, n)) for i in range(n)}
```

### 7. Count Directed Graphs

**Problem:** How many simple directed graphs are possible on $V$ labelled vertices?
**File:** [`p07_count_directed_graphs.py`](implementation/problems/p07_count_directed_graphs.py)

There are $V(V-1)$ possible edges (ordered pairs of different vertices), each present or absent: $2^{V(V-1)}$ graphs (1, 1, 4, 64, 4096, ... for $V = 0, 1, 2, 3, 4$). Allowing self-loops adds $V$ more possible edges: $2^{V^2}$.

```python
def count_directed_graphs(v: int, self_loops: bool = False) -> int:
    possible = v * v if self_loops else v * (v - 1)
    return 2**possible
```

### 8. DFS vs. BFS

**Problem:** Compare Depth First Search and Breadth First Search.
**File:** [`p08_dfs_vs_bfs.py`](implementation/problems/p08_dfs_vs_bfs.py)

The comparison table is in Section 9.5. The file measures the memory difference: on a complete binary tree of height $h$ the DFS stack peaks at $h + 1$ vertices while the BFS queue peaks at $2^h$; on a path graph it is the reverse (DFS holds all $V$, BFS one).

```python
def dfs_peak_stack(graph: dict[int, list[int]], start: int) -> int:
    visited = {start}
    stack = [iter(graph[start])]
    peak = 1
    while stack:
        for v in stack[-1]:
            if v not in visited:
                visited.add(v)
                stack.append(iter(graph[v]))
                peak = max(peak, len(stack))
                break
        else:
            stack.pop()
    return peak


def bfs_peak_queue(graph: dict[int, list[int]], start: int) -> int:
    visited = {start}
    queue = deque([start])
    peak = 1
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)
        peak = max(peak, len(queue))
    return peak
```

### 9. Max-Weight Spanning Tree

**Problem:** Give an algorithm for finding the maximum-weight spanning tree of a graph.
**File:** [`p09_max_spanning_tree.py`](implementation/problems/p09_max_spanning_tree.py)

The greedy proofs of Prim's and Kruskal's algorithms use only the _comparison_ of edge weights, so reversing the comparison gives the maximum spanning tree. Equivalently, **negate every weight** and compute an ordinary MST: $\max = -\min(-w)$. In the figure the left graph is the given graph and the right one the transformed graph with negated weights; the minimum spanning tree of the right graph is the maximum spanning tree of the left one. Kruskal with the edges sorted in decreasing order does this directly, $O(E \log E)$.

![negative_edge_weights_graph show-in-dark](assets/p09_negated_weights_dark.svg#gh-light-mode-only)
![negative_edge_weights_graph show-in-light](assets/p09_negated_weights_light.svg#gh-dark-mode-only)

```python
def maximum_spanning_tree(
    vertices: Iterable[V], edges: Iterable[tuple[V, V, float]], largest: bool = True
) -> list[tuple[V, V, float]]:
    parent: dict[V, V] = {v: v for v in vertices}

    def find(x: V) -> V:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    tree = []
    for u, v, w in sorted(edges, key=lambda e: e[2], reverse=largest):
        a, b = find(u), find(v)
        if a != b:
            parent[a] = b
            tree.append((u, v, w))
    return tree
```

### 10. Simple Path (Matrix)

**Problem:** Check whether a graph given as an adjacency matrix has a simple path from a source $s$ to a destination $d$.
**File:** [`p10_simple_path_matrix.py`](implementation/problems/p10_simple_path_matrix.py)

A walk from $s$ to $d$ exists iff a _simple_ path exists (cut out any repeated vertex), so this is plain reachability. A DFS never revisits a vertex, so the path it finds is automatically simple. With a matrix, finding the neighbours of a vertex costs $O(V)$, so the search is $O(V^2)$ (it would be $O(V + E)$ with lists).

```python
def find_simple_path(matrix: list[list[int]], s: int, d: int) -> list[int] | None:
    n = len(matrix)
    parent = {s: None}
    stack = [s]
    while stack:
        u = stack.pop()
        if u == d:
            path = [u]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return path[::-1]
        for v in range(n):  # scanning a matrix row costs O(V)
            if matrix[u][v] and v not in parent:
                parent[v] = u
                stack.append(v)
    return None


def has_simple_path(matrix: list[list[int]], s: int, d: int) -> bool:
    return find_simple_path(matrix, s, d) is not None
```

### 11. Count Simple Paths

**Problem:** Count the total number of simple paths (no repeated vertex) from a source $s$ to a destination $d$.
**File:** [`p11_count_simple_paths.py`](implementation/problems/p11_count_simple_paths.py)

**Backtracking DFS:** extend the current path by each neighbour not already on it; reaching $d$ counts one path; then _un-mark_ the vertex and try the next neighbour. Unmarking on the way back is what makes it different from an ordinary DFS, since the same vertex can occur on many different paths. The count can be exponential (between two vertices of $K_n$ there are $\sum_{k=0}^{n-2} \frac{(n-2)!}{(n-2-k)!}$ simple paths) and counting them is #P-complete, so the running time is exponential in the worst case. In a **DAG** every path is simple and $\text{paths}(u) = \sum_{v \in \text{succ}(u)} \text{paths}(v)$, which memoisation computes in $O(V + E)$.

```python
def all_simple_paths(graph: Mapping[V, Iterable[V]], s: V, d: V) -> Iterator[list[V]]:
    if s == d:
        yield [s]
        return
    path = [s]
    on_path = {s}
    stack = [iter(graph.get(s, ()))]
    while stack:
        for v in stack[-1]:
            if v in on_path:
                continue
            if v == d:
                yield path + [v]
                continue
            path.append(v)
            on_path.add(v)
            stack.append(iter(graph.get(v, ())))
            break
        else:  # all neighbours tried: backtrack and release the vertex
            stack.pop()
            on_path.discard(path.pop())


def count_simple_paths(graph: Mapping[V, Iterable[V]], s: V, d: V) -> int:
    return sum(1 for _ in all_simple_paths(graph, s, d))


def count_paths_dag(graph: Mapping[V, Iterable[V]], s: V, d: V) -> int:
    memo: dict[V, int] = {d: 1}
    stack = [s]
    while stack:
        u = stack[-1]
        if u in memo:
            stack.pop()
            continue
        pending = [v for v in graph.get(u, ()) if v not in memo]
        if pending:
            stack.extend(pending)
        else:
            memo[u] = sum(memo[v] for v in graph.get(u, ()))
            stack.pop()
    return memo[s]
```

### 12. All Pairs, Non-Negative

**Problem:** Find the shortest path between every pair of vertices of a weighted graph without negative edges.
**File:** [`p12_all_pairs_nonnegative.py`](implementation/problems/p12_all_pairs_nonnegative.py)

Run **Dijkstra from every vertex**: $V \cdot O((V + E)\log V) = O(V(V + E)\log V)$. For sparse graphs this is $O(V^2 \log V)$, better than the $O(V^3)$ of Floyd-Warshall; for dense graphs Floyd-Warshall is simpler and comparable.

```python
def _dijkstra(graph: Mapping[V, Mapping[V, float]], source: V) -> dict[V, float]:
    dist: dict[V, float] = {source: 0}
    finished: set[V] = set()
    counter = itertools.count(1)
    heap: list[tuple[float, int, V]] = [(0, 0, source)]
    while heap:
        d, _, u = heapq.heappop(heap)
        if u in finished:
            continue
        finished.add(u)
        for v, w in graph.get(u, {}).items():
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, next(counter), v))
    return dist


def all_pairs_dijkstra(graph: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    if any(w < 0 for edges in graph.values() for w in edges.values()):
        raise ValueError("negative edge weight")
    vertices: dict[V, None] = dict.fromkeys(graph)
    for edges in graph.values():
        for v in edges:
            vertices.setdefault(v)
    return {u: _dijkstra(graph, u) for u in vertices}
```

### 13. All Pairs, Negative Edges

**Problem:** Solve the all-pairs shortest path problem for a graph that may have negative edge weights (but no negative cycle).
**File:** [`p13_all_pairs_negative.py`](implementation/problems/p13_all_pairs_negative.py)

- **Floyd-Warshall** (dynamic programming, $O(V^3)$): $d_k(i,j)$ is the shortest path using only the first $k$ vertices as intermediates, $d_k(i,j) = \min\bigl(d_{k-1}(i,j),\ d_{k-1}(i,k) + d_{k-1}(k,j)\bigr)$. A negative value on the diagonal proves a negative cycle. A `next_hop` table rebuilds the paths.
- **Johnson** ($O(VE\log V)$): add a source joined to every vertex by 0-weight edges, run Bellman-Ford to get potentials $h(v)$, and reweight $w'(u,v) = w(u,v) + h(u) - h(v) \ge 0$. Every path between two fixed vertices changes by the same amount, so shortest paths are unchanged; Dijkstra from every vertex then solves the problem, and the true distance is $d'(u,v) - h(u) + h(v)$. Better for sparse graphs.

```python
class NegativeCycleError(ValueError):
    """Raised when the graph contains a negative-weight cycle."""


def floyd_warshall(
    graph: Mapping[V, Mapping[V, float]],
) -> tuple[dict[V, dict[V, float]], dict[V, dict[V, V]]]:
    inf = float("inf")
    vertices: dict[V, None] = dict.fromkeys(graph)
    for edges in graph.values():
        for v in edges:
            vertices.setdefault(v)
    nodes = list(vertices)
    dist = {u: {v: (0 if u == v else inf) for v in nodes} for u in nodes}
    hop: dict[V, dict[V, V]] = {u: {} for u in nodes}
    for u, edges in graph.items():
        for v, w in edges.items():
            if w < dist[u][v]:
                dist[u][v] = w
                hop[u][v] = v
    for k in nodes:
        row_k = dist[k]
        for i in nodes:
            d_ik = dist[i][k]
            if d_ik == inf:
                continue
            row_i = dist[i]
            for j in nodes:
                if d_ik + row_k[j] < row_i[j]:
                    row_i[j] = d_ik + row_k[j]
                    hop[i][j] = hop[i][k]
    if any(dist[v][v] < 0 for v in nodes):
        raise NegativeCycleError("the graph has a negative cycle")
    finite = {u: {v: d for v, d in row.items() if d < inf} for u, row in dist.items()}
    return finite, hop


def path_from_next_hop(hop: Mapping[V, Mapping[V, V]], u: V, v: V) -> list[V] | None:
    if u == v:
        return [u]
    if v not in hop[u]:
        return None
    path = [u]
    while u != v:
        u = hop[u][v]
        path.append(u)
    return path


def johnson(graph: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    vertices: dict[V, None] = dict.fromkeys(graph)
    for edges in graph.values():
        for v in edges:
            vertices.setdefault(v)
    nodes = list(vertices)
    # Bellman-Ford from a virtual source joined to every vertex by a 0-weight edge.
    potential: dict[V, float] = dict.fromkeys(nodes, 0)
    for round_number in range(len(nodes) + 1):
        changed = False
        for u, edges in graph.items():
            for v, w in edges.items():
                if potential[u] + w < potential[v]:
                    potential[v] = potential[u] + w
                    changed = True
        if not changed:
            break
        if round_number == len(nodes):
            raise NegativeCycleError("the graph has a negative cycle")
    result: dict[V, dict[V, float]] = {}
    counter = itertools.count(1)
    for source in nodes:  # Dijkstra on the reweighted (non-negative) edges
        dist: dict[V, float] = {source: 0}
        finished: set[V] = set()
        heap: list[tuple[float, int, V]] = [(0, 0, source)]
        while heap:
            d, _, u = heapq.heappop(heap)
            if u in finished:
                continue
            finished.add(u)
            for v, w in graph.get(u, {}).items():
                reweighted = w + potential[u] - potential[v]
                if d + reweighted < dist.get(v, float("inf")):
                    dist[v] = d + reweighted
                    heapq.heappush(heap, (d + reweighted, next(counter), v))
        result[source] = {v: d - potential[source] + potential[v] for v, d in dist.items()}
    return result
```

### 14. Cut Vertices

**Problem:** A **cut vertex** is a vertex whose removal disconnects the graph (or increases the number of components). Find all cut vertices.
**File:** [`p14_cut_vertices.py`](implementation/problems/p14_cut_vertices.py)

![undirected_graph show-in-dark](assets/glossary_undirected_graph_dark.svg#gh-light-mode-only)
![undirected_graph show-in-light](assets/glossary_undirected_graph_light.svg#gh-dark-mode-only)

In the graph above, removing $D$ separates $\{E, F\}$ from $\{A, B, C, G\}$, and removing $C$ cuts off $G$: the cut vertices are **C and D**. (The original summary said "A and C", which contradicts its own explanation; $A$ is not a cut vertex since $B - C - D$ stays connected.)

Run one DFS and number the vertices in discovery order, $\text{dfsnum}[v]$. For every vertex also compute $\text{low}[v]$, the smallest discovery number reachable from the subtree of $v$ using tree edges down and **at most one back edge** up. In the figure each vertex is labelled `vertex, dfsnum/low`, and the dashed edges are back edges.

![dfs_tree_times show-in-dark](assets/p14_dfs_numbers_dark.svg#gh-light-mode-only)
![dfs_tree_times show-in-light](assets/p14_dfs_numbers_light.svg#gh-dark-mode-only)

- A **non-root** vertex $u$ is a cut vertex iff it has a DFS child $v$ with $\text{low}[v] \ge \text{dfsnum}[u]$: the subtree of $v$ cannot get around $u$. Here $E$ has low 4 $\ge$ dfsnum of $D$ (4), and $G$ has low 7 $\ge$ dfsnum of $C$ (3).
- The **root** is a cut vertex iff it has at least **two** DFS children.

The time is $O(V + E)$ (the original wrote $O(n)$, but every edge is examined), and the search is iterative.

```python
def lowlink(
    graph: Mapping[V, Iterable[V]],
) -> tuple[dict[V, int], dict[V, int], dict[V, V | None]]:
    vertices: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            vertices.setdefault(v)
    dfsnum: dict[V, int] = {}
    low: dict[V, int] = {}
    parent: dict[V, V | None] = {}
    counter = 0
    for root in vertices:
        if root in dfsnum:
            continue
        counter += 1
        dfsnum[root] = low[root] = counter
        parent[root] = None
        stack = [(root, iter(graph.get(root, ())))]
        while stack:
            u, neighbours = stack[-1]
            for v in neighbours:
                if v not in dfsnum:
                    parent[v] = u
                    counter += 1
                    dfsnum[v] = low[v] = counter
                    stack.append((v, iter(graph.get(v, ()))))
                    break
                if v != parent[u]:  # a back edge (the edge to the parent is not one)
                    low[u] = min(low[u], dfsnum[v])
            else:
                stack.pop()
                if stack:
                    p = stack[-1][0]
                    low[p] = min(low[p], low[u])
    return dfsnum, low, parent


def cut_vertices(graph: Mapping[V, Iterable[V]]) -> set[V]:
    dfsnum, low, parent = lowlink(graph)
    children: dict[V, int] = {}
    cuts: set[V] = set()
    for v, p in parent.items():
        if p is None:
            continue
        children[p] = children.get(p, 0) + 1
        if parent[p] is not None and low[v] >= dfsnum[p]:
            cuts.add(p)
    cuts.update(r for r, p in parent.items() if p is None and children.get(r, 0) >= 2)
    return cuts
```

### 15. Max Cut Vertices

**Problem:** What is the maximum number of cut vertices in a connected graph with $n$ vertices?
**File:** [`p15_max_cut_vertices.py`](implementation/problems/p15_max_cut_vertices.py)

$n - 2$ (for $n \ge 3$), reached by the path graph: every vertex except the two ends is a cut vertex. It cannot be more: a leaf of a spanning tree is never a cut vertex, and every connected graph has at least two such leaves. The file verifies the formula for every connected graph with up to 5 vertices.

![path_graph show-in-dark](assets/p15_path_graph_dark.svg#gh-light-mode-only)
![path_graph show-in-light](assets/p15_path_graph_light.svg#gh-dark-mode-only)

```python
def max_cut_vertices(n: int) -> int:
    return max(n - 2, 0)


def path(n: int) -> dict[int, list[int]]:
    return {
        i: [j for j in (i - 1, i + 1) if 0 <= j < n] for i in range(n)
    }
```

### 16. Bridges

**Problem:** A **bridge** (cut edge) is an edge whose removal disconnects the graph. Find all bridges.
**File:** [`p16_bridges.py`](implementation/problems/p16_bridges.py)

![undirected_graph_u_v show-in-dark](assets/p16_bridge_graph_dark.svg#gh-light-mode-only)
![undirected_graph_u_v show-in-light](assets/p16_bridge_graph_light.svg#gh-dark-mode-only)

Use the same DFS numbers as for cut vertices. A tree edge $(u, v)$, with $u$ the parent of $v$, is a bridge iff the subtree of $v$ has no back edge to $u$ or above: $\text{low}[v] > \text{dfsnum}[u]$. Back edges are never bridges (they close a cycle). An edge is a bridge iff it lies on **no cycle**. $O(V + E)$. In the chapter's graph only $C - G$ is a bridge.

```python
def bridges(graph: Mapping[V, Iterable[V]]) -> list[tuple[V, V]]:
    vertices: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            vertices.setdefault(v)
    dfsnum: dict[V, int] = {}
    low: dict[V, int] = {}
    parent: dict[V, V | None] = {}
    found: list[tuple[V, V]] = []
    counter = 0
    for root in vertices:
        if root in dfsnum:
            continue
        counter += 1
        dfsnum[root] = low[root] = counter
        parent[root] = None
        stack = [(root, iter(graph.get(root, ())))]
        while stack:
            u, neighbours = stack[-1]
            for v in neighbours:
                if v not in dfsnum:
                    parent[v] = u
                    counter += 1
                    dfsnum[v] = low[v] = counter
                    stack.append((v, iter(graph.get(v, ()))))
                    break
                if v != parent[u]:
                    low[u] = min(low[u], dfsnum[v])
            else:
                stack.pop()
                if stack:
                    p = stack[-1][0]
                    low[p] = min(low[p], low[u])
                    if low[u] > dfsnum[p]:
                        found.append((p, u))
    return found
```

### 17. Euler Circuit

**Problem:** An **Euler circuit** is a closed walk using every edge exactly once (an **Euler path** is an open one). Decide whether a graph has one and construct it.
**File:** [`p17_euler_circuit.py`](implementation/problems/p17_euler_circuit.py)

| Graph          | Euler circuit exists iff                                                                | Euler path exists iff                                                  |
| -------------- | --------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| **undirected** | all edges in one connected component and **every vertex has even degree**               | exactly **0 or 2** vertices have odd degree                            |
| **directed**   | all edges in one (weakly) connected component and **in-degree = out-degree** everywhere | one vertex with out - in = 1, one with in - out = 1, the rest balanced |

(The original stated only the undirected condition, but its example is a _directed_ graph.) The example graph has edges 0→1, 1→3, 1→2, 2→0, 2→3, 3→4, 3→5, 4→1, 4→2, 5→4; every vertex has in-degree equal to out-degree, and one Euler circuit is $0\ 1\ 3\ 4\ 1\ 2\ 3\ 5\ 4\ 2\ 0$.

![directed_graph_d show-in-dark](assets/p17_euler_graph_dark.svg#gh-light-mode-only)
![directed_graph_d show-in-light](assets/p17_euler_graph_light.svg#gh-dark-mode-only)

**Hierholzer's algorithm** builds the circuit by splicing cycles: walk along unused edges until stuck (necessarily back at the start), which uses up a cycle. If edges remain, find a vertex of the circuit that still has an unused edge, walk a new cycle from it, and splice that cycle into the circuit. In the figures below the first cycle $0 \to 1 \to 3 \to 4 \to 1 \to 2 \to 0$ is removed (left), leaving the cycle $2 \to 3 \to 5 \to 4 \to 2$ (right), which is spliced into the first at vertex 2 (or 3, 4).

![directed_graph_e show-in-dark](assets/p17_euler_first_cycle_removed_dark.svg#gh-light-mode-only)
![directed_graph_e show-in-light](assets/p17_euler_first_cycle_removed_light.svg#gh-dark-mode-only)

![directed_graph_f show-in-dark](assets/p17_euler_remaining_cycle_dark.svg#gh-light-mode-only)
![directed_graph_f show-in-light](assets/p17_euler_remaining_cycle_light.svg#gh-dark-mode-only)

The implementation does this with a stack: vertices are pushed while walking, and popped to the output when they have no unused edge; the reversed output is the circuit. Every edge is used once: $O(E)$. Edges are given as a list, so parallel edges are allowed (Koenigsberg's seven bridges, with four odd vertices, have neither a circuit nor a path).

```python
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


def is_euler_trail(edges: Sequence[_Edge], trail: Sequence[Hashable], directed: bool) -> bool:
    if len(trail) != len(edges) + 1:
        return False
    remaining = [tuple(e) if directed else frozenset(e) if e[0] != e[1] else (e[0],) for e in edges]
    for a, b in zip(trail, trail[1:]):
        step = (a, b) if directed else frozenset((a, b)) if a != b else (a,)
        if step not in remaining:
            return False
        remaining.remove(step)
    return not remaining
```

### 18. Strongly Connected Components

**Problem:** In a directed graph, $u$ and $v$ are strongly connected if there is a path from $u$ to $v$ **and** one from $v$ to $u$. This is an equivalence relation; its classes are the strongly connected components (SCCs). Find them.
**File:** [`p18_strongly_connected_components.py`](implementation/problems/p18_strongly_connected_components.py)

![dag_ordering_a show-in-dark](assets/p18_scc_example_dark.svg#gh-light-mode-only)
![dag_ordering_a show-in-light](assets/p18_scc_example_light.svg#gh-dark-mode-only)

For the graph above ($A \to B \to C \to A$, $A \to D$, $C \to D$) the components are $\{A, B, C\}$ and $\{D\}$. **Kosaraju's algorithm** uses two DFS passes:

1. Run DFS on $G$ and number the vertices by the order in which they **finish** (postorder). A finishes last (4), then B (3), C (2) and D (1).
2. Build the **reverse graph** $G^R$ (every edge flipped; Problem 40).
3. Run DFS on $G^R$, starting new searches at the **highest-numbered unvisited vertex**. Each search tree is exactly one SCC.

![topological_order_a show-in-dark](assets/p18_reverse_graph_numbered_dark.svg#gh-light-mode-only)
![topological_order_a show-in-light](assets/p18_reverse_graph_numbered_light.svg#gh-dark-mode-only)

DFS on $G^R$ from A (number 4) reaches C and B and nothing else (the dashed edges lead to finished vertices), so $\{A, B, C\}$ is one component; the next start is D, giving $\{D\}$.

![topological_order_b show-in-dark](assets/p18_second_dfs_dark.svg#gh-light-mode-only)
![topological_order_b show-in-light](assets/p18_second_dfs_light.svg#gh-dark-mode-only)

Why it works: the vertex that finishes last in $G$ lies in a _source_ component of the condensation (the DAG of components), which in $G^R$ can reach nothing but itself. $O(V + E)$; the components come out in topological order of the condensation.

**Tarjan's algorithm** finds them in a single DFS: keep a stack of open vertices and the usual `index`/`lowlink` numbers; when a vertex finishes with $\text{lowlink} = \text{index}$ it is the root of a component, and the vertices above it on the stack form that component. $O(V + E)$, components in reverse topological order. `condensation` contracts every SCC to a vertex; the result is always a DAG.

```python
def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for successors in graph.values():
        for v in successors:
            seen.setdefault(v)
    return list(seen)


def kosaraju_scc(graph: Mapping[V, Iterable[V]]) -> list[list[V]]:
    nodes = _vertices(graph)
    finished: list[V] = []
    seen: set[V] = set()
    for root in nodes:  # pass 1: finishing order on G
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(graph.get(root, ())))]
        while stack:
            u, successors = stack[-1]
            for v in successors:
                if v not in seen:
                    seen.add(v)
                    stack.append((v, iter(graph.get(v, ()))))
                    break
            else:
                finished.append(u)
                stack.pop()
    reverse: dict[V, list[V]] = {v: [] for v in nodes}
    for u, successors in graph.items():
        for v in successors:
            reverse[v].append(u)
    components: list[list[V]] = []
    assigned: set[V] = set()
    for root in reversed(finished):  # pass 2: DFS on G^R in decreasing finishing order
        if root in assigned:
            continue
        assigned.add(root)
        component = [root]
        stack = [root]
        while stack:
            u = stack.pop()
            for v in reverse[u]:
                if v not in assigned:
                    assigned.add(v)
                    component.append(v)
                    stack.append(v)
        components.append(component)
    return components


def tarjan_scc(graph: Mapping[V, Iterable[V]]) -> list[list[V]]:
    index: dict[V, int] = {}
    low: dict[V, int] = {}
    on_stack: set[V] = set()
    open_vertices: list[V] = []
    components: list[list[V]] = []
    counter = 0
    for root in _vertices(graph):
        if root in index:
            continue
        index[root] = low[root] = counter
        counter += 1
        open_vertices.append(root)
        on_stack.add(root)
        work = [(root, iter(graph.get(root, ())))]
        while work:
            u, successors = work[-1]
            for v in successors:
                if v not in index:
                    index[v] = low[v] = counter
                    counter += 1
                    open_vertices.append(v)
                    on_stack.add(v)
                    work.append((v, iter(graph.get(v, ()))))
                    break
                if v in on_stack:
                    low[u] = min(low[u], index[v])
            else:
                work.pop()
                if work:
                    parent = work[-1][0]
                    low[parent] = min(low[parent], low[u])
                if low[u] == index[u]:  # u is the root of a component
                    component = []
                    while True:
                        w = open_vertices.pop()
                        on_stack.discard(w)
                        component.append(w)
                        if w == u:
                            break
                    components.append(component)
    return components


def condensation(
    graph: Mapping[V, Iterable[V]], components: list[list[V]]
) -> dict[int, set[int]]:
    where = {v: i for i, component in enumerate(components) for v in component}
    dag: dict[int, set[int]] = {i: set() for i in range(len(components))}
    for u, successors in graph.items():
        for v in successors:
            if where[u] != where[v]:
                dag[where[u]].add(where[v])
    return dag
```

### 19. Connected Components (DFS)

**Problem:** Count the connected components of an undirected graph using DFS.
**File:** [`p19_connected_components.py`](implementation/problems/p19_connected_components.py) (also solves Problem 20)

A search from a vertex visits exactly its component. Scan the vertices; whenever one is unvisited, start a new search from it, mark its component visited and count one. $O(V + E)$ with adjacency lists.

```python
def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def count_components_dfs(graph: Mapping[V, Iterable[V]]) -> int:
    seen: set[V] = set()
    count = 0
    for root in _vertices(graph):
        if root in seen:
            continue
        count += 1
        seen.add(root)
        stack = [root]
        while stack:
            u = stack.pop()
            for v in graph.get(u, ()):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    return count


def component_labels(graph: Mapping[V, Iterable[V]]) -> dict[V, int]:
    label: dict[V, int] = {}
    for root in _vertices(graph):
        if root in label:
            continue
        number = len(set(label.values()))
        label[root] = number
        stack = [root]
        while stack:
            u = stack.pop()
            for v in graph.get(u, ()):
                if v not in label:
                    label[v] = number
                    stack.append(v)
    return label
```

### 20. Connected Components (BFS)

**Problem:** The same with BFS.

Only the container changes (a queue instead of a stack); the count and the cost are the same.

```python
def count_components_bfs(graph: Mapping[V, Iterable[V]]) -> int:
    seen: set[V] = set()
    count = 0
    for root in _vertices(graph):
        if root in seen:
            continue
        count += 1
        seen.add(root)
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in graph.get(u, ()):
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
    return count
```

### 21. Spanning Tree

**Problem:** Find a spanning tree of an undirected connected graph in $O(E)$.
**File:** [`p21_spanning_tree.py`](implementation/problems/p21_spanning_tree.py) (also solves Problem 22)

Run DFS (or BFS) from any vertex; the edges along which a **new** vertex is discovered form a spanning tree: they reach every vertex, and there is no cycle because each vertex is entered once through one edge. That is $V - 1$ edges in $O(V + E) = O(E)$ time, since a connected graph has $E \ge V - 1$.

```python
def spanning_tree_dfs(graph: Mapping[V, Iterable[V]], start: V) -> list[tuple[V, V]]:
    seen = {start}
    tree: list[tuple[V, V]] = []
    stack = [(start, iter(graph.get(start, ())))]
    while stack:
        u, neighbours = stack[-1]
        for v in neighbours:
            if v not in seen:
                seen.add(v)
                tree.append((u, v))
                stack.append((v, iter(graph.get(v, ()))))
                break
        else:
            stack.pop()
    return tree
```

### 22. BFS Spanning Tree

**Problem:** Generate a BFS spanning tree.

Same idea with a queue. In a BFS tree every tree path from the root is a **shortest path** of the graph (the depth of a vertex is its distance from the root).

```python
def spanning_tree_bfs(graph: Mapping[V, Iterable[V]], start: V) -> list[tuple[V, V]]:
    seen = {start}
    tree: list[tuple[V, V]] = []
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph.get(u, ()):
            if v not in seen:
                seen.add(v)
                tree.append((u, v))
                queue.append(v)
    return tree
```

### 23. Cycle (Undirected)

**Problem:** Check whether an undirected graph contains a cycle.
**File:** [`p23_cycle_undirected.py`](implementation/problems/p23_cycle_undirected.py)

- **DFS with parent tracking:** meeting an already visited vertex that is _not the parent_ means a second route to it, hence a cycle ($O(V + E)$; the graph must be simple).
- **Edge count:** a forest with $c$ components has exactly $V - c$ edges, so the graph has a cycle iff $E > V - c$.
- **Union-find:** an edge whose ends are already in one set closes a cycle; also works as edges stream in.

```python
def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def has_cycle_dfs(graph: Mapping[V, Iterable[V]]) -> bool:
    seen: set[V] = set()
    for root in _vertices(graph):
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, None, iter(graph.get(root, ())))]
        while stack:
            u, parent, neighbours = stack[-1]
            for v in neighbours:
                if v == parent:
                    continue
                if v in seen:
                    return True
                seen.add(v)
                stack.append((v, u, iter(graph.get(v, ()))))
                break
            else:
                stack.pop()
    return False


def has_cycle_edge_count(graph: Mapping[V, Iterable[V]]) -> bool:
    nodes = _vertices(graph)
    edges = sum(len(list(graph.get(u, ()))) for u in nodes) // 2
    components = 0
    seen: set[V] = set()
    for root in nodes:
        if root in seen:
            continue
        components += 1
        seen.add(root)
        stack = [root]
        while stack:
            u = stack.pop()
            for v in graph.get(u, ()):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    return edges > len(nodes) - components


def has_cycle_union_find(vertices: Iterable[V], edges: Iterable[tuple[V, V]]) -> bool:
    parent: dict[V, V] = {v: v for v in vertices}

    def find(x: V) -> V:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        a, b = find(u), find(v)
        if a == b:
            return True
        parent[a] = b
    return False
```

### 24. Cycle (Directed)

**Problem:** Check whether a directed graph is acyclic, and find a cycle if not.
**File:** [`p24_cycle_directed.py`](implementation/problems/p24_cycle_directed.py)

![triangle_dag show-in-dark](assets/p24_dag_two_routes_dark.svg#gh-light-mode-only)
![triangle_dag show-in-light](assets/p24_dag_two_routes_light.svg#gh-dark-mode-only)

The undirected rule gives **false alarms** here: in the graph above vertex 3 is reached twice (directly from 1 and through 2), yet there is no directed cycle. Use the three colours of Section 9.5: an edge to a **grey** vertex (an ancestor still being explored) is a back edge and proves a cycle; an edge to a black vertex is harmless. $O(V + E)$.

```python
def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def find_cycle_directed(graph: Mapping[V, Iterable[V]]) -> list[V] | None:
    state: dict[V, int] = {}  # 1 = gray (on the stack), 2 = black (finished)
    for root in _vertices(graph):
        if root in state:
            continue
        state[root] = 1
        path = [root]
        stack = [iter(graph.get(root, ()))]
        while stack:
            for v in stack[-1]:
                if state.get(v) == 1:  # a back edge: the cycle is the path from v onwards
                    return path[path.index(v):] + [v]
                if v not in state:
                    state[v] = 1
                    path.append(v)
                    stack.append(iter(graph.get(v, ())))
                    break
            else:
                state[path.pop()] = 2
                stack.pop()
    return None


def has_cycle_directed(graph: Mapping[V, Iterable[V]]) -> bool:
    return find_cycle_directed(graph) is not None
```

### 25. DAG Depth

**Problem:** Compute the depth of a DAG: the number of edges on its longest path.
**File:** [`p25_depth_in_dag.py`](implementation/problems/p25_depth_in_dag.py)

Process the vertices in topological order: $\text{depth}(v) = 0$ for a source and $1 + \max \text{depth}(u)$ over the edges $u \to v$ otherwise; the DAG's depth is the maximum. (The longest path is NP-hard in a general graph, but a DAG makes it a simple dynamic programme.) $O(V + E)$.

```python
def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def longest_path(graph: Mapping[V, Iterable[V]]) -> list[V]:
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    queue = deque(v for v in nodes if indegree[v] == 0)
    depth = dict.fromkeys(nodes, 0)
    best_parent: dict[V, V | None] = dict.fromkeys(nodes)
    processed = 0
    while queue:
        u = queue.popleft()
        processed += 1
        for v in graph.get(u, ()):
            if depth[u] + 1 > depth[v]:
                depth[v] = depth[u] + 1
                best_parent[v] = u
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if processed != len(nodes):
        raise ValueError("the graph has a directed cycle")
    if not nodes:
        return []
    end = max(nodes, key=lambda v: depth[v])
    path = [end]
    while best_parent[path[-1]] is not None:
        path.append(best_parent[path[-1]])
    return path[::-1]


def dag_depth(graph: Mapping[V, Iterable[V]]) -> int:
    return max(len(longest_path(graph)) - 1, 0)
```

### 26. Count Topological Sorts

**Problem:** How many topological sorts exist for a DAG made of 3 stages with 2 independent vertices each?
**File:** [`p26_count_topological_sorts.py`](implementation/problems/p26_count_topological_sorts.py)

![diamond_chain show-in-dark](assets/p26_diamond_chain_dark.svg#gh-light-mode-only)
![diamond_chain show-in-light](assets/p26_diamond_chain_light.svg#gh-dark-mode-only)

The hubs fix the order of the stages and the two independent vertices of each stage can appear in either order ($2! = 2$), independently: $2 \cdot 2 \cdot 2 = 2^3 = 8$. In general the number of topological sorts is the number of **linear extensions** of the partial order, which is #P-complete; for up to 20 vertices a subset dynamic programme counts them in $O(2^V \cdot V)$: $\text{ways}(S)$ counts the orderings of a predecessor-closed set $S$, and each ordering ends with a vertex that has no successor in $S$.

```python
def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def diamond_chain(stages: int) -> dict[str, list[str]]:
    graph: dict[str, list[str]] = {"h0": []}
    for i in range(1, stages + 1):
        graph[f"h{i - 1}"] = [f"a{i}", f"b{i}"]
        graph[f"a{i}"] = [f"h{i}"]
        graph[f"b{i}"] = [f"h{i}"]
        graph[f"h{i}"] = []
    return graph


def count_topological_sorts(graph: Mapping[V, Iterable[V]]) -> int:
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
```

### 27. Unique Topological Order

**Problem:** Determine whether a directed graph has a unique topological ordering.
**File:** [`p27_unique_topological_order.py`](implementation/problems/p27_unique_topological_order.py)

A DAG has a unique topological order **iff** it contains a directed Hamiltonian path, i.e. there is an edge between every two consecutive vertices of a topological order. Equivalently, in Kahn's algorithm the queue of in-degree-0 vertices **never holds more than one vertex**. Both tests are $O(V + E)$.

```python
def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def unique_topological_order(graph: Mapping[V, Iterable[V]]) -> list[V] | None:
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    queue = deque(v for v in nodes if indegree[v] == 0)
    order: list[V] = []
    while queue:
        if len(queue) > 1:  # two vertices are ready: either could come first
            return None
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, ()):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    return order if len(order) == len(nodes) else None


def unique_by_hamiltonian_path(graph: Mapping[V, Iterable[V]]) -> list[V] | None:
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    queue = deque(v for v in nodes if indegree[v] == 0)
    order: list[V] = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, ()):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(nodes):
        return None
    for u, v in zip(order, order[1:]):
        if v not in graph.get(u, ()):
            return None
    return order
```

---

### 28. Minimum Semesters

**Problem:** Courses and prerequisites form a directed graph (edge prerequisite → course). A student may take any number of courses per semester. What is the minimum number of semesters needed?
**File:** [`p28_course_schedule.py`](implementation/problems/p28_course_schedule.py) (also solves Problems 29 and 30)

Run Kahn's algorithm **by levels**: in semester $k$ take every course whose prerequisites are all done, remove them and decrement the in-degrees of their successors. The number of levels is the answer, which equals **1 + the depth of the DAG** (the longest prerequisite chain): a chain of $d$ courses forces $d$ separate semesters, and the level schedule never needs more. $O(V + E)$; a prerequisite cycle makes the curriculum impossible (`ValueError`).

```python
def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def schedule_by_semester(prerequisites: Mapping[V, Iterable[V]]) -> list[list[V]]:
    nodes = _vertices(prerequisites)
    remaining = dict.fromkeys(nodes, 0)
    for successors in prerequisites.values():
        for v in successors:
            remaining[v] += 1
    available = [v for v in nodes if remaining[v] == 0]
    semesters: list[list[V]] = []
    taken = 0
    while available:
        semesters.append(available)
        taken += len(available)
        following: list[V] = []
        for u in available:
            for v in prerequisites.get(u, ()):
                remaining[v] -= 1
                if remaining[v] == 0:
                    following.append(v)
        available = following
    if taken != len(nodes):
        raise ValueError("the prerequisites contain a cycle")
    return semesters


def minimum_semesters(prerequisites: Mapping[V, Iterable[V]]) -> int:
    return len(schedule_by_semester(prerequisites))
```

### 29. One Course per Semester

**Problem:** Design a schedule for a student who takes one course per semester.

Any topological order works: take the courses in that sequence. $O(V + E)$.

```python
def schedule_one_per_semester(prerequisites: Mapping[V, Iterable[V]]) -> list[V]:
    return [course for semester in schedule_by_semester(prerequisites) for course in semester]
```

### 30. All Courses per Semester

**Problem:** Design a schedule for a student who takes every available course each semester.

This is exactly the level schedule of Problem 28: `schedule_by_semester` returns the courses of each semester (for example `[['Math1'], ['Math2', 'Phys1'], ['Calc', 'Phys2']]`).

### 31. LCA in a DAG

**Problem:** Find the lowest common ancestor (LCA) of two vertices $v$ and $w$ of a DAG. An edge $u \to x$ means $u$ is a parent of $x$; the ancestors of $x$ are all vertices with a path to $x$ (including $x$).
**File:** [`p31_lca_dag.py`](implementation/problems/p31_lca_dag.py)

In a DAG a vertex can have several parents, so there can be **several** "lowest" common ancestors. The chapter's rule picks one: the **height** of a vertex is the length of the longest path from a root to it, and the common ancestor of maximum height is an LCA. This is a real _lowest_ common ancestor: if another common ancestor $z$ were a _descendant_ of that vertex $u$, then $z$ would have a longer path from a root than $u$, contradicting maximality. Ties between equal heights are broken by vertex order; `lowest_common_ancestors` returns all of them. $O(V + E)$: heights by one topological pass, ancestors by a reverse search.

```python
def heights(graph: Mapping[V, Iterable[V]]) -> dict[V, int]:
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    height = dict.fromkeys(nodes, 0)
    queue = deque(v for v in nodes if indegree[v] == 0)
    done = 0
    while queue:
        u = queue.popleft()
        done += 1
        for v in graph.get(u, ()):
            height[v] = max(height[v], height[u] + 1)
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if done != len(nodes):
        raise ValueError("the graph has a directed cycle")
    return height


def lca_by_height(graph: Mapping[V, Iterable[V]], v: V, w: V) -> V | None:
    parents = _parents(graph)
    common = _ancestors(parents, v) & _ancestors(parents, w)
    if not common:
        return None
    height = heights(graph)
    order = {u: i for i, u in enumerate(_vertices(graph))}
    return max(common, key=lambda u: (height[u], -order[u]))


def lowest_common_ancestors(graph: Mapping[V, Iterable[V]], v: V, w: V) -> set[V]:
    parents = _parents(graph)
    common = _ancestors(parents, v) & _ancestors(parents, w)
    below = set()  # common ancestors that are proper ancestors of another common ancestor
    for u in common:
        below |= _ancestors(parents, u) - {u}
    return common - below
```

### 32. Shortest Ancestral Path

**Problem:** An ancestral path between $v$ and $w$ goes up from $v$ to a common ancestor $x$ and down to $w$. Find a shortest one.
**File:** [`p32_shortest_ancestral_path.py`](implementation/problems/p32_shortest_ancestral_path.py)

Run BFS **backwards** (along reversed edges, towards ancestors) from $v$ and from $w$: this gives the distances $\text{dist}_v[x]$ and $\text{dist}_w[x]$ for every common ancestor $x$. The shortest ancestral path uses the common ancestor that minimises $\text{dist}_v[x] + \text{dist}_w[x]$. Two BFS passes and a scan: $O(V + E)$. It need not pass through the lowest common ancestor of Problem 31.

```python
def _ancestor_bfs(
    parents: Mapping[V, list[V]], start: V
) -> tuple[dict[V, int], dict[V, V]]:
    dist = {start: 0}
    toward: dict[V, V] = {}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for p in parents.get(u, ()):
            if p not in dist:
                dist[p] = dist[u] + 1
                toward[p] = u
                queue.append(p)
    return dist, toward


def shortest_ancestral_path(
    graph: Mapping[V, Iterable[V]], v: V, w: V
) -> tuple[int, V, list[V]] | None:
    parents: dict[V, list[V]] = {}
    for u, successors in graph.items():
        for x in successors:
            parents.setdefault(x, []).append(u)
    dist_v, toward_v = _ancestor_bfs(parents, v)
    dist_w, toward_w = _ancestor_bfs(parents, w)
    common = [x for x in dist_v if x in dist_w]
    if not common:
        return None
    best = min(common, key=lambda x: dist_v[x] + dist_w[x])
    up = [best]
    while up[-1] != v:
        up.append(toward_v[up[-1]])
    down = [best]
    while down[-1] != w:
        down.append(toward_w[down[-1]])
    return dist_v[best] + dist_w[best], best, up[::-1] + down[1:]
```

### 33. Graph Isomorphism

**Problem:** Two graphs $G_1, G_2$ are isomorphic if there is a bijection $f$ between their vertices such that $\{u, v\}$ is an edge of $G_1$ iff $\{f(u), f(v)\}$ is an edge of $G_2$ (equivalently, for some vertex ordering the adjacency matrices are equal). Decide whether two graphs are isomorphic.
**File:** [`p33_graph_isomorphism.py`](implementation/problems/p33_graph_isomorphism.py)

![open_boxes show-in-dark](assets/p33_isomorphic_drawings_dark.svg#gh-light-mode-only)
![open_boxes show-in-light](assets/p33_isomorphic_drawings_light.svg#gh-dark-mode-only)

The figure shows one shape, a path on four vertices, in four orientations: isomorphic graphs can look different when drawn. No polynomial algorithm is known for the general problem (it is in NP, but not known to be NP-complete or in P; Babai's quasi-polynomial algorithm is the best result). In practice:

1. **Invariants** rule out most pairs cheaply: the number of vertices and edges, the sorted degree sequence, and a finer signature (a vertex's degree with the sorted degrees of its neighbours). A mismatch proves the graphs are _not_ isomorphic; a match proves nothing.
2. **Backtracking** builds the bijection vertex by vertex: a vertex may only be mapped to an unused vertex with the same signature that is adjacent to the images of exactly the already mapped neighbours. Dead ends are abandoned at once; exponential in the worst case, fast on typical graphs.

```python
def find_isomorphism(
    g1: Mapping[Hashable, Iterable[Hashable]], g2: Mapping[Hashable, Iterable[Hashable]]
) -> dict[Hashable, Hashable] | None:
    a, b = _symmetric(g1), _symmetric(g2)
    if len(a) != len(b) or sum(map(len, a.values())) != sum(map(len, b.values())):
        return None

    def signature(adj: dict, v: Hashable) -> tuple:
        return (len(adj[v]), tuple(sorted(len(adj[x]) for x in adj[v])))

    sig_a = {v: signature(a, v) for v in a}
    sig_b = {v: signature(b, v) for v in b}
    if sorted(sig_a.values()) != sorted(sig_b.values()):
        return None
    # order: most constrained first, and keep the mapped part connected where possible
    order: list[Hashable] = []
    placed: set[Hashable] = set()
    for start in sorted(a, key=lambda v: (-len(a[v]), repr(v))):
        if start in placed:
            continue
        queue = [start]
        placed.add(start)
        while queue:
            u = queue.pop(0)
            order.append(u)
            for x in sorted(a[u], key=lambda t: (-len(a[t]), repr(t))):
                if x not in placed:
                    placed.add(x)
                    queue.append(x)
    mapping: dict[Hashable, Hashable] = {}
    used: set[Hashable] = set()

    def extend(i: int) -> bool:
        if i == len(order):
            return True
        u = order[i]
        for candidate in b:
            if candidate in used or sig_b[candidate] != sig_a[u]:
                continue
            if all((x in a[u]) == (mapping[x] in b[candidate]) for x in mapping):
                mapping[u] = candidate
                used.add(candidate)
                if extend(i + 1):
                    return True
                del mapping[u]
                used.discard(candidate)
        return False

    return dict(mapping) if extend(0) else None


def are_isomorphic(
    g1: Mapping[Hashable, Iterable[Hashable]], g2: Mapping[Hashable, Iterable[Hashable]]
) -> bool:
    return find_isomorphism(g1, g2) is not None
```

### 34. Count Graphs

**Problem:** How many simple undirected graphs with $n$ vertices exist: (a) with labelled vertices, and (b) up to isomorphism (the chapter's title asks for _non-isomorphic_ graphs, but its solution counts only labelled ones)?
**File:** [`p34_count_graphs.py`](implementation/problems/p34_count_graphs.py)

**(a) Labelled:** there are $\binom{n}{2}$ possible edges, each present or absent: $2^{\binom{n}{2}}$ graphs. The figure shows the $2^3 = 8$ graphs on three labelled vertices.

![spanning_trees_3_vertices show-in-dark](assets/p34_labelled_graphs_3_vertices_dark.svg#gh-light-mode-only)
![spanning_trees_3_vertices show-in-light](assets/p34_labelled_graphs_3_vertices_light.svg#gh-dark-mode-only)

**(b) Non-isomorphic:** isomorphic labelled graphs are related by a permutation of the vertices, so count the orbits of $S_n$ on the labelled graphs with **Burnside's lemma**: the number of orbits is the average, over the $n!$ permutations, of the number of graphs the permutation leaves unchanged. A permutation with cycle lengths $c_1, \dots, c_k$ fixes a graph iff the graph is a union of orbits of vertex _pairs_; there are $\sum \lfloor c_i/2 \rfloor + \sum_{i<j} \gcd(c_i, c_j)$ pair orbits, so $2^{\text{that}}$ fixed graphs. Permutations of one cycle type contribute equally, so only the partitions of $n$ are visited. The result is

| $n$            | 1   | 2   | 3   | 4   | 5    | 6     | 7       | 8         |
| -------------- | --- | --- | --- | --- | ---- | ----- | ------- | --------- |
| labelled       | 1   | 2   | 8   | 64  | 1024 | 32768 | 2097152 | 268435456 |
| non-isomorphic | 1   | 2   | 4   | 11  | 34   | 156   | 1044    | 12346     |

The file checks the Burnside count against a brute-force count of canonical forms for $n \le 5$.

```python
def labelled_graphs(n: int) -> int:
    return 2 ** comb(n, 2)


def unlabelled_graphs(n: int) -> int:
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
```

### 35. Hamiltonian Path in a DAG

**Problem:** Design an $O(V + E)$ algorithm that decides whether a DAG has a Hamiltonian path (a path visiting every vertex exactly once).
**File:** [`p35_hamiltonian_path_dag.py`](implementation/problems/p35_hamiltonian_path_dag.py)

(For general graphs the problem is NP-complete.) Compute a topological order $u_1, \dots, u_V$. Every edge goes forward in it, so a path visits vertices in increasing position, and a path through _all_ vertices must use exactly this order: it exists iff the edge $u_i \to u_{i+1}$ exists for **every consecutive pair**. A topological sort and $V - 1$ edge look-ups: $O(V + E)$. This is the same condition as "the topological order is unique" (Problem 27).

```python
def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def hamiltonian_path_dag(graph: Mapping[V, Iterable[V]]) -> list[V] | None:
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    queue = deque(v for v in nodes if indegree[v] == 0)
    order: list[V] = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, ()):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(nodes):
        return None
    for u, v in zip(order, order[1:]):
        if v not in graph.get(u, ()):
            return None
    return order
```

### 36. Count Labelled Trees (Cayley)

**Problem:** How many distinct labelled trees exist on $n$ vertices?
**File:** [`p36_cayley_formula.py`](implementation/problems/p36_cayley_formula.py) (also solves Problem 37)

**Cayley's formula: $n^{n-2}$.** The cases $n = 2$ (one tree) and $n = 3$ (three trees, one for each choice of the middle vertex) are in the figure.

![cayley_formula_table show-in-dark](assets/p36_cayley_table_dark.svg#gh-light-mode-only)
![cayley_formula_table show-in-light](assets/p36_cayley_table_light.svg#gh-dark-mode-only)

The classic proof is a bijection with **Prufer sequences**: a labelled tree corresponds to a sequence of $n - 2$ labels from $1 \dots n$ (repeatedly remove the smallest leaf and write down the label of its neighbour), and every such sequence decodes to a tree, giving $n^{n-2}$ sequences. The file implements both directions and enumerates all trees for $n \le 7$ to confirm the count.

```python
def count_labelled_trees(n: int) -> int:
    if n < 1:
        raise ValueError("n must be positive")
    return 1 if n <= 2 else n ** (n - 2)


def prufer_decode(sequence: list[int]) -> list[tuple[int, int]]:
    n = len(sequence) + 2
    if any(not 0 <= x < n for x in sequence):
        raise ValueError("labels must lie in 0 .. n - 1")
    degree = [1] * n
    for x in sequence:
        degree[x] += 1
    leaves = [v for v in range(n) if degree[v] == 1]
    heapq.heapify(leaves)
    edges = []
    for x in sequence:
        leaf = heapq.heappop(leaves)
        edges.append((min(leaf, x), max(leaf, x)))
        degree[x] -= 1
        if degree[x] == 1:
            heapq.heappush(leaves, x)
    last_two = sorted((heapq.heappop(leaves), heapq.heappop(leaves)))
    edges.append((last_two[0], last_two[1]))
    return edges


def prufer_encode(n: int, edges: list[tuple[int, int]]) -> list[int]:
    neighbours: list[set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        neighbours[u].add(v)
        neighbours[v].add(u)
    leaves = [v for v in range(n) if len(neighbours[v]) == 1]
    heapq.heapify(leaves)
    sequence = []
    for _ in range(n - 2):
        leaf = heapq.heappop(leaves)
        (parent,) = neighbours[leaf]
        sequence.append(parent)
        neighbours[parent].discard(leaf)
        if len(neighbours[parent]) == 1:
            heapq.heappush(leaves, parent)
    return sequence
```

### 37. Spanning Trees of $K_n$

**Problem:** How many spanning trees does the complete labelled graph $K_n$ have?

The spanning trees of $K_n$ are exactly the labelled trees on $n$ vertices, so the answer is again $n^{n-2}$ (Problem 36). For an **arbitrary** graph, Kirchhoff's **matrix-tree theorem** counts spanning trees: delete one row and the same column of the Laplacian $L = D - A$ and take the determinant. For $K_n$ this gives $n^{n-2}$ again; the file computes it with exact fractions and checks it against brute force.

```python
def count_spanning_trees(n: int, edges: list[tuple[int, int]]) -> int:
    if n == 1:
        return 1
    laplacian = [[Fraction(0)] * n for _ in range(n)]
    for u, v in edges:
        if u != v:
            laplacian[u][u] += 1
            laplacian[v][v] += 1
            laplacian[u][v] -= 1
            laplacian[v][u] -= 1
    matrix = [row[1:] for row in laplacian[1:]]  # delete the first row and column
    size = n - 1
    determinant = Fraction(1)
    for col in range(size):
        pivot = next((r for r in range(col, size) if matrix[r][col] != 0), None)
        if pivot is None:
            return 0
        if pivot != col:
            matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
            determinant = -determinant
        determinant *= matrix[col][col]
        for r in range(col + 1, size):
            factor = matrix[r][col] / matrix[col][col]
            for c in range(col, size):
                matrix[r][c] -= factor * matrix[col][c]
    return int(determinant)
```

### 38. Hamiltonian Cycle

**Problem:** A Hamiltonian cycle visits every vertex exactly once and returns to the start. Decide whether a graph has one.
**File:** [`p38_hamiltonian_cycle.py`](implementation/problems/p38_hamiltonian_cycle.py)

The problem is **NP-complete** (so is Hamiltonian _path_); no polynomial algorithm and no simple necessary-and-sufficient condition is known.

- **Necessary:** the graph is connected, every vertex has degree $\ge 2$, and there is no cut vertex.
- **Sufficient (Dirac, 1952):** a simple graph with $n \ge 3$ vertices in which every vertex has degree **at least $n/2$** has a Hamiltonian cycle (the original sentence was cut off before "$n/2$"). Ore's condition is weaker: $\deg(u) + \deg(v) \ge n$ for every non-adjacent pair. The converse is false: a plain cycle has degree 2 and a Hamiltonian cycle.
- The **Petersen graph** (10 vertices, 3-regular) has Hamiltonian _paths_ but **no Hamiltonian cycle**.

![petersen_graph show-in-dark](assets/p38_petersen_graph_dark.svg#gh-light-mode-only)
![petersen_graph show-in-light](assets/p38_petersen_graph_light.svg#gh-dark-mode-only)

Two exact algorithms: the **Held-Karp bitmask DP** ($\text{reach}[S]$ is the set of vertices at which a path from vertex 0 covering exactly $S$ can end) takes $O(2^n n^2)$ time and $O(2^n)$ space, far better than $n!$ permutations; **backtracking** extends a path vertex by vertex and backs up at dead ends (exponential, tiny memory).

```python
def satisfies_dirac(graph: Graph) -> bool:
    n = len(graph)
    return n >= 3 and all(2 * len(neighbours) >= n for neighbours in graph.values())


def hamiltonian_cycle_dp(graph: Graph) -> list[int] | None:
    n = len(graph)
    if n < 3:
        return None
    if n > 20:
        raise ValueError("limited to 20 vertices")
    nodes = sorted(graph)
    index = {v: i for i, v in enumerate(nodes)}
    adjacency = [0] * n
    for v, neighbours in graph.items():
        for w in neighbours:
            adjacency[index[v]] |= 1 << index[w]
    full = (1 << n) - 1
    reach = [0] * (1 << n)  # reach[mask]: bit v set = a path from 0 covering mask can end at v
    reach[1] = 1
    for mask in range(1, 1 << n):
        ends = reach[mask]
        if not ends or not mask & 1:
            continue
        for v in range(n):
            if ends >> v & 1:
                candidates = adjacency[v] & ~mask
                while candidates:
                    low = candidates & -candidates
                    reach[mask | low] |= low
                    candidates ^= low
    closing = [v for v in range(n) if reach[full] >> v & 1 and adjacency[v] & 1]
    if not closing:
        return None
    backwards: list[int] = []  # the path is recovered from its last vertex back to vertex 0
    current, mask = closing[0], full
    while mask != 1:
        backwards.append(current)
        previous_mask = mask ^ (1 << current)
        current = next(
            u for u in range(n) if reach[previous_mask] >> u & 1 and adjacency[u] >> current & 1
        )
        mask = previous_mask
    cycle = [0, *reversed(backwards), 0]
    return [nodes[i] for i in cycle]


def hamiltonian_cycle_backtracking(graph: Graph) -> list[int] | None:
    nodes = sorted(graph)
    n = len(nodes)
    if n < 3:
        return None
    start = nodes[0]
    path = [start]
    on_path = {start}
    stack = [iter(graph[start])]
    while stack:
        for v in stack[-1]:
            if v in on_path:
                if v == start and len(path) == n:
                    return path + [start]
                continue
            path.append(v)
            on_path.add(v)
            stack.append(iter(graph[v]))
            break
        else:
            stack.pop()
            on_path.discard(path.pop())
    return None
```

### 39. Dijkstra vs. Prim

**Problem:** What is the difference between Dijkstra's and Prim's algorithms?
**File:** [`p39_dijkstra_vs_prim.py`](implementation/problems/p39_dijkstra_vs_prim.py)

Both grow a tree from a start vertex, repeatedly taking the cheapest candidate from a priority queue. They differ in what "cheapest" means: **Dijkstra** keys an edge by the _total path length_ $\text{dist}[u] + w(u, v)$ and builds a **shortest-path tree**; **Prim** keys it by the edge's _own weight_ $w(u, v)$ and builds a **minimum spanning tree**. The trees differ in general: for the triangle $A - B = 2$, $B - C = 2$, $A - C = 3$ the shortest-path tree from $A$ uses $A - B$ and $A - C$ (weight 5), while the MST uses $A - B$ and $B - C$ (weight 4). The function below is **one** algorithm with a switch, so the only difference is the line that computes the heap key.

```python
def greedy_tree(
    graph: Mapping[V, Mapping[V, float]], start: V, algorithm: str = "dijkstra"
) -> tuple[dict[V, V | None], float]:
    if algorithm not in ("dijkstra", "prim"):
        raise ValueError("algorithm must be 'dijkstra' or 'prim'")
    counter = itertools.count()
    parent: dict[V, V | None] = {start: None}
    dist: dict[V, float] = {start: 0}
    total: float = 0
    heap: list[tuple[float, int, V, V]] = []

    def offer(u: V) -> None:
        for v, w in graph.get(u, {}).items():
            if v not in parent:
                key = dist[u] + w if algorithm == "dijkstra" else w  # the ONLY difference
                heapq.heappush(heap, (key, next(counter), u, v))

    offer(start)
    while heap:
        key, _, u, v = heapq.heappop(heap)
        if v in parent:
            continue
        parent[v] = u
        w = graph[u][v]
        dist[v] = dist[u] + w
        total += w
        offer(v)
    return parent, total
```

### 40. Reverse Graph

**Problem:** Give an algorithm that returns the reverse (transpose) $G^R$ of a directed graph: every edge $u \to v$ replaced by $v \to u$.
**File:** [`p40_reverse_graph.py`](implementation/problems/p40_reverse_graph.py)

Scan every adjacency list once and, for each edge $u \to v$, append $u$ to the list of $v$ in the new graph: $O(V + E)$ (a matrix needs $O(V^2)$: it is just transposed). Reversing twice gives back the original. $G^R$ is the ingredient of Kosaraju's algorithm (Problem 18) and answers "who points to me?" (the ancestors of a vertex are reachable from it in $G^R$).

```python
def reverse_graph(graph: Mapping[V, Iterable[V]]) -> dict[V, list[V]]:
    reverse: dict[V, list[V]] = {u: [] for u in graph}
    for u, successors in graph.items():
        for v in successors:
            reverse.setdefault(v, []).append(u)
    return reverse


def reverse_weighted_graph(graph: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    reverse: dict[V, dict[V, float]] = {u: {} for u in graph}
    for u, successors in graph.items():
        for v, w in successors.items():
            reverse.setdefault(v, {})[u] = w
    return reverse
```

### 41. Travelling Salesman

**Problem:** Given cities and the distance between every pair, find the shortest tour that visits every city once and returns to the start. (The original said "at least once"; with revisits allowed the problem is the same one on the _metric closure_, the shortest-path distances.)
**File:** [`p41_travelling_salesman.py`](implementation/problems/p41_travelling_salesman.py)

TSP is **NP-hard**. Practical approaches:

- **Exact:** the Held-Karp bitmask DP, $O(2^n n^2)$ time and $O(2^n n)$ space ($n \le 15$ here), much better than the $(n-1)!$ tours of brute force.
- **2-approximation for metric instances** (the triangle inequality holds): build an MST, visit its vertices in **DFS preorder** and shortcut repeats. The tree weighs at most the optimal tour (a tour minus one edge is a spanning tree), the full DFS walk costs twice the tree, and shortcuts never increase a metric distance, so the tour costs **at most twice the optimum**. (Christofides' algorithm improves this to 1.5.)

```python
def tsp_held_karp(distance: list[list[float]]) -> tuple[float, list[int]]:
    n = len(distance)
    if n > 15:
        raise ValueError("limited to 15 cities")
    if n == 1:
        return 0, [0, 0]
    # best[mask][j]: cheapest path from city 0 through the cities in `mask` ending at j
    best = [[inf] * n for _ in range(1 << n)]
    parent = [[-1] * n for _ in range(1 << n)]
    best[1][0] = 0
    for mask in range(1, 1 << n):
        if not mask & 1:
            continue
        for j in range(n):
            cost = best[mask][j]
            if cost == inf:
                continue
            for k in range(1, n):
                if mask >> k & 1:
                    continue
                candidate = cost + distance[j][k]
                if candidate < best[mask | 1 << k][k]:
                    best[mask | 1 << k][k] = candidate
                    parent[mask | 1 << k][k] = j
    full = (1 << n) - 1
    last = min(range(1, n), key=lambda j: best[full][j] + distance[j][0])
    total = best[full][last] + distance[last][0]
    tour = [0]
    mask, current = full, last
    while current != 0:
        tour.append(current)
        previous = parent[mask][current]
        mask ^= 1 << current
        current = previous
    tour.append(0)
    return total, [0] + tour[1:-1][::-1] + [0]  # the path was rebuilt backwards


def tsp_mst_2_approximation(distance: list[list[float]]) -> tuple[float, list[int]]:
    n = len(distance)
    if n == 1:
        return 0, [0, 0]
    in_tree = [False] * n  # Prim's algorithm on the complete graph, O(n^2)
    key = [inf] * n
    parent = [-1] * n
    key[0] = 0
    children: list[list[int]] = [[] for _ in range(n)]
    for _ in range(n):
        u = min((v for v in range(n) if not in_tree[v]), key=lambda v: key[v])
        in_tree[u] = True
        if parent[u] >= 0:
            children[parent[u]].append(u)
        for v in range(n):
            if not in_tree[v] and distance[u][v] < key[v]:
                key[v] = distance[u][v]
                parent[v] = u
    tour = []
    stack = [0]
    while stack:  # DFS preorder of the tree = the tour with shortcuts
        u = stack.pop()
        tour.append(u)
        stack.extend(reversed(children[u]))
    tour.append(0)
    return tour_cost(distance, tour), tour
```

### 42. Bipartite Matching

**Problem:** A graph is **bipartite** if its vertices split into $V_1, V_2$ so that every edge joins the two sets (equivalently, it has no odd cycle). A **matching** is a set of edges no two of which share a vertex; a **maximum matching** has the most edges and a **perfect matching** covers every vertex. Compute a maximum matching.
**File:** [`p42_bipartite_matching.py`](implementation/problems/p42_bipartite_matching.py) (also solves Problem 43)

![bipartite_graph show-in-dark](assets/glossary_bipartite_graph_dark.svg#gh-light-mode-only)
![bipartite_graph show-in-light](assets/glossary_bipartite_graph_light.svg#gh-dark-mode-only)

The figures below show the complete bipartite graphs $K_{2,3}$ and $K_{3,3}$, and the two perfect matchings (dashed and solid) of $K_{2,2}$ between $\{1, 2\}$ and $\{3, 4\}$.

![complete_bipartite show-in-dark](assets/p42_k23_and_k33_dark.svg#gh-light-mode-only)
![complete_bipartite show-in-light](assets/p42_k23_and_k33_light.svg#gh-dark-mode-only)

![four_vertex_pairs show-in-dark](assets/p42_k22_perfect_matchings_dark.svg#gh-light-mode-only)
![four_vertex_pairs show-in-light](assets/p42_k22_perfect_matchings_light.svg#gh-dark-mode-only)

- **Bipartite test:** BFS 2-colouring; an edge between equal colours is an odd cycle. $O(V + E)$.
- **Augmenting paths (Kuhn's algorithm), $O(VE)$:** repeatedly search for an _augmenting path_, an alternating path from an unmatched left vertex to an unmatched right vertex (non-matching, matching, non-matching, ... edges). Flipping the edges along it enlarges the matching by one; when none exists the matching is maximum (Berge's theorem). The original called this the "Hungarian algorithm"; that name belongs to the _weighted_ assignment problem, and this is Kuhn's algorithm (Ford-Fulkerson on a unit network).
- **Hopcroft-Karp, $O(E\sqrt{V})$:** finds a maximal set of shortest augmenting paths per phase (BFS layers, then DFS), needing only $O(\sqrt{V})$ phases.

A bipartite graph is given as `{left vertex: [right vertices]}`.

```python
def bipartition(graph: Mapping[Hashable, Iterable[Hashable]]) -> dict[Hashable, int] | None:
    adjacency: dict[Hashable, set[Hashable]] = {v: set() for v in graph}
    for u, neighbours in graph.items():
        for v in neighbours:
            adjacency.setdefault(v, set())
            adjacency[u].add(v)
            adjacency[v].add(u)
    colour: dict[Hashable, int] = {}
    for root in adjacency:
        if root in colour:
            continue
        colour[root] = 0
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in sorted(adjacency[u], key=repr):
                if v not in colour:
                    colour[v] = 1 - colour[u]
                    queue.append(v)
                elif colour[v] == colour[u]:
                    return None
    return colour


def maximum_matching(graph: Mapping[Hashable, Iterable[Hashable]]) -> dict[Hashable, Hashable]:
    adjacency = {u: list(vs) for u, vs in graph.items()}
    match_left: dict[Hashable, Hashable] = {}
    match_right: dict[Hashable, Hashable] = {}
    for root in adjacency:
        parent: dict[Hashable, Hashable] = {}  # right vertex -> left vertex it was reached from
        queue = deque([root])
        end = None
        while queue and end is None:
            u = queue.popleft()
            for v in adjacency[u]:
                if v in parent:
                    continue
                parent[v] = u
                if v not in match_right:  # an unmatched woman: the alternating path ends here
                    end = v
                    break
                queue.append(match_right[v])
        while end is not None:  # flip the edges along the augmenting path
            u = parent[end]
            previous = match_left.get(u)
            match_left[u] = end
            match_right[end] = u
            end = previous
    return match_left


def hopcroft_karp(graph: Mapping[Hashable, Iterable[Hashable]]) -> dict[Hashable, Hashable]:
    adjacency = {u: list(vs) for u, vs in graph.items()}
    match_left: dict[Hashable, Hashable] = {}
    match_right: dict[Hashable, Hashable] = {}
    infinity = float("inf")
    while True:
        layer: dict[Hashable, float] = {}
        queue = deque()
        for u in adjacency:
            if u not in match_left:
                layer[u] = 0
                queue.append(u)
        found = False
        while queue:  # BFS: layers of left vertices along alternating paths
            u = queue.popleft()
            for v in adjacency[u]:
                w = match_right.get(v)
                if w is None:
                    found = True
                elif w not in layer:
                    layer[w] = layer[u] + 1
                    queue.append(w)
        if not found:
            return match_left
        pointer = dict.fromkeys(adjacency, 0)
        for root in [u for u in adjacency if u not in match_left]:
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
                        for left, right in zip(stack, via):
                            match_left[left] = right
                            match_right[right] = left
                        break
                    if layer.get(w, infinity) == layer[u] + 1:
                        stack.append(w)
                        via.append(v)
                else:
                    layer[u] = infinity  # a dead end for the rest of this phase
                    stack.pop()
                    if via:
                        via.pop()
```

### 43. Marriage Problem

**Problem:** $M$ men and $N$ women, and a list of compatible pairs. Can every man be married to a compatible partner?

Model it as a bipartite graph (men on one side, women on the other, an edge for each compatible pair): the question is whether a matching covering all men exists. **Hall's theorem:** it does iff every set $S$ of men has at least $|S|$ compatible women, $|N(S)| \ge |S|$. `arrange_marriages` returns a maximum matching and, when some man stays single, a _violating set_ of men that explains why (brute force over subsets, up to 15 men).

```python
def hall_violator(graph: Mapping[Hashable, Iterable[Hashable]]) -> tuple[Hashable, ...] | None:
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
    matching = maximum_matching(compatible)
    if len(matching) == len(compatible):
        return matching, None
    return matching, hall_violator(compatible)
```

### 44. Edges of $K_{m,n}$

**Problem:** How many edges does the complete bipartite graph $K_{m,n}$ have?
**File:** [`p44_complete_bipartite.py`](implementation/problems/p44_complete_bipartite.py) (also solves Problems 45 and 46)

Every one of the $m$ vertices of $V_1$ is joined to every one of the $n$ vertices of $V_2$: $m \cdot n$ edges.

```python
def complete_bipartite(m: int, n: int) -> dict[str, list[str]]:
    right = [f"R{j}" for j in range(n)]
    return {f"L{i}": list(right) for i in range(m)}


def edge_count(m: int, n: int) -> int:
    return m * n
```

### 45. Regular $K_{m,n}$

**Problem:** If $K_{m,n}$ is $d$-regular, what is the relation between $m$ and $n$?

A vertex of $V_1$ has degree $n$ and a vertex of $V_2$ has degree $m$; regular means all degrees are equal, so $m = n = d$: only the balanced $K_{d,d}$ is regular.

```python
def regular_degree(m: int, n: int) -> int | None:
    return m if m == n else None
```

### 46. Max Matching Size

**Problem:** What is the maximum number of edges in a matching of a bipartite graph with $n$ vertices in total?

Each matching edge uses two different vertices, one from each side, so a matching has at most $\lfloor n/2 \rfloor$ edges. More precisely, at most $\min(|V_1|, |V_2|)$, and $\lfloor n/2 \rfloor$ is reached by the balanced $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$. The file confirms it with the matching algorithm.

```python
def max_matching_edges(n: int) -> int:
    return n // 2
```

### 47. Planar Graphs

**Problem:** Discuss planar graphs: a graph is **planar** if it can be drawn in the plane with no two edges crossing (edges meet only at common vertices). A drawing is a _plane embedding_ and divides the plane into **faces** (regions, including the outer one).
**File:** [`p47_planar_graphs.py`](implementation/problems/p47_planar_graphs.py) (also solves Problem 48)

The first drawing of $K_4$ below has a crossing; redrawn as in the second, it has none, so $K_4$ is planar.

![directed_graph_g show-in-dark](assets/p47_k4_with_crossing_dark.svg#gh-light-mode-only)
![directed_graph_g show-in-light](assets/p47_k4_with_crossing_light.svg#gh-dark-mode-only)

![directed_graph_h show-in-dark](assets/p47_k4_planar_drawing_dark.svg#gh-light-mode-only)
![directed_graph_h show-in-light](assets/p47_k4_planar_drawing_light.svg#gh-dark-mode-only)

Facts (with the corrections to the original, which wrote several inequalities as equalities):

- **Euler's formula.** For a connected plane graph $V - E + F = 2$; with $C$ components $V - E + F = 1 + C$.
- For a simple planar graph with $V \ge 3$: $E \le 3V - 6$; if it also has **no triangles** (for example a bipartite graph), $E \le 2V - 4$. These are upper bounds, not equalities: a tree is planar with $E = V - 1$. Every simple planar graph has a vertex of degree at most 5.
- **Kuratowski / Wagner.** A graph is planar **iff** it contains no subdivision of $K_5$ or $K_{3,3}$ (equivalently, no $K_5$ or $K_{3,3}$ minor).
- The edge bounds are only **necessary** conditions: $K_5$ ($E = 10 > 3 \cdot 5 - 6 = 9$) and $K_{3,3}$ ($E = 9 > 2 \cdot 6 - 4 = 8$) fail them, but the Petersen graph ($E = 15 \le 24$) passes them and is still non-planar.

To make the notions concrete, the file includes a brute-force planarity test: a **rotation system** (the cyclic order of the neighbours around every vertex) describes an embedding on some surface, its faces are found by tracing edge directions, and a connected graph is planar iff some rotation system has $V - E + F = 2$. (Linear-time algorithms of Hopcroft-Tarjan and Boyer-Myrvold exist; they are far more intricate.) For all 1,024 labelled graphs on five vertices it finds exactly one non-planar graph, $K_5$.

```python
def euler_faces(v: int, e: int, components: int = 1) -> int:
    return e - v + 1 + components


def planar_edge_bound(v: int, triangle_free: bool = False) -> int:
    if v < 3:
        return v * (v - 1) // 2
    return 2 * v - 4 if triangle_free else 3 * v - 6


def planar_embedding_faces(graph: dict[int, list[int]]) -> int | None:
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
    for part in _components(graph):
        sub = {v: [w for w in graph[v]] for v in part}
        if len(part) >= 2 and planar_embedding_faces(sub) is None:
            return False
    return True
```

### 48. Faces of $K_{2,3}$

**Problem:** How many faces does a plane drawing of $K_{2,3}$ have?

$V = 2 + 3 = 5$ and $E = 2 \cdot 3 = 6$, so by Euler's formula $F = 2 - V + E = \mathbf{3}$. The file also finds an actual embedding and counts its faces: `planar_embedding_faces` returns 3.

### 49. Graph Colouring

**Problem:** A **$k$-colouring** gives each vertex one of $k$ colours so that adjacent vertices differ; the **chromatic number** $\chi(G)$ is the smallest such $k$. Discuss.
**File:** [`p49_graph_coloring.py`](implementation/problems/p49_graph_coloring.py) (also solves Problem 50)

- $\chi(G) = 1$ iff there are no edges; $\chi(G) = 2$ iff the graph is bipartite with an edge; $\chi(K_n) = n$; an odd cycle needs 3.
- Deciding $\chi(G) \le k$ is **NP-complete** for every $k \ge 3$.
- **Brooks:** $\chi(G) \le \Delta$ (the maximum degree) except for complete graphs and odd cycles; the greedy colouring never needs more than $\Delta + 1$.

Algorithms: BFS 2-colouring (bipartite test, $O(V + E)$); **greedy colouring** (give each vertex the smallest colour unused by its already-coloured neighbours; the **Welsh-Powell** order, by decreasing degree, usually uses fewer colours; not optimal in general); and an exact backtracking search (highest-degree vertex first, never opening a colour more than one above those used, to avoid symmetric duplicates).

```python
def two_coloring(graph: Graph) -> dict[int, int] | None:
    colour: dict[int, int] = {}
    for root in graph:
        if root in colour:
            continue
        colour[root] = 0
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if v not in colour:
                    colour[v] = 1 - colour[u]
                    queue.append(v)
                elif colour[v] == colour[u]:
                    return None
    return colour


def greedy_coloring(graph: Graph, order: list[int] | None = None) -> dict[int, int]:
    colour: dict[int, int] = {}
    for v in order if order is not None else list(graph):
        taken = {colour[u] for u in graph[v] if u in colour}
        colour[v] = next(c for c in range(len(graph) + 1) if c not in taken)
    return colour


def welsh_powell(graph: Graph) -> dict[int, int]:
    return greedy_coloring(graph, sorted(graph, key=lambda v: -len(graph[v])))


def is_k_colorable(graph: Graph, k: int) -> bool:
    order = sorted(graph, key=lambda v: -len(graph[v]))
    colour: dict[int, int] = {}

    def assign(i: int, used: int) -> bool:
        if i == len(order):
            return True
        v = order[i]
        taken = {colour[u] for u in graph[v] if u in colour}
        for c in range(min(used + 1, k)):  # never open a colour more than one above the used ones
            if c not in taken:
                colour[v] = c
                if assign(i + 1, max(used, c + 1)):
                    return True
                del colour[v]
        return False

    return assign(0, 0)


def chromatic_number(graph: Graph) -> int:
    if not graph:
        return 0
    k = 1
    while not is_k_colorable(graph, k):
        k += 1
    return k
```

### 50. Four Colour Theorem

**Problem:** State the Four Colour Theorem.

**Every planar graph is 4-colourable**, $\chi(G) \le 4$: every map can be coloured with four colours so that neighbouring regions differ (Appel and Haken, 1976, the first major proof that needed a computer). The bound is tight: $K_4$ and the odd wheels (a hub joined to an odd cycle) are planar and need 4. The file confirms it on every planar graph with up to five vertices; the only graph on five vertices that needs five colours is $K_5$, which is not planar.

### 51. Universal Sink

**Problem:** A **universal sink** of a directed graph is a vertex with in-degree $V - 1$ and out-degree 0. Given the adjacency matrix, decide whether there is one in $O(V)$ time.
**File:** [`p51_universal_sink.py`](implementation/problems/p51_universal_sink.py)

There is at most one universal sink. Keep two indices $i$ (candidate row) and $j$ (column) starting at 0 and look at $A[i][j]$:

- $A[i][j] = 1$: $i$ has an out-edge, so $i$ is **not** a sink: move to $i + 1$;
- $A[i][j] = 0$: no edge $i \to j$, so $j$ is **not** a sink (a sink needs an edge from every other vertex): move to $j + 1$.

Each step discards one vertex, so after at most $2V$ steps an index runs off the end. If $i$ did, there is no sink; otherwise $i$ is the only surviving candidate, and one more pass checks its row (all 0) and column (all 1 except the diagonal). Total $O(V)$, although the matrix has $V^2$ cells.

```python
def find_universal_sink(matrix: list[list[int]]) -> int | None:
    n = len(matrix)
    i = j = 0
    while i < n and j < n:
        if matrix[i][j]:
            i += 1  # i has an outgoing edge: not a sink
        else:
            j += 1  # no edge i -> j: j cannot be a sink
    if i >= n:
        return None
    for k in range(n):  # verify the single remaining candidate
        if matrix[i][k] or (k != i and not matrix[k][i]):
            return None
    return i
```

### 52. DFS Memory

**Problem:** What is the worst-case memory usage of DFS?
**File:** [`p52_dfs_memory.py`](implementation/problems/p52_dfs_memory.py)

![path_graph show-in-dark](assets/p15_path_graph_dark.svg#gh-light-mode-only)
![path_graph show-in-light](assets/p15_path_graph_light.svg#gh-dark-mode-only)

$O(V)$: the stack holds the vertices of the _current path_, plus an $O(V)$ visited set. The path can have all $V$ vertices when the graph is a chain; on a star or a complete binary tree the stack stays tiny (2, or $\log V$). The memory is the **depth of the search**, not the size of the graph. In Python this matters earlier than memory: a recursive DFS raises `RecursionError` at about 1,000 nested calls, long before memory runs out; the iterative version has no such limit.

```python
def dfs_peak_depth(graph: dict[int, list[int]], start: int) -> int:
    visited = {start}
    stack = [iter(graph[start])]
    peak = 1
    while stack:
        for v in stack[-1]:
            if v not in visited:
                visited.add(v)
                stack.append(iter(graph[v]))
                peak = max(peak, len(stack))
                break
        else:
            stack.pop()
    return peak


def recursion_overflows(n: int) -> bool:
    graph = {i: [i + 1] for i in range(n - 1)}
    graph[n - 1] = []
    visited: set[int] = set()

    def visit(u: int) -> None:
        visited.add(u)
        for v in graph[u]:
            if v not in visited:
                visit(v)

    try:
        visit(0)
    except RecursionError:
        return True
    return False
```

### 53. DFS and Shortest Paths

**Problem:** Does a DFS from $s$ find the shortest path to $w$ in an unweighted graph?
**File:** [`p53_dfs_shortest_path.py`](implementation/problems/p53_dfs_shortest_path.py)

**No.** DFS follows one branch as deep as it can and reports the _first_ path to $w$ it finds, which may be long while a direct edge sits in a branch it has not tried yet. BFS explores by increasing distance, so the first time it reaches $w$ it has used the fewest edges. Counter-example (neighbours tried in the listed order): $s \to a$, $s \to w$, $a \to b$, $b \to w$: DFS goes $s, a, b, w$ (3 edges) while the shortest path $s, w$ has 1.

```python
def dfs_path(graph: dict[str, list[str]], s: str, w: str) -> list[str] | None:
    parent: dict[str, str | None] = {s: None}
    stack = [(s, iter(graph[s]))]
    while stack:
        u, neighbours = stack[-1]
        if u == w:
            path = [u]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return path[::-1]
        for v in neighbours:
            if v not in parent:
                parent[v] = u
                stack.append((v, iter(graph[v])))
                break
        else:
            stack.pop()
    return None


def bfs_path(graph: dict[str, list[str]], s: str, w: str) -> list[str] | None:
    parent: dict[str, str | None] = {s: None}
    queue = deque([s])
    while queue:
        u = queue.popleft()
        if u == w:
            path = [u]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return path[::-1]
        for v in graph[u]:
            if v not in parent:
                parent[v] = u
                queue.append(v)
    return None
```

### 54. One Dijkstra Run, All Pairs?

**Problem:** True or false: running Dijkstra's algorithm once, from a vertex $x$, computes the shortest paths between all pairs of vertices.
**File:** [`p54_dijkstra_all_pairs.py`](implementation/problems/p54_dijkstra_all_pairs.py)

**False.** One run gives the shortest paths from the single source $x$ only; the distances between two _other_ vertices cannot be recovered from them. With $A \to B$ (1), $B \to C$ (5) and $A \to C$ (3): from $A$, $\text{dist}(B) = 1$ and $\text{dist}(C) = 3$, so the guess $\text{dist}(B, C) = 3 - 1 = 2$ is wrong (that subtraction is valid only if $B$ lies on a shortest path to $C$); the true value is 5. All pairs needs one run per source ($O(V(V+E)\log V)$) or Floyd-Warshall/Johnson (Problem 13).

```python
def single_source(graph: Mapping[V, Mapping[V, float]], source: V) -> dict[V, float]:
    dist: dict[V, float] = {source: 0}
    finished: set[V] = set()
    counter = itertools.count(1)
    heap: list[tuple[float, int, V]] = [(0, 0, source)]
    while heap:
        d, _, u = heapq.heappop(heap)
        if u in finished:
            continue
        finished.add(u)
        for v, w in graph.get(u, {}).items():
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, next(counter), v))
    return dist


def all_pairs(graph: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    nodes: dict[V, None] = dict.fromkeys(graph)
    for edges in graph.values():
        for v in edges:
            nodes.setdefault(v)
    return {u: single_source(graph, u) for u in nodes}
```

### 55. Prim vs. Kruskal Trees

**Problem:** True or false: Prim's and Kruskal's algorithms may compute different minimum spanning trees on the same graph.
**File:** [`p55_prim_vs_kruskal.py`](implementation/problems/p55_prim_vs_kruskal.py)

**True.** Both are correct, so the trees have the same total weight, but when several edges have equal weights the MST is not unique and each algorithm breaks ties its own way (Kruskal by the order of equal edges in its sorted list, Prim by the start vertex and the order in which candidates enter the heap). With **distinct** weights the MST is unique and both must return it. Example: the triangle $AB, BC, AC$ with all weights 1 has three MSTs; Kruskal scanning $AB, BC, AC$ keeps $AB, BC$, while Prim from $A$ takes $AB$ and then, among the tied $BC$ and $AC$, the older $AC$. `all_minimum_spanning_trees` lists every MST by brute force and shows both trees are members.

```python
def kruskal(vertices: str, edges: list[_Edge]) -> frozenset[frozenset[str]]:
    parent = {v: v for v in vertices}

    def find(x: str) -> str:
        while parent[x] != x:
            x = parent[x]
        return x

    tree = set()
    for u, v, _ in sorted(edges, key=lambda e: e[2]):
        a, b = find(u), find(v)
        if a != b:
            parent[a] = b
            tree.add(frozenset((u, v)))
    return frozenset(tree)


def prim(vertices: str, edges: list[_Edge], start: str) -> frozenset[frozenset[str]]:
    adjacency: dict[str, list[tuple[float, str]]] = {v: [] for v in vertices}
    for u, v, w in edges:
        adjacency[u].append((w, v))
        adjacency[v].append((w, u))
    counter = itertools.count()
    in_tree = {start}
    heap = [(w, next(counter), start, v) for w, v in adjacency[start]]
    heapq.heapify(heap)
    tree = set()
    while heap:
        _, _, u, v = heapq.heappop(heap)
        if v in in_tree:
            continue
        in_tree.add(v)
        tree.add(frozenset((u, v)))
        for w, x in adjacency[v]:
            if x not in in_tree:
                heapq.heappush(heap, (w, next(counter), v, x))
    return frozenset(tree)
```

---

## 9.10 Chapter Summary

### Choosing an algorithm

| Task                                           | Algorithm                                            | Time                                         |
| ---------------------------------------------- | ---------------------------------------------------- | -------------------------------------------- |
| Visit everything / reachability                | DFS or BFS                                           | $O(V + E)$                                   |
| Fewest edges (unweighted shortest path)        | BFS                                                  | $O(V + E)$                                   |
| Cheapest path, non-negative weights            | Dijkstra (A\* with a good heuristic)                 | $O((V + E)\log V)$                           |
| Cheapest path, negative weights                | Bellman-Ford                                         | $O(VE)$                                      |
| Cheapest path in a DAG                         | relax in topological order                           | $O(V + E)$                                   |
| All pairs                                      | Dijkstra $V$ times / Floyd-Warshall / Johnson        | $O(V(V+E)\log V)$ / $O(V^3)$ / $O(VE\log V)$ |
| Order with prerequisites                       | topological sort (Kahn or DFS)                       | $O(V + E)$                                   |
| Cycle detection                                | DFS back edge (directed) / parent check (undirected) | $O(V + E)$                                   |
| Strongly connected components                  | Kosaraju or Tarjan                                   | $O(V + E)$                                   |
| Cut vertices and bridges                       | DFS low-link numbers                                 | $O(V + E)$                                   |
| Minimum spanning tree                          | Prim (dense) / Kruskal (sparse)                      | $O(E\log V)$                                 |
| Maximum bipartite matching                     | Kuhn / Hopcroft-Karp                                 | $O(VE)$ / $O(E\sqrt{V})$                     |
| Euler circuit                                  | Hierholzer                                           | $O(E)$                                       |
| Hamiltonian cycle, TSP, colouring, isomorphism | exponential search / DP (NP-hard or open)            | $O(2^n n^2)$ and worse                       |

### Patterns used by the problems

| Pattern                            | Idea                                                                          | Problems          |
| ---------------------------------- | ----------------------------------------------------------------------------- | ----------------- |
| Counting by choosing independently | each possible edge present or absent, orderings of lists                      | 1-3, 6, 7, 34, 36 |
| Representation choice              | list for sparse graphs and traversals, matrix for dense graphs and edge tests | 4, 10, 51         |
| DFS colours and back edges         | grey = on the current path; a back edge closes a cycle                        | 14, 16, 23, 24    |
| DFS finishing order                | reverse postorder is a topological order; finishing order drives Kosaraju     | 18, 27, 35        |
| Kahn's algorithm by levels         | peel off the vertices that have no unmet prerequisites, round by round        | 25-30             |
| Two searches on the reverse graph  | ancestors are descendants in $G^R$                                            | 18, 31, 32, 40    |
| Same loop, different priority key  | Dijkstra, Prim and A\* differ only in the heap key                            | 39, 54, 55        |
| Augmenting paths                   | improve a solution along an alternating path until none exists                | 42, 43            |
| Subset dynamic programming         | bitmasks over vertex sets: $O(2^n \cdot \text{poly})$                         | 26, 38, 41        |
| Greedy exchange / cut property     | the lightest crossing edge is safe                                            | 9, 39, 55         |
| Invariants before search           | cheap necessary conditions prune the exponential part                         | 33, 47            |

---

[[chapter-8-disjoint-sets-adt.md|← Previous]] · [[chapter-10-sorting.md|Next →]]
