# Chapter 8: Disjoint Sets ADT

## Contents <!-- omit from toc -->

- [8.1 Introduction](#81-introduction)
- [8.2 Equivalence Relations and Equivalence Classes](#82-equivalence-relations-and-equivalence-classes)
- [8.3 Disjoint Sets ADT](#83-disjoint-sets-adt)
- [8.4 Applications](#84-applications)
- [8.5 Tradeoffs in Implementing the Disjoint Sets ADT](#85-tradeoffs-in-implementing-the-disjoint-sets-adt)
- [8.6 Fast FIND: Quick-Find](#86-fast-find-quick-find)
- [8.7 Fast UNION: Quick-Union](#87-fast-union-quick-union)
- [8.8 Slow FIND: the Degenerate Tree](#88-slow-find-the-degenerate-tree)
- [8.9 Keeping Trees Shallow: Union Heuristics and Path Compression](#89-keeping-trees-shallow-union-heuristics-and-path-compression)
- [8.10 Summary](#810-summary)
- [8.11 Disjoint Sets: Problems \& Solutions](#811-disjoint-sets-problems--solutions)

---

## How to use this chapter <!-- omit from toc -->

All code lives in [`implementation/`](implementation/) and is split in two:

| Folder                                  | Contains                                                                                                                                                                                                  |
| --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`concepts/`](implementation/concepts/) | One tested module per implementation of the ADT (Quick-Find, Quick-Union, union by size / height, path compression), a production `DisjointSets`, a reference model, and the applications of Section 8.4. |
| [`problems/`](implementation/problems/) | **One file per problem** (`pNN_short_name.py`): the statement, the solution and runnable experiments that check its claims.                                                                               |

- A file named after problem _N_ also contains the follow-up problems that reuse the same idea (`p02_group_cities.py` solves Problems 2 and 3). Each section names its file. Problem numbers follow the original chapter, so Problem 8 is the last one.
- Every file is standalone: `python implementation/concepts/union_by_size.py` runs the `doctest` examples in its docstrings and exits with a non-zero status on failure. Python 3.10 or newer is needed.
- Code blocks in this README are copied from those files with the docstrings removed; open the file for the full documentation and the examples.
- **Conventions.** Elements are the integers `0 .. n - 1` (0-based). Invalid elements raise `IndexError` instead of returning `-1` (a legitimate-looking value that is easy to ignore). `find` is a **loop**: the recursive `FIND(S[X])` of the C code overflows Python's recursion limit (about 1,000 frames) on a chain of a thousand elements. `union` returns `True` if two different sets were merged and `False` if the elements were already together. `n` is the number of elements and `m` the number of operations.

### The three array conventions

The chapter stores the forest in one array `S` in three slightly different ways. They are not interchangeable, so the table fixes them once:

| Representation   | `S[x]` for a non-root                | `S[r]` for a root `r`            | Used by                                                    |
| ---------------- | ------------------------------------ | -------------------------------- | ---------------------------------------------------------- |
| Quick-Find       | the **set name** of `x`              | (every element has a name)       | `QuickFind`                                                |
| Quick-Union      | the **parent** of `x`                | `r` itself (self-loop)           | `QuickUnion`, `DisjointSets` (a dictionary)                |
| Weighted forests | the **parent** of `x` (an index ≥ 0) | `−size`, `−height` or `−1` (< 0) | `QuickUnionBySize`, `QuickUnionByHeight`, path compression |

With the weighted convention a root is recognised by a **negative** entry. Testing `S[x] <= 0` is wrong, because `0` is a valid parent: every child of element 0 would be mistaken for a root.

---

## 8.1 Introduction

The **Disjoint Sets ADT** (also called **Union-Find**) maintains a collection of non-overlapping sets under two questions: _which set is this element in?_ and _merge these two sets_. Unlike ordered linear structures or priority queues, it imposes no order on the members; it only keeps track of a **partition** of the elements. Each set is identified by a **representative** element, the set name (or root).

It is the engine inside Kruskal's minimum spanning tree algorithm, dynamic connectivity queries, image segmentation and many other algorithms (Section 8.4), and with the right implementation each operation costs, for all practical purposes, constant time (Section 8.9).

---

## 8.2 Equivalence Relations and Equivalence Classes

An **equivalence relation** $R$ on a set $S$ is a binary relation that satisfies, for all $a, b, c \in S$:

- **Reflexive:** $a \mathrel{R} a$ for every element $a$.
- **Symmetric:** $a \mathrel{R} b$ implies $b \mathrel{R} a$.
- **Transitive:** $a \mathrel{R} b$ and $b \mathrel{R} c$ imply $a \mathrel{R} c$.

The **equivalence class** of $a \in S$ is the subset of all elements related to $a$. The classes **partition** $S$: every element belongs to exactly one class and two different classes are disjoint. Deciding whether $a \mathrel{R} b$ is therefore the same as deciding whether $a$ and $b$ lie in the same class.

| Relation                                 | Equivalence classes                    |
| ---------------------------------------- | -------------------------------------- |
| "has the same remainder modulo $k$"      | the $k$ residue classes                |
| "is in the same state as" (Problems 1-6) | the states                             |
| "is connected to" in an undirected graph | the connected components               |
| "<=" on numbers                          | **not** an equivalence (not symmetric) |

Storing the relation as an $n \times n$ table needs $\Theta(n^2)$ space (Problem 1). Storing only the _partition_, as the Disjoint Sets ADT does, needs $\Theta(n)$.

---

## 8.3 Disjoint Sets ADT

The ADT has three operations:

| Operation     | Meaning                                                                                  |
| ------------- | ---------------------------------------------------------------------------------------- |
| `MAKESET(X)`  | Create a new set holding only `X`.                                                       |
| `UNION(X, Y)` | Replace the two sets containing `X` and `Y` by their union (the old sets are destroyed). |
| `FIND(X)`     | Return the representative (set name) of the set containing `X`.                          |

The name returned by `FIND` is arbitrary; the ADT only promises that it is the same for all members of a set, so two elements are in the same set **iff** `FIND(x) == FIND(y)`. Adding the relation "$a$ is equivalent to $b$" is therefore: if `FIND(a) != FIND(b)`, `UNION(a, b)`.

Every implementation in this chapter provides `find`, `union` and `connected`. The interface and the simplest possible correct implementation, `ReferenceDisjointSets`, are in [`disjoint_set_adt.py`](implementation/concepts/disjoint_set_adt.py). The reference stores every set explicitly and merges by copying, which is slow but obviously right, and it is the oracle against which all the faster structures are tested.

```python
class DisjointSetsADT(Protocol):
    def find(self, x: int) -> int:
        """Return the representative of the set containing ``x``."""

    def union(self, x: int, y: int) -> bool:
        """Merge the sets of ``x`` and ``y``; return True if they were different sets."""

    def connected(self, x: int, y: int) -> bool:
        """Return True if ``x`` and ``y`` are in the same set."""


class ReferenceDisjointSets(Generic[T]):
    def __init__(self, elements: Iterable[T] = ()) -> None:
        self._members: dict[T, set[T]] = {}  # element -> its (shared) set object
        self._representative: dict[int, T] = {}  # id(set object) -> representative
        for element in elements:
            self.make_set(element)

    def make_set(self, x: T) -> bool:
        if x in self._members:
            return False
        group = {x}
        self._members[x] = group
        self._representative[id(group)] = x
        return True

    def find(self, x: T) -> T:
        return self._representative[id(self._members[x])]

    def union(self, x: T, y: T) -> bool:
        a, b = self._members[x], self._members[y]
        if a is b:
            return False
        if len(a) < len(b):
            a, b = b, a
        del self._representative[id(b)]
        for element in b:
            self._members[element] = a
        a |= b
        return True

    def connected(self, x: T, y: T) -> bool:
        return self._members[x] is self._members[y]

    def groups(self) -> list[set[T]]:
        return [set(group) for group in {id(g): g for g in self._members.values()}.values()]
```

> **`MAKESET` must be idempotent.** A common first version writes `S[X] = X` unconditionally. Calling it on an element that is already part of a tree makes `X` its own root and silently detaches it from its set, and every member whose path went through `X` is now in a different set than before. The array implementations of this chapter create all elements `0 … n−1` up front (that _is_ `MAKESET` for each of them), and `DisjointSets` offers an explicit `make_set` that does nothing for an existing element.

---

## 8.4 Applications

| Application                            | How the structure is used                                                                                                                                          |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Network connectivity**               | `union` when a link appears, `connected` to ask whether two machines can talk. Only unions occur, so union-find fits perfectly (deleting links needs other tools). |
| **Image processing**                   | Union neighbouring set pixels; the sets are the connected regions.                                                                                                 |
| **Kruskal's MST**                      | Keep an edge only if its ends are in different components; otherwise it would close a cycle.                                                                       |
| **Cycle detection** (undirected graph) | The first edge whose ends are already connected closes a cycle.                                                                                                    |
| **Least common ancestor**              | Tarjan's offline algorithm answers many queries in one traversal.                                                                                                  |
| **Equivalence of finite automata**     | Hopcroft-Karp: merge the states that must be equivalent; a conflict means the languages differ.                                                                    |
| **Games and mazes**                    | Hex (has one player connected two edges?) and maze generation (knock down a wall only between cells not yet connected).                                            |

All of these use the same few lines (`make_set`, `find`, `union`). They are in [`applications.py`](implementation/concepts/applications.py), on top of a minimal union-find helper. Each costs $O(m \cdot \alpha(n))$ for the union-find part (Section 8.9); only the surrounding work differs.

**Kruskal's algorithm.** Sort the edges by weight and take each edge whose endpoints are in different components. $O(E \log E)$, dominated by the sort.

```python
def kruskal_mst(
    n: int, edges: Iterable[tuple[float, int, int]]
) -> tuple[float, list[tuple[float, int, int]]]:
    sets = _DisjointSets(range(n))
    total: float = 0
    chosen: list[tuple[float, int, int]] = []
    for weight, u, v in sorted(edges):
        if sets.union(u, v):
            total += weight
            chosen.append((weight, u, v))
    return total, chosen


def has_cycle(n: int, edges: Iterable[tuple[int, int]]) -> bool:
    sets = _DisjointSets(range(n))
    return any(not sets.union(u, v) for u, v in edges)
```

**Connected components of an image.** Union every set pixel with its set neighbour above and to the left, then number the roots.

```python
def label_components(grid: Sequence[Sequence[int]]) -> tuple[int, list[list[int]]]:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    sets = _DisjointSets(r * cols + c for r in range(rows) for c in range(cols) if grid[r][c])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]:
                if r > 0 and grid[r - 1][c]:
                    sets.union(r * cols + c, (r - 1) * cols + c)
                if c > 0 and grid[r][c - 1]:
                    sets.union(r * cols + c, r * cols + c - 1)
    names: dict[int, int] = {}
    labels = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]:
                root = sets.find(r * cols + c)
                labels[r][c] = names.setdefault(root, len(names) + 1)
    return len(names), labels
```

**Tarjan's offline LCA.** One depth-first traversal answers all queries. When a node's subtree is finished its set is merged into its parent's and the set's _ancestor_ label moves to the parent. When the second node of a query pair is finished, the first one is already visited, and `ancestor[find(first)]` is their lowest common ancestor. The traversal is iterative, so deep trees are safe. $O((V + Q)\,\alpha(V))$.

```python
def offline_lca(
    children: Mapping[T, Sequence[T]], root: T, queries: Iterable[tuple[T, T]]
) -> dict[tuple[T, T], T]:
    wanted: dict[T, list[T]] = {}
    pairs = list(queries)
    for u, v in pairs:
        wanted.setdefault(u, []).append(v)
        wanted.setdefault(v, []).append(u)
    sets = _DisjointSets([root])
    ancestor: dict[T, T] = {root: root}
    visited: set[T] = set()
    answers: dict[tuple[T, T], T] = {}
    stack = [(root, iter(children.get(root, ())))]
    while stack:
        node, remaining = stack[-1]
        child = next(remaining, None)
        if child is not None:
            sets.make_set(child)
            ancestor[child] = child
            stack.append((child, iter(children.get(child, ()))))
            continue
        stack.pop()
        visited.add(node)
        for other in wanted.get(node, ()):
            if other in visited:
                answers[(node, other)] = ancestor[sets.find(other)]
        if stack:
            parent = stack[-1][0]
            sets.union(parent, node)
            ancestor[sets.find(parent)] = parent
    result: dict[tuple[T, T], T] = {}
    for u, v in pairs:
        result[(u, v)] = answers[(u, v)] if (u, v) in answers else answers[(v, u)]
    return result
```

**Equivalence of finite automata.** Put the two start states in one set. For every pair of states that must be equivalent, check that they agree on acceptance and that, for every symbol, their successors are equivalent too; successors are merged _and queued_ only if they were not already in one set. Every merge reduces the number of sets, so at most $n_1 + n_2 - 1$ pairs are processed.

```python
class Dfa(NamedTuple):
    start: Any
    accepting: frozenset
    delta: Mapping[tuple[Any, str], Any]


def dfa_equivalent(a: Dfa, b: Dfa, alphabet: Iterable[str]) -> bool:
    symbols = list(alphabet)
    sets: _DisjointSets[tuple[str, Any]] = _DisjointSets()
    first, second = ("A", a.start), ("B", b.start)
    sets.make_set(first)
    sets.make_set(second)
    sets.union(first, second)
    pending = [(a.start, b.start)]
    while pending:
        p, q = pending.pop()
        if (p in a.accepting) != (q in b.accepting):
            return False
        for symbol in symbols:
            p2, q2 = a.delta[(p, symbol)], b.delta[(q, symbol)]
            x, y = ("A", p2), ("B", q2)
            sets.make_set(x)
            sets.make_set(y)
            if sets.union(x, y):
                pending.append((p2, q2))
    return True
```

---

## 8.5 Tradeoffs in Implementing the Disjoint Sets ADT

Start with $n$ elements $0 \dots n-1$, each in its own singleton set. Adding a relation between $a$ and $b$ means running `FIND` on both to see whether they already share a set name, and `UNION` if they do not. There are two basic ways to store the sets:

1. **Quick-Find.** An array stores the set name of every element: `FIND` is $O(1)$, but `UNION` has to rewrite every element of one set, which means scanning the array: $O(n)$.
2. **Quick-Union.** Each set is a **tree** in a parent array: `UNION` joins two roots in $O(1)$, but `FIND` walks up to the root in time proportional to the **depth** of the node, which can be $O(n)$.

The rest of the chapter is about getting the best of both: a short-tree forest where _both_ operations are almost constant.

---

## 8.6 Fast FIND: Quick-Find

![graph_61_set_array show-in-dark](assets/quick_find_set_array_dark.svg#gh-light-mode-only)
![graph_61_set_array show-in-light](assets/quick_find_set_array_light.svg#gh-dark-mode-only)

> **Figure note.** The index labels of the figure read `0, 2, …, n-2, n-1`; the second one should be `1`.

In **Quick-Find** an array `name` stores the **set name** of every element, initially `name[i] = i`. Finding the representative is the single lookup `name[x]`: $O(1)$. A `UNION` of the sets named $i$ and $j$ must rewrite every entry equal to $i$ into $j$, which means scanning all $n$ entries: $O(n)$. A sequence of $m$ operations therefore costs $O(m \cdot n)$ in the worst case; the structure is only attractive when queries vastly outnumber unions. Space: $O(n)$.

Code: [`quick_find.py`](implementation/concepts/quick_find.py).

```python
class QuickFind:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._name = list(range(n))
        self.count = n  # number of sets

    def __len__(self) -> int:
        return len(self._name)

    def _check(self, x: int) -> None:
        if not 0 <= x < len(self._name):
            raise IndexError(f"element {x} is out of range")

    def find(self, x: int) -> int:
        self._check(x)
        return self._name[x]

    def union(self, x: int, y: int) -> bool:
        old, new = self.find(x), self.find(y)
        if old == new:
            return False
        for i, name in enumerate(self._name):
            if name == old:
                self._name[i] = new
        self.count -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def as_list(self) -> list[int]:
        return list(self._name)
```

---

## 8.7 Fast UNION: Quick-Union

To avoid the $O(n)$ union, each set is stored as a **tree** and the array `S` holds the **parent** of every element. All elements of a set share one root, so the root can serve as the set name; we do not care _which_ name a set gets, only that every member agrees on it.

> **Why a parent array and not "the root of every element"?** Storing the root directly is exactly Quick-Find again: a union would have to update every element of one tree. Storing only the parent makes a union a single pointer change.

To tell a root from other nodes, a root is **its own parent**. The three operations are:

- **`MAKESET(X)`**: create a one-element tree: set the parent of `X` to `X`.

  ![graph_62_self_loop_x show-in-dark](assets/quick_union_make_set_dark.svg#gh-light-mode-only)
  ![graph_62_self_loop_x show-in-light](assets/quick_union_make_set_light.svg#gh-dark-mode-only)

- **`UNION(X, Y)`**: merge the two trees by making the root of `X`'s tree a child of the root of `Y`'s tree.

  ![graph_63_union_trees show-in-dark](assets/quick_union_union_dark.svg#gh-light-mode-only)
  ![graph_63_union_trees show-in-light](assets/quick_union_union_light.svg#gh-dark-mode-only)

- **`FIND(X)`**: follow parent pointers from `X` until the root (the element that is its own parent); that root is the set name.

  ![graph_64_union_find_path show-in-dark](assets/quick_union_find_path_dark.svg#gh-light-mode-only)
  ![graph_64_union_find_path show-in-light](assets/quick_union_find_path_light.svg#gh-dark-mode-only)

For the elements $0 \dots n-1$ the initial representation is a forest of single-node trees, each element its own parent:

![graph_65_parent_array show-in-dark](assets/quick_union_initial_forest_dark.svg#gh-light-mode-only)
![graph_65_parent_array show-in-light](assets/quick_union_initial_forest_light.svg#gh-dark-mode-only)

**Example** with the elements $0 \dots 6$: after `UNION(5,6)`, `UNION(1,2)` and `UNION(0,2)` the forest has the sets $\{0,1,2\}$ (root 2), $\{3\}$, $\{4\}$ and $\{5,6\}$ (root 6). The parent array is `[2, 2, 2, 3, 4, 6, 6]`.

![graph_66_union_56_array show-in-dark](assets/quick_union_example_unions_5_6_1_2_dark.svg#gh-light-mode-only)
![graph_66_union_56_array show-in-light](assets/quick_union_example_unions_5_6_1_2_light.svg#gh-dark-mode-only)

![graph_67_union_02_array show-in-dark](assets/quick_union_example_union_0_2_dark.svg#gh-light-mode-only)
![graph_67_union_02_array show-in-light](assets/quick_union_example_union_0_2_light.svg#gh-dark-mode-only)

`link(root1, root2)` is the $O(1)$ core: it only changes one array entry, and both arguments must be **roots**. `union(x, y)` is the general operation: it finds the two roots first (two `find` calls, so it costs as much as they do) and then links. A version that _skips_ that step and stores the arguments directly, as in `S[root1] = root2`, is only correct when the caller already passes roots; for any other element it overwrites the wrong entry and splits sets.

Code: [`quick_union.py`](implementation/concepts/quick_union.py).

```python
class QuickUnion:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._parent = list(range(n))
        self.count = n

    def __len__(self) -> int:
        return len(self._parent)

    def _check(self, x: int) -> None:
        if not 0 <= x < len(self._parent):
            raise IndexError(f"element {x} is out of range")

    def find(self, x: int) -> int:
        self._check(x)
        while self._parent[x] != x:
            x = self._parent[x]
        return x

    def depth(self, x: int) -> int:
        self._check(x)
        steps = 0
        while self._parent[x] != x:
            x = self._parent[x]
            steps += 1
        return steps

    def link(self, root1: int, root2: int) -> None:
        self._check(root1)
        self._check(root2)
        if self._parent[root1] != root1 or self._parent[root2] != root2:
            raise ValueError("link needs two roots")
        if root1 != root2:
            self._parent[root1] = root2
            self.count -= 1

    def union(self, x: int, y: int) -> bool:
        root1, root2 = self.find(x), self.find(y)
        if root1 == root2:
            return False
        self.link(root1, root2)
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def as_list(self) -> list[int]:
        return list(self._parent)
```

---

## 8.8 Slow FIND: the Degenerate Tree

Nothing in Quick-Union controls the _shape_ of the trees. Perform `UNION(0,1)`, `UNION(1,2)`, `UNION(2,3)`, … : each union only changes one pointer, yet the result is a **chain** $0 \to 1 \to 2 \to \dots \to n-1$. Now `FIND(0)` follows $n - 1$ pointers, and $m$ finds on that element cost $m \cdot (n-1)$.

| Operation      | Quick-Find | Quick-Union (worst case)         |
| -------------- | ---------- | -------------------------------- |
| `FIND`         | $O(1)$     | $O(n)$ (depth of the node)       |
| `UNION`        | $O(n)$     | $O(n)$ (two finds) + $O(1)$ link |
| $m$ operations | $O(mn)$    | $O(mn)$                          |

So the plain trees are no better than Quick-Find in the worst case. The doctest of `QuickUnion` builds exactly this chain and measures its depth. The remedy has two parts: **keep trees from growing tall** (union by size or by height) and **shorten the paths that are walked** (path compression).

---

## 8.9 Keeping Trees Shallow: Union Heuristics and Path Compression

From here on, a root stores a **negative** number (the tree's size or height, or just `-1`), and every other element stores its parent's index (Section "How to use this chapter"). To avoid the recursion limit and the ambiguity of `S[x] <= 0`, every `find` is a loop with the root test `S[x] < 0`.

When two trees have equal weight the examples attach the root of the **first** argument under the root of the **second**, as in plain Quick-Union; that is the only tie-breaking rule used.

### UNION by Size

In **UNION by Size** (weighted union) the root of a tree stores the negative of its size (`S[root] = -3` is a root of a three-element tree). A union makes the root of the **smaller** tree a child of the root of the larger one and adds the sizes.

![graph_68_parent_array_values_a show-in-dark](assets/union_by_size_example_dark.svg#gh-light-mode-only)
![graph_68_parent_array_values_a show-in-light](assets/union_by_size_example_light.svg#gh-dark-mode-only)

The figure shows the example after `UNION(5,6)`, `UNION(1,2)` and `UNION(0,2)`: the array is `[2, 2, -3, -1, -1, 6, -2]`.

> **A subtle bug to avoid.** The sizes of both roots must be read **before** the parent pointer is overwritten. The version
>
> ```text
> S[r1] = r2          # overwrites the size stored in S[r1] ...
> S[r2] += S[r1]      # ... and then adds the *index* r2 instead of a size
> ```
>
> corrupts the array: on the example above it produces `[-1, 0, 1, -1, -1, 4, 5]` (verified with the original code), a forest that no longer describes the sets. The code below saves both sizes first.

Code: [`union_by_size.py`](implementation/concepts/union_by_size.py).

```python
class QuickUnionBySize:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._parent = [-1] * n  # singletons: a root holding 1 element
        self.count = n

    def __len__(self) -> int:
        return len(self._parent)

    def _check(self, x: int) -> None:
        if not 0 <= x < len(self._parent):
            raise IndexError(f"element {x} is out of range")

    def find(self, x: int) -> int:
        self._check(x)
        while self._parent[x] >= 0:
            x = self._parent[x]
        return x

    def depth(self, x: int) -> int:
        self._check(x)
        steps = 0
        while self._parent[x] >= 0:
            x = self._parent[x]
            steps += 1
        return steps

    def size_of(self, x: int) -> int:
        return -self._parent[self.find(x)]

    def union(self, x: int, y: int) -> bool:
        root1, root2 = self.find(x), self.find(y)
        if root1 == root2:
            return False
        size1, size2 = -self._parent[root1], -self._parent[root2]  # read BEFORE relinking
        if size1 <= size2:
            small, big = root1, root2
        else:
            small, big = root2, root1
        self._parent[big] = -(size1 + size2)
        self._parent[small] = big
        self.count -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def as_list(self) -> list[int]:
        return list(self._parent)
```

### UNION by Height (UNION by Rank)

![graph_69_parent_array_values_b show-in-dark](assets/union_by_height_example_nodes_1_to_7_dark.svg#gh-light-mode-only)
![graph_69_parent_array_values_b show-in-light](assets/union_by_height_example_nodes_1_to_7_light.svg#gh-dark-mode-only)

> **Figure note.** This figure numbers its nodes $1 \dots 7$, while the stored values are the 0-based indices of the parents (read the array positions as $0 \dots 6$).

Here the root stores the negative of the tree's **height**; a one-element tree has height 1, so `S[root] = -2` is a tree of height 2. A union attaches the **shorter** tree under the taller one, which does not change the height; only when the two heights are **equal** does the height of the result grow, by exactly one. For the example after `UNION(0,2)` the array is:

![graph_70_parent_array_values_c show-in-dark](assets/union_by_height_example_union_0_2_dark.svg#gh-light-mode-only)
![graph_70_parent_array_values_c show-in-light](assets/union_by_height_example_union_0_2_light.svg#gh-dark-mode-only)

`[2, 2, -2, -1, -1, 6, -2]`. Code: [`union_by_height.py`](implementation/concepts/union_by_height.py).

```python
class QuickUnionByHeight:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._parent = [-1] * n  # singletons: a root of height 1
        self.count = n

    def __len__(self) -> int:
        return len(self._parent)

    def _check(self, x: int) -> None:
        if not 0 <= x < len(self._parent):
            raise IndexError(f"element {x} is out of range")

    def find(self, x: int) -> int:
        self._check(x)
        while self._parent[x] >= 0:
            x = self._parent[x]
        return x

    def depth(self, x: int) -> int:
        self._check(x)
        steps = 0
        while self._parent[x] >= 0:
            x = self._parent[x]
            steps += 1
        return steps

    def height_of(self, x: int) -> int:
        return -self._parent[self.find(x)]

    def union(self, x: int, y: int) -> bool:
        root1, root2 = self.find(x), self.find(y)
        if root1 == root2:
            return False
        height1, height2 = -self._parent[root1], -self._parent[root2]
        if height1 < height2:
            self._parent[root1] = root2
        elif height1 > height2:
            self._parent[root2] = root1
        else:  # equal heights: root1 goes under root2, which becomes one level taller
            self._parent[root1] = root2
            self._parent[root2] = -(height2 + 1)
        self.count -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def as_list(self) -> list[int]:
        return list(self._parent)
```

(Once path compression is added, the stored number can no longer be kept exact, so it is called the **rank**: an upper bound on the height. Unions still compare ranks in the same way.)

### Comparing UNION by Size and UNION by Height

Both heuristics keep the depth of every node in an $n$-element forest at $O(\log n)$, so `find` costs $O(\log n)$ and a sequence of $m$ operations on $n$ elements costs $O(n + m \log n)$.

- **By size.** The depth of an element increases by one only when its tree is attached under a tree that is _at least as large_, so the size of its tree at least **doubles** each time. Sizes never exceed $n$, hence the depth is at most $\lfloor \log_2 n \rfloor$.
- **By height.** A tree of height $h$ (counted in nodes) can only be created by merging two trees of height $h - 1$, so it holds at least $2^{h-1}$ elements by induction. From $n \ge 2^{h-1}$ we get $h \le \lfloor \log_2 n \rfloor + 1$ nodes, i.e. depth at most $\lfloor \log_2 n \rfloor$ edges.

Both bounds are tight: merging equal-sized trees in rounds builds a tree of depth $\log_2 n$ (the doctest of `QuickUnionBySize` merges 1024 elements and reaches depth 10).

### Path Compression

**Path compression** is applied during `find`: while walking from $X$ up to the root, every node on the way is made to point **closer to the root**, so later finds on those nodes are short. Sizes and heights are not changed, so it combines freely with union by size or rank. Three variants exist; all of them leave the root test `S[x] < 0` unchanged:

| Variant            | What it does                                                              | Passes |
| ------------------ | ------------------------------------------------------------------------- | ------ |
| **Full**           | Points _every_ node of the path directly at the root.                     | 2      |
| **Path halving**   | Points every _other_ node at its grandparent and continues from there.    | 1      |
| **Path splitting** | Points _every_ node at its grandparent and continues from the old parent. | 1      |

The textbook recursive form `S[X] = FIND(S[X])` is full compression in one pass but needs a call stack as deep as the path, which is exactly what a chain makes long. The loop versions need no stack. Halving and splitting do not need a second pass over the path, which makes them a good default.

![graph_71_find_path_compression show-in-dark](assets/path_compression_find_dark.svg#gh-light-mode-only)
![graph_71_find_path_compression show-in-light](assets/path_compression_find_light.svg#gh-dark-mode-only)

In the figure, `FIND(X)` walks $X \to 4 \to 2 \to 1$ and afterwards $X$ and $4$ point directly at the root 1 (node 2 already did).

> **A bug to avoid.** Written with the test `S[X] <= 0`, the function treats a node whose parent is element **0** as a root and returns it as the answer. The root test must be `S[X] < 0` (a negative entry). The code below was checked against the original on a tree rooted at 0.

Code: [`path_compression.py`](implementation/concepts/path_compression.py). `QuickUnionPathCompression` also shows compression with arbitrary linking (no balancing rule).

```python
def find_compress(parent: list[int], x: int) -> int:
    root = x
    while parent[root] >= 0:
        root = parent[root]
    while x != root:
        parent[x], x = root, parent[x]
    return root


def find_halving(parent: list[int], x: int) -> int:
    while parent[x] >= 0:
        grandparent = parent[parent[x]]
        if grandparent >= 0:
            parent[x] = grandparent
        x = parent[x]
    return x


def find_splitting(parent: list[int], x: int) -> int:
    while parent[x] >= 0:
        old_parent = parent[x]
        grandparent = parent[old_parent]
        if grandparent >= 0:
            parent[x] = grandparent
        x = old_parent
    return x
```

### Combining the heuristics

Union by size (or rank) and path compression complement each other: the first keeps trees from getting tall, the second flattens the paths that are used. Each alone gives $O(\log n)$ amortised per operation; together the amortised cost is $O(\alpha(n))$ per operation (Tarjan, 1975), where $\alpha$ is the **inverse Ackermann function**. Using the Ackermann hierarchy $A_0(j) = j + 1$, $A_k(j) = A_{k-1}^{(j+1)}(j)$ (the function applied $j + 1$ times), $\alpha(n) = \min\{k : A_k(1) \ge n\}$:

| $n$                                                                 | $\alpha(n)$ |
| ------------------------------------------------------------------- | ----------- |
| $0 \dots 2$                                                         | 0           |
| $3$                                                                 | 1           |
| $4 \dots 7$                                                         | 2           |
| $8 \dots 2047$                                                      | 3           |
| $2048 \dots A_4(1)$ (more than the number of atoms in the universe) | 4           |

So $\alpha(n) \le 4$ for every input that can exist, and the cost per operation is constant for all practical purposes. The bound is also _optimal_: no union-find structure can do better than $\Omega(\alpha(n))$ amortised per operation (Tarjan proved it for pointer machines in 1979, Fredman and Saks for the cell-probe model in 1989). The upper-bound proof charges every pointer change made by path compression to one of a few "levels" of the Ackermann hierarchy.

**`DisjointSets`** is the structure to use in practice: arbitrary hashable elements that can be added at any time (`make_set`, idempotent), union by size, path halving, and the usual queries (`connected`, `size_of`, `num_sets`, `groups`).

Code: [`disjoint_sets.py`](implementation/concepts/disjoint_sets.py).

```python
class DisjointSets(Generic[T]):
    def __init__(self, elements: Iterable[T] = ()) -> None:
        self._parent: dict[T, T] = {}
        self._size: dict[T, int] = {}  # valid for roots only
        self.num_sets = 0
        for element in elements:
            self.make_set(element)

    def __len__(self) -> int:
        return len(self._parent)

    def __contains__(self, x: object) -> bool:
        return x in self._parent

    def make_set(self, x: T) -> bool:
        if x in self._parent:
            return False
        self._parent[x] = x
        self._size[x] = 1
        self.num_sets += 1
        return True

    def find(self, x: T) -> T:
        parent = self._parent
        if x not in parent:
            raise KeyError(x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # point x at its grandparent
            x = parent[x]
        return x

    def union(self, x: T, y: T) -> bool:
        root1, root2 = self.find(x), self.find(y)
        if root1 == root2:
            return False
        if self._size[root1] < self._size[root2]:
            root1, root2 = root2, root1
        self._parent[root2] = root1
        self._size[root1] += self._size.pop(root2)
        self.num_sets -= 1
        return True

    def connected(self, x: T, y: T) -> bool:
        return self.find(x) == self.find(y)

    def size_of(self, x: T) -> int:
        return self._size[self.find(x)]

    def groups(self) -> list[set[T]]:
        result: dict[T, set[T]] = {}
        for element in self._parent:
            result.setdefault(self.find(element), set()).add(element)
        return list(result.values())
```

**Practical notes.**

- Only the _union_ of sets is supported; splitting a set again is not. For "undo" use **union by size without path compression** and keep a stack of the changes to roll them back ("rollback union-find", $O(\log n)$ per operation), which is how offline dynamic-connectivity problems are solved.
- Elements that are not small integers are mapped to indices with a dictionary, or kept in a dictionary-based structure like `DisjointSets` above.
- To list the members of each set, group elements by their root in one pass (`groups`); to keep a per-set aggregate (size, minimum, sum), store it at the root and combine it in `union`.

---

## 8.10 Summary

The worst-case cost of $m$ operations on $n$ elements for each implementation:

| Algorithm                                       | Worst-case time                                                 | Notes                                   |
| :---------------------------------------------- | :-------------------------------------------------------------- | :-------------------------------------- |
| Quick-Find                                      | $O(m \cdot n)$                                                  | $O(1)$ find, $O(n)$ union               |
| Quick-Union                                     | $O(m \cdot n)$                                                  | trees can degenerate into chains        |
| Quick-Union by Size / Height                    | $O(n + m \log n)$                                               | depth $\le \log_2 n$                    |
| Path compression only                           | $O(n + m \log_{1+m/n} n)$, i.e. $O(m \log n)$ for $m \approx n$ | amortised; no balancing rule            |
| Quick-Union by Size / Height + Path Compression | $O(n + m \cdot \alpha(n))$                                      | $\alpha(n) \le 4$: practically constant |

(The $O(n)$ term is the cost of creating the $n$ singleton sets; the original table wrote only $O(m\,\alpha(n))$.) Where the implementation of the previous sections is not enough, the chain of improvements is always the same: _bound the depth of the trees_ (union by size or rank), then _shorten the paths that are walked_ (compression).

---

## 8.11 Disjoint Sets: Problems & Solutions

Each problem has a short name, a one-line statement (**Problem**), the solution, its complexity and the code. The analysis problems (4-8) come with _experiments_ that count operations, so the claimed bounds can be checked by running the file.

| Problems | Short name                        | File                                                                                 |
| -------- | --------------------------------- | ------------------------------------------------------------------------------------ |
| 1        | Relation table space              | [`p01_relation_table_space.py`](implementation/problems/p01_relation_table_space.py) |
| 2, 3     | Group cities / same-state check   | [`p02_group_cities.py`](implementation/problems/p02_group_cities.py)                 |
| 4        | Linked-list union space           | [`p04_linked_list_union.py`](implementation/problems/p04_linked_list_union.py)       |
| 5, 6     | Grouping cost with / without rank | [`p05_group_cities_cost.py`](implementation/problems/p05_group_cities_cost.py)       |
| 7        | FINDs before UNIONs               | [`p07_finds_before_unions.py`](implementation/problems/p07_finds_before_unions.py)   |
| 8        | UNIONs before FINDs               | [`p08_unions_before_finds.py`](implementation/problems/p08_unions_before_finds.py)   |

---

### 1. Relation Table Space

**Problem:** Cities $c_1, \dots, c_n$; $R(c_i, c_j) = 1$ if the two cities are in the same state and $0$ otherwise. How much space does $R$ need if it is stored as a table?
**File:** [`p01_relation_table_space.py`](implementation/problems/p01_relation_table_space.py)

**Solution: $\Theta(n^2)$.** A table has an entry for every _pair_ of cities: $n^2$ entries in the full matrix. Because $R$ is reflexive and symmetric only the $n(n-1)/2$ pairs with $i > j$ carry information, which is still $\Theta(n^2)$.

But $R$ is an equivalence relation, so it is completely described by the **partition** of the cities into states, and that needs only $\Theta(n)$ space: one array entry per city. That is exactly what the Disjoint Sets ADT stores (Problem 2).

```python
def full_table_entries(n: int) -> int:
    return n * n


def symmetric_table_entries(n: int) -> int:
    return n * (n - 1) // 2


def partition_entries(n: int) -> int:
    return n


def build_relation_table(states: Sequence[Hashable]) -> list[list[int]]:
    return [[1 if a == b else 0 for b in states] for a in states]
```

---

### 2. Group Cities by State

**Problem:** Using the Disjoint Sets ADT, give an algorithm that puts every city $c_1, \dots, c_n$ in a set such that $c_i$ and $c_j$ are in the same set **iff** they are in the same state.
**File:** [`p02_group_cities.py`](implementation/problems/p02_group_cities.py) (also solves Problem 3)

**Solution.** Start with every city in its own set (`MAKESET`). For each city $i$, scan the _earlier_ cities $j < i$ and stop at the **first** one with $R(c_j, c_i) = 1$: unite the two sets and go on to the next city. Stopping at the first match is enough by transitivity: all earlier cities of that state are already in one set. (Uniting is done only if the two cities are not already in one set.)

The union-find part is cheap; the $\Theta(n^2)$ is the worst case of reading the table, when all cities are in different states (Problem 5). The sets use union by height with a loop-based `find`; `group_cities` returns the parent array (a root stores the negative of its height).

```python
def _find(parent: list[int], x: int) -> int:
    while parent[x] >= 0:
        x = parent[x]
    return x


def _union_by_height(parent: list[int], root1: int, root2: int) -> None:
    height1, height2 = -parent[root1], -parent[root2]
    if height1 < height2:
        parent[root1] = root2
    elif height1 > height2:
        parent[root2] = root1
    else:
        parent[root1] = root2
        parent[root2] = -(height2 + 1)


def group_cities(R: Sequence[Sequence[int]]) -> list[int]:
    n = len(R)
    if any(len(row) != n for row in R):
        raise ValueError("R must be a square table")
    parent = [-1] * n  # every city is a root of height 1
    for i in range(n):
        for j in range(i):
            if R[i][j] == 1:
                root_i, root_j = _find(parent, i), _find(parent, j)
                if root_i != root_j:
                    _union_by_height(parent, root_i, root_j)
                break  # city i is now in the right set
    return parent
```

### 3. Same-State Check

**Problem:** When the cities are stored in the Disjoint Sets ADT, how do we check whether two cities $c_i$ and $c_j$ are in the same state?

**Solution.** They are in the same state **iff** `FIND(c_i) == FIND(c_j)`. $O(\log n)$ with union by height (almost constant with path compression), and the table is no longer needed.

```python
def same_state(parent: list[int], ci: int, cj: int) -> bool:
    return _find(parent, ci) == _find(parent, cj)


def state_groups(parent: list[int]) -> list[list[int]]:
    groups: dict[int, list[int]] = {}
    for city in range(len(parent)):
        groups.setdefault(_find(parent, city), []).append(city)
    return sorted(groups.values())
```

---

### 4. Linked-List Union Space

**Problem:** If we use **linked lists** with UNION by size to implement the Union-Find ADT, how much space do we use to store $n$ cities?
**File:** [`p04_linked_list_union.py`](implementation/problems/p04_linked_list_union.py)

**Solution: $\Theta(n)$.** Every set is a linked list; each element has one node holding the pointer to the next element and a pointer to the **head** of its list (the set name), and every list has one small header (head, tail, size). That is one node per city plus at most one header per set, so the space is linear.

The time is also good. `find` just returns the head pointer: $O(1)$. `union` appends the **smaller** list to the tail of the larger one ($O(1)$) and then rewrites the head pointer of every element of the smaller list. An element's pointer is rewritten only when it was in the smaller list, i.e. when its list at least **doubles**; that can happen at most $\log_2 n$ times per element, so any sequence of $n - 1$ unions costs at most $n \log_2 n$ pointer rewrites: $O(\log n)$ amortised per union. Without the weighted rule the total can be $\Theta(n^2)$. The class counts `relabelings`, and the file checks the bound.

```python
class LinkedListSets:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._next = [-1] * n  # next element in the list, -1 at the tail
        self._head = list(range(n))  # the head (set name) of the list holding each element
        self._tail = list(range(n))  # valid for heads
        self._size = [1] * n  # valid for heads
        self.count = n
        self.relabelings = 0

    def __len__(self) -> int:
        return len(self._head)

    def find(self, x: int) -> int:
        if not 0 <= x < len(self._head):
            raise IndexError(f"element {x} is out of range")
        return self._head[x]

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def members(self, x: int) -> list[int]:
        result = []
        node = self.find(x)
        while node != -1:
            result.append(node)
            node = self._next[node]
        return result

    def union(self, x: int, y: int) -> bool:
        head_x, head_y = self.find(x), self.find(y)
        if head_x == head_y:
            return False
        if self._size[head_x] >= self._size[head_y]:
            big, small = head_x, head_y
        else:
            big, small = head_y, head_x
        self._next[self._tail[big]] = small
        self._tail[big] = self._tail[small]
        self._size[big] += self._size[small]
        node = small
        while node != -1:
            self._head[node] = big
            self.relabelings += 1
            node = self._next[node]
        self.count -= 1
        return True
```

---

### 5. Grouping Cost with Rank

**Problem:** If we use trees with UNION by rank, what is the worst-case running time of the algorithm of Problem 2?
**File:** [`p05_group_cities_cost.py`](implementation/problems/p05_group_cities_cost.py) (also solves Problem 6)

**Solution: $\Theta(n^2)$.** Whenever a union is made in Problem 2, **city $i$ is a singleton**: unions only involve the earlier cities $j < i$, so city $i$ has not been touched yet. With union by rank the singleton goes under an existing root, so every tree has height at most 2 (nodes) and each `find` follows at most one pointer: $O(n)$ for all the finds and unions together.

The $\Theta(n^2)$ comes from **reading the table**: if every city is in a different state, city $i$ scans all $i$ earlier cities, $n(n-1)/2$ reads in total, and no heuristic can avoid them. The experiment counts the two kinds of work separately (`lookups` and `find_steps`):

```python
class GroupingCost(NamedTuple):
    lookups: int
    find_steps: int
    links: int


def group_cities_with_cost(
    R: Sequence[Sequence[int]], policy: Policy = "rank"
) -> tuple[list[int], GroupingCost]:
    n = len(R)
    parent = list(range(n))
    height = [1] * n
    steps = lookups = links = 0

    def find(x: int) -> int:
        nonlocal steps
        while parent[x] != x:
            x = parent[x]
            steps += 1
        return x

    for i in range(n):
        for j in range(i):
            lookups += 1
            if R[i][j] == 1:
                root_i, root_j = find(i), find(j)
                if root_i != root_j:
                    links += 1
                    if policy == "rank":
                        if height[root_i] > height[root_j]:
                            root_i, root_j = root_j, root_i
                        parent[root_i] = root_j  # the shorter (or equal) tree goes under
                        if height[root_i] == height[root_j]:
                            height[root_j] += 1
                    elif policy == "singleton_under_root":
                        parent[root_i] = root_j
                    else:  # root_under_singleton
                        parent[root_j] = root_i
                break
    return parent, GroupingCost(lookups, steps, links)
```

### 6. Grouping Cost without Rank

**Problem:** If we use trees _without_ UNION by rank, what is the worst-case running time of the same algorithm?

**Solution: still $\Theta(n^2)$**, because the table scan alone is $\Theta(n^2)$ in the worst case. What changes is the cost of the trees, and it depends on the **order of the arguments**:

| Linking policy                                                                     | Shape of the trees | `find` work (all cities in one state) |
| ---------------------------------------------------------------------------------- | ------------------ | ------------------------------------- |
| union by rank                                                                      | height $\le 2$     | $O(n)$                                |
| singleton goes under the other root                                                | stars (height 1)   | $0$ pointers followed                 |
| root goes under the singleton (`UNION(c_j, c_i)`: first argument under the second) | **chains**         | $(n-1)(n-2)/2 = \Theta(n^2)$          |

(The original answer claimed the trees never exceed height 1 without rank. That holds for the first two policies but not for the textbook argument order, where each union hangs the whole previous tree under the new singleton and builds a chain.) Even in the chain case the total stays $O(n^2)$, since there are only $n$ finds of cost at most $n$ each. So the running time is $\Theta(n^2)$ with or without union by rank for _this_ algorithm; the rank rule matters for general sequences of operations, where it is what guarantees logarithmic finds.

---

### 7. FINDs Before UNIONs

**Problem:** Explain why, if all $n$ `FIND` operations are executed before any `UNION`, a sequence of $n$ operations is guaranteed to take $O(n)$ time.
**File:** [`p07_finds_before_unions.py`](implementation/problems/p07_finds_before_unions.py)

**Solution.** Before the first union every element is the root of its own singleton tree, so each `FIND` follows **zero** pointers: $O(1)$. The unions come afterwards and, as in the ADT of Section 8.7, work on **set names (roots)**: linking one root under another changes one array entry, $O(1)$. So every one of the $n$ operations costs $O(1)$ and the sequence takes $O(n)$ in total, whatever the linking rule.

> **The assumption that matters.** The bound needs `UNION` to take set names (roots). If `UNION(x, y)` took arbitrary elements it would call `FIND` itself, and the cost would depend on the tree shape. The original solution did not state this.

The file runs random sequences of this shape on a counting forest: the measured cost always equals the number of operations.

```python
def total_cost(n: int, operations: Sequence[Operation]) -> int:
    parent = list(range(n))
    cost = 0
    for operation in operations:
        cost += 1
        if operation[0] == "find":
            x = operation[1]
            while parent[x] != x:
                x = parent[x]
                cost += 1
        else:
            _, a, b = operation
            if parent[a] != a or parent[b] != b:
                raise ValueError("union arguments must be roots")
            if a != b:
                parent[a] = b
    return cost
```

---

### 8. UNIONs Before FINDs

**Problem:** Explain why, if all `UNION` operations are executed before all `FIND` operations, a sequence of $n$ operations is guaranteed to take $O(n)$ time.
**File:** [`p08_unions_before_finds.py`](implementation/problems/p08_unions_before_finds.py)

**Solution.** The claim is true **with path compression**, and false without it. Let the $u$ unions (each $O(1)$, on roots) build any forest of $n$ elements, followed by $m$ finds, $u + m = n$.

- **Without compression** a chain of depth $n - 1$ queried $m$ times costs $m(n-1)$: $\Theta(n^2)$ for $m = n/2$.
- **With path compression** a find that follows $k \ge 1$ pointers visits $v_0, \dots, v_{k-1}$ below the root. The last one already points at the root; the other $k - 1$ pointed at a **non-root** parent and are now pointed at the **root**. No union happens any more, so the root never changes and such a node can be re-pointed **at most once**. That is at most $n$ re-pointings in the whole run, so the total number of pointers followed is at most

$$\sum k \;\le\; \sum (k - 1) + m \;\le\; n + m$$

and with $O(1)$ extra per operation the sequence takes $O(n)$, for **every** forest shape. (Union by rank alone gives only $O(n \log n)$ here; compression is what makes it linear. The original answer argued the same thing informally.)

The experiment builds the worst-case chain and compares: for $n = 100$ queries of the deepest element, 9,900 pointers are followed without compression, 198 with it, and 100 with union by height alone.

```python
def chain_unions(n: int) -> list[tuple[int, int]]:
    return [(i, i + 1) for i in range(n - 1)]


def unions_then_finds_cost(
    n: int,
    unions: Sequence[tuple[int, int]],
    finds: Sequence[int],
    *,
    compress: bool,
    by_height: bool = False,
) -> int:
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
```

---

[[chapter-7-priority-queues-and-heaps.md|← Previous]] · [[chapter-9-graph-algorithms.md|Next →]]
