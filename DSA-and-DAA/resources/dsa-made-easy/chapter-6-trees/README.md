# Chapter 6: Trees

## Contents <!-- omit from toc -->

- [6.1 What is a Tree?](#61-what-is-a-tree)
- [6.2 Glossary](#62-glossary)
- [6.3 Binary Trees](#63-binary-trees)
- [6.4 Types of Binary Trees](#64-types-of-binary-trees)
- [6.5 Properties of Binary Trees](#65-properties-of-binary-trees)
- [6.6 Binary Tree Traversals](#66-binary-tree-traversals)
- [6.7 Generic Trees (N-ary Trees)](#67-generic-trees-n-ary-trees)
- [6.8 Threaded Binary Trees](#68-threaded-binary-trees)
- [6.9 Expression Trees](#69-expression-trees)
- [6.10 XOR Trees](#610-xor-trees)
- [6.11 Binary Search Trees (BSTs)](#611-binary-search-trees-bsts)
- [6.12 Balanced Binary Search Trees](#612-balanced-binary-search-trees)
- [6.13 AVL Trees](#613-avl-trees)
- [6.14 Other Variations on Trees](#614-other-variations-on-trees)
- [Chapter Summary](#chapter-summary)

---

## How to use this chapter <!-- omit from toc -->

All code lives in [`implementation/`](implementation/) and is split in two:

| Folder                                  | Contains                                                                                               |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| [`concepts/`](implementation/concepts/) | Code that goes with the **explanations** (traversals, BST, AVL, threaded trees, segment trees, ...).   |
| [`problems/`](implementation/problems/) | **One file per problem** (`pNN_short_name.py`): the statement, every solution and its variants, tests. |

- A file named after problem _N_ also contains the follow-up problems that reuse the same idea (for example `p06_size.py` solves Problems 6 and 7). Each README section below names the file it belongs to.
- Every file is standalone and can be run directly: `python implementation/problems/p06_size.py` executes the `doctest` examples in its docstrings and exits with a non-zero status on failure.
- Code blocks in this README are copied from those files with the docstrings removed; open the file for the full documentation and the runnable examples.
- Problem numbers follow the original chapter, so Problems 4 and 13 do not exist. Section titles carry a short name; the full statement is the line starting with **Problem**.
- Unless stated otherwise: the height of a single node is 0 (so an empty tree has height −1), `n` is the number of nodes, `h` the height and `w` the maximum width (nodes on the widest level). Complexities are worst case.

---

## 6.1 What is a Tree?

A **tree** is a non-linear data structure that represents _hierarchical_ relationships. Linked lists, stacks and queues store elements in a sequence; a tree stores them as parents and children, so the order of elements comes from structural links rather than from a position in a line.

Formally, a tree is a connected graph with no cycles: `n` nodes are joined by exactly `n − 1` edges, and there is exactly one simple path between any two nodes.

Trees appear wherever data is nested or has to be searched quickly: file systems, the HTML DOM, parse trees and syntax trees in compilers, database indexes (B-trees), routing and decision trees, and priority queues (heaps).

| Structure             | Search    | Insert    | Delete    | Ordered traversal |
| --------------------- | --------- | --------- | --------- | ----------------- |
| Unsorted array / list | O(n)      | O(1)      | O(n)      | needs sorting     |
| Sorted array          | O(log n)  | O(n)      | O(n)      | O(n)              |
| Hash table            | O(1) avg. | O(1) avg. | O(1) avg. | needs sorting     |
| Balanced search tree  | O(log n)  | O(log n)  | O(log n)  | O(n)              |

A balanced search tree is the only row that is good at _everything_, including ordered operations such as range queries and finding the next larger key.

## 6.2 Glossary

![TREES show-in-dark](assets/glossary_tree_light.svg#gh-dark-mode-only)
![TREES show-in-light](assets/glossary_tree_dark.svg#gh-light-mode-only)

| Term                      | Meaning                                                                                                                                                         |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Root**                  | The topmost node; it has no parent. A tree has at most one root.                                                                                                |
| **Edge**                  | A link between a parent and a child.                                                                                                                            |
| **Leaf**                  | A node without children (degree 0).                                                                                                                             |
| **Degree**                | The number of children of a node.                                                                                                                               |
| **Siblings**              | Nodes with the same parent.                                                                                                                                     |
| **Ancestor / Descendant** | `p` is an ancestor of `q` if `p` lies on the path from the root to `q`; then `q` is a descendant of `p`.                                                        |
| **Level**                 | All nodes at the same depth; the root is on level 0.                                                                                                            |
| **Depth** of a node       | The number of edges from the root to the node.                                                                                                                  |
| **Height** of a node      | The number of edges from the node to its deepest leaf. The height of a tree is the height of its root.                                                          |
| **Subtree**               | A node together with all its descendants.                                                                                                                       |
| **Skew tree**             | Every non-leaf node has exactly one child: a _left skew_ tree has only left children, a _right skew_ tree only right children. It is a linked list in disguise. |

![TREES show-in-dark](assets/glossary_levels_light.svg#gh-dark-mode-only)
![TREES show-in-light](assets/glossary_levels_dark.svg#gh-light-mode-only)

![TREES show-in-dark](assets/glossary_skew_trees_light.svg#gh-dark-mode-only)
![TREES show-in-light](assets/glossary_skew_trees_dark.svg#gh-light-mode-only)

> **Counting convention.** Height and depth are counted in _edges_ in this chapter (a single node has height 0). Some problems below (for example Problem 10) count _nodes_ instead, so that an empty tree has height 0; those problems say so explicitly.

---

## 6.3 Binary Trees

A **binary tree** is a tree in which each node has at most two children, called the _left_ and the _right_ child. The empty tree is a valid binary tree. Recursively: a binary tree is either empty, or a root node with two disjoint binary trees, its _left subtree_ and _right subtree_.

![TREES show-in-dark](assets/binary_subtrees_light.svg#gh-dark-mode-only)
![TREES show-in-light](assets/binary_subtrees_dark.svg#gh-light-mode-only)

### Structure of a binary tree node

For simplicity the data of a node is an integer. A node holds its data and two links to its children:

![node_structure show-in-dark](assets/binary_node_structure_dark.svg#gh-light-mode-only)
![node_structure show-in-light](assets/binary_node_structure_light.svg#gh-dark-mode-only)

The default direction in a tree is from parent to child, so arrowheads are optional; both drawings below mean the same thing.

![node_links show-in-dark](assets/binary_node_links_dark.svg#gh-light-mode-only)
![node_links show-in-light](assets/binary_node_links_light.svg#gh-dark-mode-only)

The class below comes from [`binary_tree_traversals.py`](implementation/concepts/binary_tree_traversals.py) and is the node type reused by most problem files.

```python
class BinaryTreeNode(Generic[T]):
    __slots__ = ("data", "left", "right")

    def __init__(
        self,
        data: T,
        left: BinaryTreeNode[T] | None = None,
        right: BinaryTreeNode[T] | None = None,
    ) -> None:
        self.data = data
        self.left = left
        self.right = right
```

### Representations

| Representation          | How                                                                   | Good for                                                                         |
| ----------------------- | --------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| **Linked nodes**        | Each node references its children (as above).                         | Any shape; cheap insert and delete.                                              |
| **Array (level order)** | Node `i` has children `2i + 1`, `2i + 2` and parent `(i − 1) // 2`.   | Complete trees (heaps): no pointers, cache friendly. A sparse tree wastes slots. |
| **Parent array**        | `parent[i]` stores the parent of node `i` (root: −1); see Problem 39. | Generic trees, union-find, bottom-up walks.                                      |

---

## 6.4 Types of Binary Trees

| Type                        | Definition                                                                                             |
| --------------------------- | ------------------------------------------------------------------------------------------------------ |
| **Strict** (proper, full\*) | Every node has either 0 or 2 children; no node has exactly one child.                                  |
| **Full** (perfect)          | Every internal node has two children _and_ all leaves are on the same level.                           |
| **Complete**                | Every level except possibly the last is completely filled, and the last level is filled left to right. |

\*Terminology differs between books: what is called _strict_ here is often called _full_ or _proper_, and what is called _full_ here is often called _perfect_. This chapter uses the names in the table.

- **Strict Binary Tree**

  ![TREES show-in-dark](assets/types_strict_tree_light.svg#gh-dark-mode-only)
  ![TREES show-in-light](assets/types_strict_tree_dark.svg#gh-light-mode-only)

- **Full Binary Tree**

  ![TREES show-in-dark](assets/types_full_tree_light.svg#gh-dark-mode-only)
  ![TREES show-in-light](assets/types_full_tree_dark.svg#gh-light-mode-only)

- **Complete Binary Tree**

  ![TREES show-in-dark](assets/types_complete_tree_light.svg#gh-dark-mode-only)
  ![TREES show-in-light](assets/types_complete_tree_dark.svg#gh-light-mode-only)

---

## 6.5 Properties of Binary Trees

Let `h` be the height (root at height 0) and `n` the number of nodes.

| Property                                                       | Value                                                          |
| -------------------------------------------------------------- | -------------------------------------------------------------- |
| Maximum number of nodes on level `i`                           | $2^{i}$                                                        |
| Maximum number of nodes in a tree of height `h`                | $2^{h+1} - 1$                                                  |
| Nodes in a full binary tree of height `h`                      | $2^{h+1} - 1$                                                  |
| Leaves in a full binary tree of height `h`                     | $2^{h}$                                                        |
| Nodes in a complete binary tree of height `h`                  | between $2^{h}$ and $2^{h+1} - 1$                              |
| Height range for `n` nodes                                     | $\lceil \log_2(n+1) \rceil - 1 \le h \le n - 1$                |
| Null child pointers in any binary tree with `n` nodes          | $n + 1$                                                        |
| Leaves vs. nodes with two children (any non-empty binary tree) | $\text{leaves} = \text{two-child nodes} + 1$                   |
| Different shapes of binary trees with `n` nodes                | Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n}$ (Problem 32) |

Why the null-pointer count holds: the `n` nodes provide `2n` child slots, and only the `n − 1` edges fill them, leaving `2n − (n − 1) = n + 1` empty. The leaf identity follows by counting edges: `n − 1 = 2·(two-child nodes) + (one-child nodes)`, and `n = leaves + one-child + two-child`; subtracting gives `leaves − two-child = 1`.

![TREES show-in-dark](assets/props_heights_light.svg#gh-dark-mode-only)
![TREES show-in-light](assets/props_heights_dark.svg#gh-light-mode-only)

---

## 6.6 Binary Tree Traversals

_Traversing_ a tree means visiting each node exactly once. A linear structure has one natural order; a tree has several, depending on when the root `D`, the left subtree `L` and the right subtree `R` are processed.

![TREES show-in-dark](assets/types_full_tree_light.svg#gh-dark-mode-only)
![TREES show-in-light](assets/types_full_tree_dark.svg#gh-light-mode-only)

All traversals are in [`binary_tree_traversals.py`](implementation/concepts/binary_tree_traversals.py). Each one is a _generator_ that yields values instead of printing them, so the caller decides what to do with them; for example `print(*pre_order(root))` prints them space-separated.

| Traversal   | Order    | Typical use                                                    | Extra space |
| ----------- | -------- | -------------------------------------------------------------- | ----------- |
| PreOrder    | D L R    | Copying a tree, serialising it, prefix expressions             | O(h)        |
| InOrder     | L D R    | Sorted output of a BST, validating a BST                       | O(h)        |
| PostOrder   | L R D    | Deleting a tree, computing heights and sizes bottom-up         | O(h)        |
| Level order | by level | Shortest-path style questions, widths, printing level by level | O(w)        |
| Morris      | L D R    | InOrder when even a stack is too expensive                     | O(1)        |

For all of them the time is O(n): every node is visited once and every edge is crossed at most twice. A skewed tree has `h = n`, so the recursive versions need O(n) stack and can hit Python's recursion limit (about 1,000 frames by default); the iterative versions replace the call stack by an explicit list and are safe for any depth.

### PreOrder traversal

Visit the node first (D), then the left subtree (L), then the right subtree (R).

```python
def pre_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    if root is not None:
        yield root.data
        yield from pre_order(root.left)
        yield from pre_order(root.right)
```

**Non-recursive version.** An explicit stack remembers the nodes whose right subtree is still waiting: visit and push each node while moving left, and when there is no left child pop a node and move to its right child.

```python
def pre_order_iterative(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    stack: list[BinaryTreeNode[T]] = []
    node = root
    while True:
        while node is not None:
            yield node.data
            stack.append(node)
            node = node.left
        if not stack:
            return
        node = stack.pop().right
```

### InOrder traversal

Left subtree (L), node (D), right subtree (R). In a binary search tree this visits the keys in sorted ascending order.

```python
def in_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    if root is not None:
        yield from in_order(root.left)
        yield root.data
        yield from in_order(root.right)
```

**Non-recursive version.** The value of a node is deferred until its whole left subtree has been traversed and the node is popped from the stack.

```python
def in_order_iterative(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    stack: list[BinaryTreeNode[T]] = []
    node = root
    while True:
        while node is not None:
            stack.append(node)
            node = node.left
        if not stack:
            return
        node = stack.pop()
        yield node.data
        node = node.right
```

**Morris traversal (O(1) space).** Before going into a left subtree, link the rightmost node of that subtree back to the current node (a temporary _thread_, the idea behind [threaded trees](#68-threaded-binary-trees)). Seeing the thread again proves that the left subtree is finished; the thread is then removed, so the tree is restored. No stack is needed, at the price of temporarily modifying the tree (not safe while other threads read it).

```python
def morris_in_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    node = root
    while node is not None:
        if node.left is None:
            yield node.data
            node = node.right
            continue
        predecessor = node.left
        while predecessor.right is not None and predecessor.right is not node:
            predecessor = predecessor.right
        if predecessor.right is None:  # first visit: create the thread, go left
            predecessor.right = node
            node = node.left
        else:  # second visit: left subtree done, remove the thread
            predecessor.right = None
            yield node.data
            node = node.right
```

### PostOrder traversal

Left subtree (L), right subtree (R), node (D). Children are processed before their parent, which makes it the natural order for bottom-up work such as deleting a tree or computing heights.

```python
def post_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    if root is not None:
        yield from post_order(root.left)
        yield from post_order(root.right)
        yield root.data
```

**Non-recursive version.** Keep a `previous` pointer to the node visited last: a node on top of the stack is visited only when its right child is missing or is `previous`; otherwise the walk continues into the right subtree.

```python
def post_order_iterative(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    stack: list[BinaryTreeNode[T]] = []
    previous: BinaryTreeNode[T] | None = None
    node = root
    while True:
        while node is not None:
            stack.append(node)
            node = node.left
        while node is None and stack:
            node = stack[-1]
            if node.right is None or node.right is previous:
                yield node.data
                stack.pop()
                previous = node
                node = None
            else:
                node = node.right
        if not stack:
            return
```

### Level order traversal

Visit the nodes level by level, from top to bottom and left to right. It is the breadth-first search of a tree and uses a queue.

```python
def level_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    if root is None:
        return
    queue: deque[BinaryTreeNode[T]] = deque([root])
    while queue:
        node = queue.popleft()
        yield node.data
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
```

---

### Binary Trees: Problems & Solutions

| Problem | Short name                    | File                                                                                     |
| ------- | ----------------------------- | ---------------------------------------------------------------------------------------- |
| 1, 2    | Max element                   | [`p01_find_max.py`](implementation/problems/p01_find_max.py)                             |
| 3       | Search an element             | [`p03_search.py`](implementation/problems/p03_search.py)                                 |
| 5       | Insert an element             | [`p05_insert.py`](implementation/problems/p05_insert.py)                                 |
| 6, 7    | Size                          | [`p06_size.py`](implementation/problems/p06_size.py)                                     |
| 8       | Reverse level order           | [`p08_reverse_level_order.py`](implementation/problems/p08_reverse_level_order.py)       |
| 9       | Delete tree                   | [`p09_delete_tree.py`](implementation/problems/p09_delete_tree.py)                       |
| 10, 11  | Height                        | [`p10_height.py`](implementation/problems/p10_height.py)                                 |
| 12      | Deepest node                  | [`p12_deepest_node.py`](implementation/problems/p12_deepest_node.py)                     |
| 14      | Count leaves                  | [`p14_count_leaves.py`](implementation/problems/p14_count_leaves.py)                     |
| 15      | Count full nodes              | [`p15_count_full_nodes.py`](implementation/problems/p15_count_full_nodes.py)             |
| 16      | Count half nodes              | [`p16_count_half_nodes.py`](implementation/problems/p16_count_half_nodes.py)             |
| 17      | Identical trees               | [`p17_identical_trees.py`](implementation/problems/p17_identical_trees.py)               |
| 18      | Diameter                      | [`p18_diameter.py`](implementation/problems/p18_diameter.py)                             |
| 19      | Max-sum level                 | [`p19_max_sum_level.py`](implementation/problems/p19_max_sum_level.py)                   |
| 20      | Root-to-leaf paths            | [`p20_root_to_leaf_paths.py`](implementation/problems/p20_root_to_leaf_paths.py)         |
| 21      | Path sum                      | [`p21_path_sum.py`](implementation/problems/p21_path_sum.py)                             |
| 22, 23  | Sum of elements               | [`p22_sum_of_elements.py`](implementation/problems/p22_sum_of_elements.py)               |
| 24      | Mirror tree                   | [`p24_mirror_tree.py`](implementation/problems/p24_mirror_tree.py)                       |
| 25      | Are mirrors                   | [`p25_are_mirrors.py`](implementation/problems/p25_are_mirrors.py)                       |
| 26      | LCA in a binary tree          | [`p26_lca_binary_tree.py`](implementation/problems/p26_lca_binary_tree.py)               |
| 27      | Build from InOrder + PreOrder | [`p27_build_from_in_pre.py`](implementation/problems/p27_build_from_in_pre.py)           |
| 28      | Unique tree from traversals   | [`p28_unique_from_traversals.py`](implementation/problems/p28_unique_from_traversals.py) |
| 29      | Ancestors of a node           | [`p29_ancestors.py`](implementation/problems/p29_ancestors.py)                           |
| 30      | Zigzag traversal              | [`p30_zigzag.py`](implementation/problems/p30_zigzag.py)                                 |
| 31      | Vertical sum                  | [`p31_vertical_sum.py`](implementation/problems/p31_vertical_sum.py)                     |
| 32      | Count binary trees            | [`p32_count_binary_trees.py`](implementation/problems/p32_count_binary_trees.py)         |
| 33      | Build from I/L PreOrder       | [`p33_build_il_preorder.py`](implementation/problems/p33_build_il_preorder.py)           |
| 34, 35  | Next-sibling pointers         | [`p34_next_sibling.py`](implementation/problems/p34_next_sibling.py)                     |

The examples use this tree (keys 1..7) unless stated otherwise: `1(2(4, 5), 3(6, 7))`.

### 1. Max Element

**Problem:** Find the maximum element in a binary tree (empty tree: `ValueError`).
**File:** [`p01_find_max.py`](implementation/problems/p01_find_max.py) (also solves Problem 2)

The maximum is the largest of three values: the root, the maximum of the left subtree and the maximum of the right subtree. O(n) time, O(h) stack.

```python
def find_max_recursive(root: BinaryTreeNode | None) -> int:
    if root is None:
        raise ValueError("an empty tree has no maximum")
    best = root.data
    for child in (root.left, root.right):
        if child is not None:
            best = max(best, find_max_recursive(child))
    return best
```

### 2. Max Element (Iterative)

**Problem:** Solve Problem 1 without recursion.

Run a level order traversal and keep a running best. O(n) time, O(w) space.

```python
def find_max_level_order(root: BinaryTreeNode | None) -> int:
    if root is None:
        raise ValueError("an empty tree has no maximum")
    best = root.data
    queue: deque[BinaryTreeNode] = deque([root])
    while queue:
        node = queue.popleft()
        best = max(best, node.data)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return best
```

---

### 3. Search an Element

**Problem:** Is a value stored anywhere in a binary tree (not necessarily ordered)?
**File:** [`p03_search.py`](implementation/problems/p03_search.py)

Check the root, then search the left subtree and, if needed, the right subtree. The iterative version uses an explicit stack. O(n) time.

```python
def contains(root: BinaryTreeNode[T] | None, data: T) -> bool:
    if root is None:
        return False
    if root.data == data:
        return True
    return contains(root.left, data) or contains(root.right, data)


def contains_iterative(root: BinaryTreeNode[T] | None, data: T) -> bool:
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        if node.data == data:
            return True
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return False
```

---

### 5. Insert an Element

**Problem:** Insert a value into a binary tree that is not ordered.
**File:** [`p05_insert.py`](implementation/problems/p05_insert.py)

Level order traversal; the first node with a free child slot receives the new node, which keeps the tree as compact as possible. O(n) time, O(w) space.

```python
def insert_in_binary_tree(root: BinaryTreeNode[T] | None, data: T) -> BinaryTreeNode[T]:
    new_node = BinaryTreeNode(data)
    if root is None:
        return new_node
    queue: deque[BinaryTreeNode[T]] = deque([root])
    while queue:
        node = queue.popleft()
        if node.left is None:
            node.left = new_node
            break
        queue.append(node.left)
        if node.right is None:
            node.right = new_node
            break
        queue.append(node.right)
    return root
```

---

### 6. Tree Size

**Problem:** Count the nodes of a binary tree.
**File:** [`p06_size.py`](implementation/problems/p06_size.py) (also solves Problem 7)

$\text{size} = \text{size(left)} + 1 + \text{size(right)}$. O(n) time, O(h) stack.

```python
def size_of_binary_tree(root: BinaryTreeNode[T] | None) -> int:
    if root is None:
        return 0
    return size_of_binary_tree(root.left) + 1 + size_of_binary_tree(root.right)
```

### 7. Tree Size (Iterative)

**Problem:** Solve Problem 6 without recursion.

Pop nodes from an explicit stack and count them. O(n) time.

```python
def size_of_binary_tree_iterative(root: BinaryTreeNode[T] | None) -> int:
    if root is None:
        return 0
    count = 0
    stack: list[BinaryTreeNode[T]] = [root]
    while stack:
        node = stack.pop()
        count += 1
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return count
```

---

### 8. Reverse Level Order

**Problem:** Print the nodes level by level from the deepest level up, each level left to right. For the tree below the output is $4\ 5\ 6\ 7\ 2\ 3\ 1$.
**File:** [`p08_reverse_level_order.py`](implementation/problems/p08_reverse_level_order.py)

![full_binary_tree show-in-dark](assets/types_full_tree_dark.svg#gh-light-mode-only)
![full_binary_tree show-in-light](assets/types_full_tree_light.svg#gh-dark-mode-only)

A level order traversal that enqueues the _right_ child first yields each level right to left; reversing the whole sequence gives deepest-first, left-to-right. Alternatively, collect one list per level and emit the levels bottom-up. O(n) time and space.

```python
def level_order_reverse(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    if root is None:
        return
    queue: deque[BinaryTreeNode[T]] = deque([root])
    visited: list[T] = []
    while queue:
        node = queue.popleft()
        visited.append(node.data)
        if node.right is not None:
            queue.append(node.right)
        if node.left is not None:
            queue.append(node.left)
    yield from reversed(visited)


def level_order_reverse_by_levels(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    levels: list[list[T]] = []
    current = [root] if root is not None else []
    while current:
        levels.append([node.data for node in current])
        current = [
            child for node in current for child in (node.left, node.right) if child is not None
        ]
    for level in reversed(levels):
        yield from level
```

---

### 9. Delete Tree

**Problem:** Delete every node of a binary tree.
**File:** [`p09_delete_tree.py`](implementation/problems/p09_delete_tree.py)

![TREES show-in-dark](assets/types_complete_tree_light.svg#gh-dark-mode-only)
![TREES show-in-light](assets/types_complete_tree_dark.svg#gh-light-mode-only)

A parent may only be released after its children, otherwise its links to them are lost first. **PostOrder** does this without storing anything: for the tree above the nodes go in the order $4, 5, 2, 3, 1$. Other traversals work too but need extra space. (In Python the memory is reclaimed automatically once no references remain, so "delete" means unlinking the nodes.) The iterative version avoids the recursion limit on very deep trees. O(n) time.

```python
def delete_binary_tree(root: BinaryTreeNode[T] | None) -> None:
    if root is None:
        return
    # first delete both subtrees
    delete_binary_tree(root.left)
    delete_binary_tree(root.right)
    # release the current node only after its subtrees are gone
    root.left = None
    root.right = None


def delete_binary_tree_iterative(root: BinaryTreeNode[T] | None) -> None:
    if root is None:
        return
    stack: list[BinaryTreeNode[T]] = [root]
    while stack:
        node = stack.pop()
        if node.left is not None:
            stack.append(node.left)
            node.left = None
        if node.right is not None:
            stack.append(node.right)
            node.right = None
```

---

### 10. Tree Height

**Problem:** Compute the height of a binary tree, counted in **nodes** on the longest root-to-leaf path (empty tree: 0, single node: 1; one more than the edge-based height of the glossary).
**File:** [`p10_height.py`](implementation/problems/p10_height.py) (also solves Problem 11)

$\text{height} = 1 + \max(\text{height(left)}, \text{height(right)})$. O(n) time, O(h) stack.

```python
def height_of_binary_tree(root: BinaryTreeNode[T] | None) -> int:
    if root is None:
        return 0
    return max(height_of_binary_tree(root.left), height_of_binary_tree(root.right)) + 1
```

### 11. Tree Height (Iterative)

**Problem:** Solve Problem 10 without recursion.

Level order traversal, processing exactly one level per outer iteration and counting the levels. O(n) time, O(w) space.

```python
def height_of_binary_tree_iterative(root: BinaryTreeNode[T] | None) -> int:
    if root is None:
        return 0
    height = 0
    queue: deque[BinaryTreeNode[T]] = deque([root])
    while queue:
        height += 1
        for _ in range(len(queue)):  # process exactly one level
            node = queue.popleft()
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return height
```

---

### 12. Deepest Node

**Problem:** Find the deepest node of a binary tree (the rightmost one on ties).
**File:** [`p12_deepest_node.py`](implementation/problems/p12_deepest_node.py)

The last node dequeued in a level order traversal is the deepest. A recursive version returns `(depth, node)` pairs and prefers the right side on ties. O(n) time.

```python
def deepest_node(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    if root is None:
        return None
    queue: deque[BinaryTreeNode[T]] = deque([root])
    node = root
    while queue:
        node = queue.popleft()
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return node


def deepest_node_recursive(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    def visit(node: BinaryTreeNode[T] | None, depth: int) -> tuple[int, BinaryTreeNode[T] | None]:
        if node is None:
            return -1, None
        left = visit(node.left, depth + 1)
        right = visit(node.right, depth + 1)
        best = right if right[0] >= left[0] else left
        return best if best[0] > depth else (depth, node)

    return visit(root, 0)[1]
```

---

### 14. Count Leaves

**Problem:** Count the leaves of a binary tree without recursion.
**File:** [`p14_count_leaves.py`](implementation/problems/p14_count_leaves.py)

Visit every node with an explicit stack and count those without children. In every non-empty binary tree **leaves = two-child nodes + 1**, which gives a cheap cross-check against Problem 15. O(n) time.

```python
def count_leaves(root: BinaryTreeNode[T] | None) -> int:
    count = 0
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        if node.left is None and node.right is None:
            count += 1
            continue
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return count


def count_leaves_recursive(root: BinaryTreeNode[T] | None) -> int:
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return count_leaves_recursive(root.left) + count_leaves_recursive(root.right)
```

### 15. Count Full Nodes

**Problem:** Count the nodes that have two children, without recursion.
**File:** [`p15_count_full_nodes.py`](implementation/problems/p15_count_full_nodes.py)

Level order traversal; count nodes with both children present. O(n) time, O(w) space.

```python
def count_full_nodes(root: BinaryTreeNode[T] | None) -> int:
    count = 0
    queue: deque[BinaryTreeNode[T]] = deque([root] if root is not None else [])
    while queue:
        node = queue.popleft()
        if node.left is not None and node.right is not None:
            count += 1
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return count


def count_full_nodes_recursive(root: BinaryTreeNode[T] | None) -> int:
    if root is None:
        return 0
    here = 1 if root.left is not None and root.right is not None else 0
    return here + count_full_nodes_recursive(root.left) + count_full_nodes_recursive(root.right)
```

### 16. Count Half Nodes

**Problem:** Count the nodes that have exactly one child, without recursion.
**File:** [`p16_count_half_nodes.py`](implementation/problems/p16_count_half_nodes.py)

Level order traversal; a node is a half node when exactly one of its children is present (`(left is None) != (right is None)`). Together, `leaves + full + half = n`. O(n) time, O(w) space.

```python
def count_half_nodes(root: BinaryTreeNode[T] | None) -> int:
    count = 0
    queue: deque[BinaryTreeNode[T]] = deque([root] if root is not None else [])
    while queue:
        node = queue.popleft()
        if (node.left is None) != (node.right is None):
            count += 1
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return count


def count_half_nodes_recursive(root: BinaryTreeNode[T] | None) -> int:
    if root is None:
        return 0
    here = 1 if (root.left is None) != (root.right is None) else 0
    return here + count_half_nodes_recursive(root.left) + count_half_nodes_recursive(root.right)
```

---

### 17. Identical Trees

**Problem:** Are two binary trees structurally identical, i.e. of the same shape with equal values at every position?
**File:** [`p17_identical_trees.py`](implementation/problems/p17_identical_trees.py)

Compare the roots, then the left pair and the right pair. The iterative version keeps node pairs on a stack. O(min(m, n)) time.

```python
def are_structurally_identical(
    root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None
) -> bool:
    if root1 is None and root2 is None:
        return True
    if root1 is None or root2 is None:
        return False
    return (
        root1.data == root2.data
        and are_structurally_identical(root1.left, root2.left)
        and are_structurally_identical(root1.right, root2.right)
    )


def are_structurally_identical_iterative(
    root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None
) -> bool:
    stack = [(root1, root2)]
    while stack:
        first, second = stack.pop()
        if first is None and second is None:
            continue
        if first is None or second is None or first.data != second.data:
            return False
        stack.append((first.left, second.left))
        stack.append((first.right, second.right))
    return True
```

---

### 18. Diameter

**Problem:** Find the diameter (width): the number of nodes on the longest path between two nodes of the tree.
**File:** [`p18_diameter.py`](implementation/problems/p18_diameter.py)

The longest path _through_ a node has `height(left) + height(right) + 1` nodes, so one bottom-up pass returns each height and tracks the best sum, which is O(n) (calling a separate `height` at every node would be O(n²)). The iterative version walks a root-first order backwards, so children are handled before parents.

```python
def diameter_of_binary_tree(root: BinaryTreeNode[T] | None) -> int:
    best = 0

    def height(node: BinaryTreeNode[T] | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left = height(node.left)
        right = height(node.right)
        best = max(best, left + right + 1)
        return max(left, right) + 1

    height(root)
    return best


def diameter_of_binary_tree_iterative(root: BinaryTreeNode[T] | None) -> int:
    if root is None:
        return 0
    # Root-first order: every parent appears before its children, so walking
    # the list backwards handles children before parents.
    order: list[BinaryTreeNode[T]] = []
    stack: list[BinaryTreeNode[T]] = [root]
    while stack:
        node = stack.pop()
        order.append(node)
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)

    heights: dict[BinaryTreeNode[T], int] = {}
    best = 0
    for node in reversed(order):
        left = heights[node.left] if node.left is not None else 0
        right = heights[node.right] if node.right is not None else 0
        heights[node] = max(left, right) + 1
        best = max(best, left + right + 1)
    return best
```

---

### 19. Max-Sum Level

**Problem:** Find the level whose node values add up to the largest sum (levels count from 1; the shallowest wins ties).
**File:** [`p19_max_sum_level.py`](implementation/problems/p19_max_sum_level.py)

Add every value to the total of its level, then pick the best level; or run a level order traversal and sum one level per outer iteration. O(n) time.

```python
def _level_with_max_sum(level_sums: list[int]) -> int:
    if not level_sums:
        return 0
    return max(range(len(level_sums)), key=level_sums.__getitem__) + 1


def max_sum_level(root: BinaryTreeNode[int] | None) -> int:
    level_sums: list[int] = []

    def visit(node: BinaryTreeNode[int] | None, depth: int) -> None:
        if node is None:
            return
        if depth == len(level_sums):
            level_sums.append(0)
        level_sums[depth] += node.data
        visit(node.left, depth + 1)
        visit(node.right, depth + 1)

    visit(root, 0)
    return _level_with_max_sum(level_sums)


def max_sum_level_iterative(root: BinaryTreeNode[int] | None) -> int:
    if root is None:
        return 0
    level_sums: list[int] = []
    queue: deque[BinaryTreeNode[int]] = deque([root])
    while queue:
        total = 0
        for _ in range(len(queue)):  # process exactly one level
            node = queue.popleft()
            total += node.data
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        level_sums.append(total)
    return _level_with_max_sum(level_sums)
```

---

### 20. Root-to-Leaf Paths

**Problem:** Print all root-to-leaf paths.
**File:** [`p20_root_to_leaf_paths.py`](implementation/problems/p20_root_to_leaf_paths.py)

Keep the current path in a list: append on the way down, pop on the way back, and yield a copy at each leaf. The iterative version stacks `(node, path)` pairs. O(n·h) time because each path is copied.

```python
def root_to_leaf_paths(root: BinaryTreeNode[T] | None) -> Iterator[list[T]]:
    path: list[T] = []

    def walk(node: BinaryTreeNode[T]) -> Iterator[list[T]]:
        path.append(node.data)
        if node.left is None and node.right is None:
            yield list(path)
        else:
            if node.left is not None:
                yield from walk(node.left)
            if node.right is not None:
                yield from walk(node.right)
        path.pop()

    if root is not None:
        yield from walk(root)


def root_to_leaf_paths_iterative(root: BinaryTreeNode[T] | None) -> Iterator[list[T]]:
    if root is None:
        return
    stack: list[tuple[BinaryTreeNode[T], list[T]]] = [(root, [root.data])]
    while stack:
        node, path = stack.pop()
        if node.left is None and node.right is None:
            yield path
            continue
        # Push right first so the left subtree is processed first.
        if node.right is not None:
            stack.append((node.right, [*path, node.right.data]))
        if node.left is not None:
            stack.append((node.left, [*path, node.left.data]))
```

---

### 21. Path Sum

**Problem:** Given a sum, does a path exist that starts at the root and adds up to it? (It may stop at any node; `leaf_only=True` selects the classic leaf-ending variant.)
**File:** [`p21_path_sum.py`](implementation/problems/p21_path_sum.py)

Subtract each node's value from the target while descending and stop when the remainder is 0. O(n) time.

```python
def has_path_sum(
    root: BinaryTreeNode[int] | None, target: int, *, leaf_only: bool = False
) -> bool:
    if root is None:
        return False
    remaining = target - root.data
    is_leaf = root.left is None and root.right is None
    if remaining == 0 and (is_leaf or not leaf_only):
        return True
    return has_path_sum(root.left, remaining, leaf_only=leaf_only) or has_path_sum(
        root.right, remaining, leaf_only=leaf_only
    )


def has_path_sum_iterative(
    root: BinaryTreeNode[int] | None, target: int, *, leaf_only: bool = False
) -> bool:
    if root is None:
        return False
    stack: list[tuple[BinaryTreeNode[int], int]] = [(root, target)]
    while stack:
        node, expected = stack.pop()
        remaining = expected - node.data
        is_leaf = node.left is None and node.right is None
        if remaining == 0 and (is_leaf or not leaf_only):
            return True
        if node.left is not None:
            stack.append((node.left, remaining))
        if node.right is not None:
            stack.append((node.right, remaining))
    return False
```

---

### 22. Sum of Elements

**Problem:** Add up all values of a binary tree.
**File:** [`p22_sum_of_elements.py`](implementation/problems/p22_sum_of_elements.py) (also solves Problem 23)

$\text{sum} = \text{value} + \text{sum(left)} + \text{sum(right)}$. O(n) time.

```python
def sum_of_elements(root: BinaryTreeNode[int] | None) -> int:
    if root is None:
        return 0
    return root.data + sum_of_elements(root.left) + sum_of_elements(root.right)
```

### 23. Sum of Elements (Iterative)

**Problem:** Solve Problem 22 without recursion.

```python
def sum_of_elements_iterative(root: BinaryTreeNode[int] | None) -> int:
    if root is None:
        return 0
    total = 0
    stack: list[BinaryTreeNode[int]] = [root]
    while stack:
        node = stack.pop()
        total += node.data
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return total
```

---

### 24. Mirror Tree

**Problem:** Convert a binary tree into its mirror image by interchanging the children of every node (in place).
**File:** [`p24_mirror_tree.py`](implementation/problems/p24_mirror_tree.py)

![mirror_tree show-in-dark](assets/p24_mirror_tree_dark.svg#gh-light-mode-only)
![mirror_tree show-in-light](assets/p24_mirror_tree_light.svg#gh-dark-mode-only)

Mirror both subtrees, then swap the two child references. The iterative version swaps the children of each node popped from a stack. O(n) time.

```python
def mirror(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    if root is not None:
        mirror(root.left)
        mirror(root.right)
        root.left, root.right = root.right, root.left
    return root


def mirror_iterative(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        node.left, node.right = node.right, node.left
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return root
```

---

### 25. Are Mirrors

**Problem:** Are two trees mirror images of each other?
**File:** [`p25_are_mirrors.py`](implementation/problems/p25_are_mirrors.py)

Compare the left subtree of the first tree with the _right_ subtree of the second, and vice versa. With `compare_data=False` only the shapes must be mirrored. O(min(m, n)) time.

```python
def are_mirrors(
    root1: BinaryTreeNode[T] | None,
    root2: BinaryTreeNode[T] | None,
    compare_data: bool = True,
) -> bool:
    if root1 is None and root2 is None:
        return True
    if root1 is None or root2 is None:
        return False
    if compare_data and root1.data != root2.data:
        return False
    return are_mirrors(root1.left, root2.right, compare_data) and are_mirrors(
        root1.right, root2.left, compare_data
    )


def are_mirrors_iterative(
    root1: BinaryTreeNode[T] | None,
    root2: BinaryTreeNode[T] | None,
    compare_data: bool = True,
) -> bool:
    stack = [(root1, root2)]
    while stack:
        first, second = stack.pop()
        if first is None and second is None:
            continue
        if first is None or second is None:
            return False
        if compare_data and first.data != second.data:
            return False
        stack.append((first.left, second.right))
        stack.append((first.right, second.left))
    return True
```

---

### 26. LCA in a Binary Tree

**Problem:** Find the lowest common ancestor (LCA) of nodes `a` and `b`: the deepest node having both as descendants (a node counts as its own descendant). Nodes are compared by identity; `None` is returned unless both belong to the tree.
**File:** [`p26_lca_binary_tree.py`](implementation/problems/p26_lca_binary_tree.py)

A single post-order pass finds a _candidate_: the first node that is `a` or `b`, or the node whose two subtrees each contain one target. When the candidate is itself a target, the other target must still be confirmed to lie below it, which is one extra search. O(n) time.

```python
def _find_candidate(
    root: BinaryTreeNode | None, a: BinaryTreeNode, b: BinaryTreeNode
) -> BinaryTreeNode | None:
    if root is None:
        return None
    if root is a or root is b:
        return root
    left = _find_candidate(root.left, a, b)
    right = _find_candidate(root.right, a, b)
    if left is not None and right is not None:
        return root
    return left if left is not None else right


def _subtree_contains(root: BinaryTreeNode, target: BinaryTreeNode) -> bool:
    stack = [root]
    while stack:
        node = stack.pop()
        if node is target:
            return True
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return False


def lca_binary_tree(
    root: BinaryTreeNode | None, a: BinaryTreeNode, b: BinaryTreeNode
) -> BinaryTreeNode | None:
    candidate = _find_candidate(root, a, b)
    if candidate is None:
        return None
    if candidate is a:  # a was found first: b must lie below it
        return candidate if _subtree_contains(a, b) else None
    if candidate is b:
        return candidate if _subtree_contains(b, a) else None
    return candidate
```

---

### 27. Build from InOrder + PreOrder

**Problem:** Construct the binary tree from its InOrder and PreOrder traversals (distinct values).
**File:** [`p27_build_from_in_pre.py`](implementation/problems/p27_build_from_in_pre.py)

**Inorder sequence:** $\bold{D\ B\ E\ A\ F\ C}$ &emsp; **Preorder sequence:** $\bold{A\ B\ D\ E\ C\ F}$

![tree_subtrees show-in-dark](assets/p27_inorder_preorder_split_dark.svg#gh-light-mode-only)
![tree_subtrees show-in-light](assets/p27_inorder_preorder_split_light.svg#gh-dark-mode-only)

The first PreOrder element is the root, `A`. Its position in the InOrder sequence splits the other values into the left subtree (before `A`) and the right subtree (after `A`). Repeat recursively on each part.

![tree_abcdef show-in-dark](assets/p27_tree_abcdef_dark.svg#gh-light-mode-only)
![tree_abcdef show-in-light](assets/p27_tree_abcdef_light.svg#gh-dark-mode-only)

Looking up the root with a linear search would cost O(n) per node (O(n²) in total); a dictionary from value to InOrder index makes each split O(1), so the whole build is **O(n)** time and space.

```python
def build_from_in_pre(inorder: Sequence[T], preorder: Sequence[T]) -> BinaryTreeNode[T] | None:
    if len(inorder) != len(preorder) or len(set(inorder)) != len(inorder):
        raise ValueError("the sequences are not traversals of the same tree")
    position = {value: index for index, value in enumerate(inorder)}
    if any(value not in position for value in preorder):
        raise ValueError("the sequences are not traversals of the same tree")

    next_root = 0

    def build(low: int, high: int) -> BinaryTreeNode[T] | None:
        nonlocal next_root
        if low > high:
            return None
        value = preorder[next_root]
        next_root += 1
        node = BinaryTreeNode(value)
        split = position[value]
        node.left = build(low, split - 1)
        node.right = build(split + 1, high)
        return node

    return build(0, len(inorder) - 1)
```

---

### 28. Unique Tree from Two Traversals

**Problem:** Given two traversal sequences, is the binary tree determined uniquely?
**File:** [`p28_unique_from_traversals.py`](implementation/problems/p28_unique_from_traversals.py)

It depends on the pair. If one of them is the **InOrder** traversal the tree is unique, because the root's InOrder position separates the two subtrees.

| Unique                | Not unique              |
| --------------------- | ----------------------- |
| InOrder + PreOrder    | PreOrder + PostOrder    |
| InOrder + PostOrder   | PreOrder + Level order  |
| InOrder + Level order | PostOrder + Level order |

For the two trees below, PreOrder, PostOrder and Level order are identical (`A B` or `B A`), so even all three together cannot identify the tree; only InOrder tells them apart.

![tree_ab show-in-dark](assets/p28_ambiguous_trees_dark.svg#gh-light-mode-only)
![tree_ab show-in-light](assets/p28_ambiguous_trees_light.svg#gh-dark-mode-only)

The file implements all three constructive pairs (Problem 27 covers the first one) and `traversals()`, which makes the ambiguity visible.

```python
def build_from_in_post(inorder: Sequence[T], postorder: Sequence[T]) -> BinaryTreeNode[T] | None:
    _check(inorder, postorder)
    position = {value: index for index, value in enumerate(inorder)}
    roots = iter(reversed(postorder))

    def build(low: int, high: int) -> BinaryTreeNode[T] | None:
        if low > high:
            return None
        node = BinaryTreeNode(next(roots))
        split = position[node.data]
        node.right = build(split + 1, high)
        node.left = build(low, split - 1)
        return node

    return build(0, len(inorder) - 1)


def build_from_in_level(inorder: Sequence[T], level_order: Sequence[T]) -> BinaryTreeNode[T] | None:
    _check(inorder, level_order)

    def build(inorder_part: Sequence[T], level_part: list[T]) -> BinaryTreeNode[T] | None:
        if not level_part:
            return None
        node = BinaryTreeNode(level_part[0])
        split = inorder_part.index(node.data)
        left_values = set(inorder_part[:split])
        rest = level_part[1:]
        node.left = build(inorder_part[:split], [v for v in rest if v in left_values])
        node.right = build(inorder_part[split + 1 :], [v for v in rest if v not in left_values])
        return node

    return build(list(inorder), list(level_order))
```

---

### 29. Ancestors of a Node

**Problem:** Print all ancestors of a node. For the tree below, the ancestors of $7$ are $1\ 3$ (the root-to-node path is $1\ 3\ 7$).
**File:** [`p29_ancestors.py`](implementation/problems/p29_ancestors.py)

![full_binary_tree show-in-dark](assets/types_full_tree_dark.svg#gh-light-mode-only)
![full_binary_tree show-in-light](assets/types_full_tree_light.svg#gh-dark-mode-only)

Search for the value; on the way back, every node on the path to it is an ancestor. The iterative version is a PostOrder walk: at the moment the target is met, the explicit stack holds exactly its ancestors. O(n) time, O(h) space. Both return `None` for a missing value and `[]` for the root.

```python
def ancestors(root: BinaryTreeNode[T] | None, data: T) -> list[T] | None:
    def find(node: BinaryTreeNode[T] | None) -> list[T] | None:
        if node is None:
            return None
        if node.data == data:
            return []
        for child in (node.left, node.right):
            found = find(child)
            if found is not None:
                return [node.data, *found]
        return None

    return find(root)


def ancestors_iterative(root: BinaryTreeNode[T] | None, data: T) -> list[T] | None:
    stack: list[BinaryTreeNode[T]] = []
    last_visited: BinaryTreeNode[T] | None = None
    node = root
    while stack or node is not None:
        while node is not None:
            if node.data == data:
                return [item.data for item in stack]
            stack.append(node)
            node = node.left
        top = stack[-1]
        if top.right is not None and top.right is not last_visited:
            node = top.right
        else:
            last_visited = stack.pop()
    return None
```

---

### 30. Zigzag Traversal

**Problem:** Traverse a binary tree level by level, alternating direction. For the tree below the output is $1\ 3\ 2\ 4\ 5\ 6\ 7$.
**File:** [`p30_zigzag.py`](implementation/problems/p30_zigzag.py)

![full_binary_tree show-in-dark](assets/types_full_tree_dark.svg#gh-light-mode-only)
![full_binary_tree show-in-light](assets/types_full_tree_light.svg#gh-dark-mode-only)

Use two stacks, `current` and `upcoming`, plus a direction flag. Pop from `current` and visit the node; push its children onto `upcoming` left-then-right on a left-to-right level and right-then-left otherwise. A stack reverses order, so the next level comes out in the opposite direction. When `current` is empty, swap the stacks and flip the flag. O(n) time, O(w) space.

```python
def zigzag_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    if root is None:
        return
    current: list[BinaryTreeNode[T]] = [root]
    upcoming: list[BinaryTreeNode[T]] = []
    left_to_right = True
    while current:
        node = current.pop()
        yield node.data
        first, second = (node.left, node.right) if left_to_right else (node.right, node.left)
        for child in (first, second):
            if child is not None:
                upcoming.append(child)
        if not current:
            current, upcoming = upcoming, []
            left_to_right = not left_to_right


def zigzag_levels(root: BinaryTreeNode[T] | None) -> list[list[T]]:
    levels: list[list[T]] = []
    queue: deque[BinaryTreeNode[T]] = deque([root] if root is not None else [])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.data)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        levels.append(level[::-1] if len(levels) % 2 else level)
    return levels
```

---

### 31. Vertical Sum

**Problem:** Give each node a _column_ (root: 0, left child: −1, right child: +1 relative to its parent) and output the sum of every column from left to right. The tree below has five columns and the output is $4\ 2\ 12\ 3\ 7$.
**File:** [`p31_vertical_sum.py`](implementation/problems/p31_vertical_sum.py)

| Column | Nodes   | Sum |
| ------ | ------- | --- |
| −2     | 4       | 4   |
| −1     | 2       | 2   |
| 0      | 1, 5, 6 | 12  |
| +1     | 3       | 3   |
| +2     | 7       | 7   |

![full_binary_tree show-in-dark](assets/types_full_tree_dark.svg#gh-light-mode-only)
![full_binary_tree show-in-light](assets/types_full_tree_light.svg#gh-dark-mode-only)

Walk the tree carrying the column number and add each value to a dictionary entry; finally read the dictionary in key order. O(n) time (O(n + c log c) for `c` columns when the keys are sorted).

```python
def vertical_sums(root: BinaryTreeNode[int] | None) -> list[int]:
    totals: dict[int, int] = defaultdict(int)

    def visit(node: BinaryTreeNode[int] | None, column: int) -> None:
        if node is None:
            return
        totals[column] += node.data
        visit(node.left, column - 1)
        visit(node.right, column + 1)

    visit(root, 0)
    return [totals[column] for column in sorted(totals)]


def vertical_sums_iterative(root: BinaryTreeNode[int] | None) -> list[int]:
    totals: dict[int, int] = defaultdict(int)
    queue: deque[tuple[BinaryTreeNode[int], int]] = deque([(root, 0)] if root is not None else [])
    while queue:
        node, column = queue.popleft()
        totals[column] += node.data
        if node.left is not None:
            queue.append((node.left, column - 1))
        if node.right is not None:
            queue.append((node.right, column + 1))
    return [totals[column] for column in sorted(totals)]
```

---

### 32. Count Binary Trees

**Problem:** How many different binary trees can be built with `n` nodes?
**File:** [`p32_count_binary_trees.py`](implementation/problems/p32_count_binary_trees.py)

For $n = 3$ there are $5$ shapes:

![tree_shapes show-in-dark](assets/p32_tree_shapes_dark.svg#gh-light-mode-only)
![tree_shapes show-in-light](assets/p32_tree_shapes_light.svg#gh-dark-mode-only)

Any of the `n` nodes can be the root, leaving `i` nodes for the left subtree and `n − 1 − i` for the right one:

$$C_n = \sum_{i=0}^{n-1} C_i \, C_{n-1-i} = \frac{1}{n+1}\binom{2n}{n}, \qquad C_0 = 1$$

This gives the **Catalan numbers** 1, 1, 2, 5, 14, 42, 132, 429, ...

> **Correction.** An earlier version of this chapter stated $2^n - n$. That expression happens to equal the Catalan numbers for $n \le 3$ (both give 5 for $n = 3$) but is wrong from $n = 4$ on: there are 14 shapes, not 12. The file enumerates all shapes to confirm the count.

```python
def count_binary_trees(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    return comb(2 * n, n) // (n + 1)


def count_binary_trees_dp(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    counts = [1] + [0] * n
    for size in range(1, n + 1):
        counts[size] = sum(counts[i] * counts[size - 1 - i] for i in range(size))
    return counts[n]


def enumerate_binary_trees(n: int) -> Iterator[Shape | None]:
    if n == 0:
        yield None
        return
    for left_size in range(n):
        for left in enumerate_binary_trees(left_size):
            for right in enumerate_binary_trees(n - 1 - left_size):
                yield (left, right)
```

---

### 33. Build from I/L PreOrder

**Problem:** Every node has 0 or 2 children; leaves are written `L` and internal nodes `I`. Given the PreOrder string, rebuild the tree. Example: `ILILL`.
**File:** [`p33_build_il_preorder.py`](implementation/problems/p33_build_il_preorder.py)

![tree_il show-in-dark](assets/p33_il_preorder_tree_dark.svg#gh-light-mode-only)
![tree_il show-in-light](assets/p33_il_preorder_tree_light.svg#gh-dark-mode-only)

In a normal PreOrder sequence you cannot tell where the left subtree ends. Here you can: an `L` ends its subtree immediately, and an `I` is followed by exactly two subtrees. So a single cursor over the string always knows where the next subtree starts. The iterative version keeps a stack of internal nodes that still need a child. Malformed strings (unknown symbol, too short, too long) raise `ValueError`. O(n) time.

```python
def build_il_tree(preorder: str) -> BinaryTreeNode[str]:
    symbols = iter(preorder)

    def build() -> BinaryTreeNode[str]:
        symbol = next(symbols, None)
        if symbol is None:
            raise ValueError("preorder string ends before the tree is complete")
        if symbol not in "IL":
            raise ValueError(f"unknown symbol {symbol!r}")
        node = BinaryTreeNode(symbol)
        if symbol == "I":
            node.left = build()
            node.right = build()
        return node

    root = build()
    if next(symbols, None) is not None:
        raise ValueError("unexpected symbols after the end of the tree")
    return root


def build_il_tree_iterative(preorder: str) -> BinaryTreeNode[str]:
    root: BinaryTreeNode[str] | None = None
    pending: list[BinaryTreeNode[str]] = []  # internal nodes waiting for a child
    for symbol in preorder:
        if symbol not in "IL":
            raise ValueError(f"unknown symbol {symbol!r}")
        if root is not None and not pending:
            raise ValueError("unexpected symbols after the end of the tree")
        node = BinaryTreeNode(symbol)
        if root is None:
            root = node
        else:
            parent = pending[-1]
            if parent.left is None:
                parent.left = node
            else:
                parent.right = node
                pending.pop()
        if symbol == "I":
            pending.append(node)
    if root is None or pending:
        raise ValueError("preorder string ends before the tree is complete")
    return root
```

---

### 34. Next-Sibling Pointers

**Problem:** Every node has `left`, `right` and `next_sibling` pointers, the last one `None` initially. Make `next_sibling` point to the node immediately to the right on the same level (`None` for the rightmost node of a level).
**File:** [`p34_next_sibling.py`](implementation/problems/p34_next_sibling.py) (also solves Problems 35, 88 and 89, which state the same task)

A level order traversal with a queue links the nodes of each level (similar to Problem 11). O(n) time, O(w) space.

```python
@dataclass(eq=False, slots=True)
class SiblingNode(Generic[T]):
    data: T
    left: SiblingNode[T] | None = None
    right: SiblingNode[T] | None = None
    next_sibling: SiblingNode[T] | None = None


def fill_next_siblings_queue(root: SiblingNode[T] | None) -> None:
    queue: deque[SiblingNode[T]] = deque([root] if root is not None else [])
    while queue:
        previous: SiblingNode[T] | None = None
        for _ in range(len(queue)):  # exactly one level
            node = queue.popleft()
            if previous is not None:
                previous.next_sibling = node
            previous = node
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
```

### 35. Next-Sibling Pointers (Reusing Pointers)

**Problem:** Is there a way that avoids the queue?

Reuse the pointers that are already filled. Before recursing, connect the left child to the right child, and the right child to the _left child of the parent's `next_sibling`_; this works because the parent's `next_sibling` is populated before its children are processed. It requires a **perfect** binary tree. O(n) time, O(h) stack.

```python
def fill_next_siblings_perfect(root: SiblingNode[T] | None) -> None:
    if root is None or root.left is None or root.right is None:
        return
    root.left.next_sibling = root.right
    if root.next_sibling is not None:
        root.right.next_sibling = root.next_sibling.left
    fill_next_siblings_perfect(root.left)
    fill_next_siblings_perfect(root.right)
```

**Any binary tree, O(1) space** (Problem 89). Walk the _already linked_ level through its `next_sibling` pointers and link the next level with a throw-away dummy head. No queue, no recursion.

```python
def fill_next_siblings(root: SiblingNode[T] | None) -> None:
    level_start = root
    while level_start is not None:
        dummy: SiblingNode[T] = SiblingNode(None)  # type: ignore[arg-type]
        tail = dummy
        node: SiblingNode[T] | None = level_start
        while node is not None:  # walk the already linked level
            for child in (node.left, node.right):
                if child is not None:
                    tail.next_sibling = child
                    tail = child
            node = node.next_sibling
        level_start = dummy.next_sibling
```

---

## 6.7 Generic Trees (N-ary Trees)

In a **generic tree** (N-ary tree) each node may have any number of children. A fixed array of child pointers would waste memory for nodes with few children and fail for nodes with many, so generic trees are usually stored in the **first child / next sibling** form.

![n_ary_generic_tree show-in-dark](assets/generic_tree_dark.svg#gh-light-mode-only)
![n_ary_generic_tree show-in-light](assets/generic_tree_light.svg#gh-dark-mode-only)

### Representation of generic trees

To reach every node it is enough to

- link the children of the same parent (the _siblings_) from left to right, and
- remove the links from the parent to all children except the first.

![n_ary_generic_tree_representation show-in-dark](assets/generic_fcns_links_dark.svg#gh-light-mode-only)
![n_ary_generic_tree_representation show-in-light](assets/generic_fcns_links_light.svg#gh-dark-mode-only)

All children can still be reached: start at the parent's first child and follow the sibling links. The links actually stored in memory look like this:

![n_ary_generic_tree_node_sibling_representation show-in-dark](assets/generic_fcns_nodes_dark.svg#gh-light-mode-only)
![n_ary_generic_tree_node_sibling_representation show-in-light](assets/generic_fcns_nodes_light.svg#gh-dark-mode-only)

The node declaration (and helpers to convert from and to a readable nested form) are in [`generic_tree.py`](implementation/concepts/generic_tree.py):

```python
@dataclass(eq=False, slots=True)
class GenericTreeNode:
    data: int
    first_child: GenericTreeNode | None = None
    next_sibling: GenericTreeNode | None = None


def children(node: GenericTreeNode) -> Iterator[GenericTreeNode]:
    child = node.first_child
    while child is not None:
        yield child
        child = child.next_sibling


def from_nested(nested: tuple[int, list]) -> GenericTreeNode:
    data, kids = nested
    node = GenericTreeNode(data)
    previous: GenericTreeNode | None = None
    for kid in kids:
        child = from_nested(kid)
        if previous is None:
            node.first_child = child
        else:
            previous.next_sibling = child
        previous = child
    return node


def to_nested(node: GenericTreeNode) -> tuple[int, list]:
    return (node.data, [to_nested(child) for child in children(node)])
```

**Note.** `first_child` and `next_sibling` play the roles of `left` and `right`, so _every_ generic tree is an ordinary binary tree in disguise. That is why, in practice, only binary trees need to be implemented: any generic tree can be handled with binary tree code.

### Generic Trees: Problems & Solutions

| Problem | Short name               | File                                                                                     |
| ------- | ------------------------ | ---------------------------------------------------------------------------------------- |
| 36      | Generic tree sum         | [`p36_generic_tree_sum.py`](implementation/problems/p36_generic_tree_sum.py)             |
| 37, 38  | k-ary height bounds      | [`p37_kary_height_bounds.py`](implementation/problems/p37_kary_height_bounds.py)         |
| 39      | Height from parent array | [`p39_parent_array_height.py`](implementation/problems/p39_parent_array_height.py)       |
| 40      | Count siblings           | [`p40_count_siblings.py`](implementation/problems/p40_count_siblings.py)                 |
| 41      | Count children           | [`p41_count_children.py`](implementation/problems/p41_count_children.py)                 |
| 42      | Isomorphic trees         | [`p42_isomorphic_trees.py`](implementation/problems/p42_isomorphic_trees.py)             |
| 43      | Quasi-isomorphic trees   | [`p43_quasi_isomorphic_trees.py`](implementation/problems/p43_quasi_isomorphic_trees.py) |
| 44      | Build full k-ary tree    | [`p44_build_kary_tree.py`](implementation/problems/p44_build_kary_tree.py)               |

### 36. Generic Tree Sum

**Problem:** Sum all elements of a generic tree stored in first child / next sibling form.
**File:** [`p36_generic_tree_sum.py`](implementation/problems/p36_generic_tree_sum.py)

Add the node's value to the sum of its `first_child` subtree and its `next_sibling` chain. The implementation uses an explicit stack, so trees with very many siblings or great depth do not hit the recursion limit. O(n) time.

```python
def sum_of_elements(root: GenericTreeNode | None) -> int:
    total = 0
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        total += node.data
        if node.first_child is not None:
            stack.append(node.first_child)
        if node.next_sibling is not None:
            stack.append(node.next_sibling)
    return total
```

---

### 37. Max Height of a k-ary Tree

**Problem:** For a 4-ary tree (every node has at most 4 children), what is the _maximum_ height with 100 nodes? (A single node has height 0.)
**File:** [`p37_kary_height_bounds.py`](implementation/problems/p37_kary_height_bounds.py) (also solves Problem 38)

To get the maximum height give every node a single child: a chain of 100 nodes has height **99**. If at least one node must have 4 children, keep one node with 4 children and give the others one child each: the height is **96**. In general the height is $n - 4$ (or $n - k$ for a k-ary tree). Brute-force enumeration of all small trees confirms both formulas.

```python
def max_height(n: int) -> int:
    if n < 1:
        raise ValueError("a tree needs at least one node")
    return n - 1


def max_height_with_full_node(n: int, k: int) -> int:
    if k < 1 or n < k + 1:
        raise ValueError("a node with k children needs at least k + 1 nodes")
    return n - k
```

### 38. Min Height of a k-ary Tree

**Problem:** What is the _minimum_ possible height of a 4-ary tree with `n` nodes?

To minimise the height, fill every level completely (4 children per node). A tree of height `h` then holds at most

| Height `h` | Nodes on level `h` | Total nodes up to height `h` |
| ---------- | ------------------ | ---------------------------- |
| 0          | $1$                | $1$                          |
| 1          | $4$                | $1 + 4 = 5$                  |
| 2          | $4^2$              | $1 + 4 + 16 = 21$            |
| 3          | $4^3$              | $1 + 4 + 16 + 64 = 85$       |
| `h`        | $4^h$              | $\dfrac{4^{h+1} - 1}{3}$     |

For `n` nodes the smallest `h` that satisfies $n \le \frac{4^{h+1}-1}{3}$ is

$$
\begin{aligned}
& 4^{h+1} \ge 3n + 1 \\
& \implies h + 1 \ge \log_4(3n + 1) \\
& \implies h = \lceil \log_4(3n + 1) \rceil - 1
\end{aligned}
$$

(the ceiling is needed because `h` is an integer). For a k-ary tree: $h = \lceil \log_k((k-1)\,n + 1) \rceil - 1$. For $n = 100$, $k = 4$ the minimum height is 4. The code avoids floating-point logarithms by searching for the first `h` whose capacity reaches `n`; this takes O(log n) time.

```python
def max_nodes(height: int, k: int) -> int:
    if height < 0 or k < 2:
        raise ValueError("height must be >= 0 and k >= 2")
    return (k ** (height + 1) - 1) // (k - 1)


def min_height(n: int, k: int) -> int:
    if n < 1 or k < 2:
        raise ValueError("n must be >= 1 and k >= 2")
    height = 0
    while max_nodes(height, k) < n:
        height += 1
    return height
```

---

### 39. Height from a Parent Array

**Problem:** `parents[i]` is the parent of node `i` (the root has parent −1). Find the height of the tree. For the array below the answer is 4: node 8 lies on the path $8 \to 7 \to 2 \to 1 \to 0$.
**File:** [`p39_parent_array_height.py`](implementation/problems/p39_parent_array_height.py)

![array show-in-dark](assets/p39_parent_array_dark.svg#gh-light-mode-only)
![array show-in-light](assets/p39_parent_array_light.svg#gh-dark-mode-only)

The corresponding tree:

![tree_numbered show-in-dark](assets/p39_parent_array_tree_dark.svg#gh-light-mode-only)
![tree_numbered show-in-light](assets/p39_parent_array_tree_light.svg#gh-dark-mode-only)

> **Figure note.** According to the array, node 3 is also a child of node 6; the drawing omits it. The height is not affected.

Start at every node, climb to the parent until −1 is reached, and keep the longest climb. This is O(n²) time (on a skewed tree the same chain is climbed again and again) and O(1) space. Remembering the depth of every node already resolved gives **O(n)** time at the cost of O(n) space. Both versions validate the input (exactly one root, indices in range, no cycles).

```python
def tree_height(parents: Sequence[int]) -> int:
    _validate(parents)
    n = len(parents)
    best = 0
    for start in range(n):
        steps, node = 0, start
        while parents[node] != -1:
            node = parents[node]
            steps += 1
            if steps >= n:
                raise ValueError("parent array contains a cycle")
        best = max(best, steps)
    return best


def tree_height_memo(parents: Sequence[int]) -> int:
    _validate(parents)
    n = len(parents)
    depth = [-1] * n  # -1 means "not computed yet"
    for start in range(n):
        path: list[int] = []
        node = start
        while node != -1 and depth[node] == -1:
            path.append(node)
            node = parents[node]
            if len(path) > n:
                raise ValueError("parent array contains a cycle")
        known = -1 if node == -1 else depth[node]
        for offset, visited in enumerate(reversed(path), start=1):
            depth[visited] = known + offset
    return max(depth)
```

---

### 40. Count Siblings

**Problem:** Count the siblings of a node in a generic tree.
**File:** [`p40_count_siblings.py`](implementation/problems/p40_count_siblings.py)

A node links only to the siblings that come _after_ it, so the answer depends on what is known: from the node alone only the following siblings can be counted; with its parent as well, all of them. O(k) time for `k` siblings.

```python
def count_next_siblings(node: GenericTreeNode) -> int:
    count = 0
    current = node.next_sibling
    while current is not None:
        count += 1
        current = current.next_sibling
    return count


def count_siblings(parent: GenericTreeNode, node: GenericTreeNode) -> int:
    children = 0
    found = False
    current = parent.first_child
    while current is not None:
        children += 1
        found = found or current is node
        current = current.next_sibling
    if not found:
        raise ValueError("node is not a child of parent")
    return children - 1
```

### 41. Count Children

**Problem:** Count the children of a node in a generic tree.
**File:** [`p41_count_children.py`](implementation/problems/p41_count_children.py)

Go to the first child, then follow `next_sibling` to the end of the chain. O(k) time, O(1) space.

```python
def count_children(node: GenericTreeNode) -> int:
    count = 0
    child = node.first_child
    while child is not None:
        count += 1
        child = child.next_sibling
    return count
```

---

### 42. Isomorphic Trees

**Problem:** Are two binary trees isomorphic, i.e. do they have the same structure (values do not matter)?
**File:** [`p42_isomorphic_trees.py`](implementation/problems/p42_isomorphic_trees.py)

![trees_three show-in-dark](assets/p42_isomorphic_trees_dark.svg#gh-light-mode-only)
![trees_three show-in-light](assets/p42_isomorphic_trees_light.svg#gh-dark-mode-only)

In the diagram the tree in the middle is not isomorphic to the other two, but the tree on the right is isomorphic to the tree on the left. Both trees are empty, or both are non-empty with isomorphic left subtrees and isomorphic right subtrees. O(min(m, n)) time.

```python
def are_isomorphic(root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None) -> bool:
    if root1 is None and root2 is None:
        return True
    if root1 is None or root2 is None:
        return False
    return are_isomorphic(root1.left, root2.left) and are_isomorphic(root1.right, root2.right)
```

---

### 43. Quasi-Isomorphic Trees

**Problem:** Two trees are quasi-isomorphic if one becomes the other after swapping the left and right children of some nodes. Only the shape matters, not the values. Decide whether two trees are.
**File:** [`p43_quasi_isomorphic_trees.py`](implementation/problems/p43_quasi_isomorphic_trees.py)

![trees_two show-in-dark](assets/p43_quasi_isomorphic_trees_dark.svg#gh-light-mode-only)
![trees_two show-in-light](assets/p43_quasi_isomorphic_trees_light.svg#gh-dark-mode-only)

The trees above are quasi-isomorphic: swapping the children of the nodes in the left tree yields the right tree.

_Direct recursion:_ the children match **straight** (left with left, right with right) **or crossed** (left with right, right with left); up to four recursive calls per node, O(n²) in the worst case.

_Canonical form (faster):_ describe each subtree by the tuple `(a, b)` of its children's descriptions **sorted**; two trees are quasi-isomorphic exactly when their canonical shapes are equal. Ordering two children costs time proportional to the smaller one, so building the shapes is O(n log n) and the final comparison O(n).

```python
def are_quasi_isomorphic(root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None) -> bool:
    if root1 is None and root2 is None:
        return True
    if root1 is None or root2 is None:
        return False
    straight = are_quasi_isomorphic(root1.left, root2.left) and are_quasi_isomorphic(
        root1.right, root2.right
    )
    if straight:
        return True
    return are_quasi_isomorphic(root1.left, root2.right) and are_quasi_isomorphic(
        root1.right, root2.left
    )


def canonical_shape(root: BinaryTreeNode[T] | None) -> tuple:
    if root is None:
        return ()
    left = canonical_shape(root.left)
    right = canonical_shape(root.right)
    return (left, right) if left <= right else (right, left)


def are_quasi_isomorphic_canonical(
    root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None
) -> bool:
    return canonical_shape(root1) == canonical_shape(root2)
```

---

### 44. Build a Full k-ary Tree

**Problem:** In a full k-ary tree every node has 0 or `k` children. Given its PreOrder traversal as a string of `I` (internal) and `L` (leaf) symbols, rebuild the tree. (A PreOrder sequence of plain values would not determine the shape, so the marker is part of the input; for `k = 2` this is Problem 33.) The figure shows a full 3-ary tree.
**File:** [`p44_build_kary_tree.py`](implementation/problems/p44_build_kary_tree.py)

![k_ary_tree show-in-dark](assets/p44_kary_tree_dark.svg#gh-light-mode-only)
![k_ary_tree show-in-light](assets/p44_kary_tree_light.svg#gh-dark-mode-only)

A leaf ends its subtree; an internal node is followed by exactly `k` subtrees, so one shared cursor over the string finds where each subtree starts. The node declaration holds a list of children. O(n) time, O(h) stack; an iterative version uses a stack of internal nodes still missing children.

> In a _complete_ k-ary tree stored in an **array**, the children of the node at index `i` are at `k·i + 1 … k·i + k`. That is the array (heap) layout and is unrelated to rebuilding a tree from a PreOrder string.

```python
@dataclass(eq=False, slots=True)
class KaryNode:
    data: str
    children: list[KaryNode] = field(default_factory=list)


def build_full_kary_tree(preorder: str, k: int) -> KaryNode:
    if k < 1:
        raise ValueError("k must be at least 1")
    symbols = iter(preorder)

    def build() -> KaryNode:
        symbol = next(symbols, None)
        if symbol is None:
            raise ValueError("preorder string ends before the tree is complete")
        if symbol not in "IL":
            raise ValueError(f"unknown symbol {symbol!r}")
        node = KaryNode(symbol)
        if symbol == "I":
            node.children = [build() for _ in range(k)]
        return node

    root = build()
    if next(symbols, None) is not None:
        raise ValueError("unexpected symbols after the end of the tree")
    return root


def build_full_kary_tree_iterative(preorder: str, k: int) -> KaryNode:
    if k < 1:
        raise ValueError("k must be at least 1")
    root: KaryNode | None = None
    pending: list[KaryNode] = []  # internal nodes that still miss children
    for symbol in preorder:
        if symbol not in "IL":
            raise ValueError(f"unknown symbol {symbol!r}")
        if root is not None and not pending:
            raise ValueError("unexpected symbols after the end of the tree")
        node = KaryNode(symbol)
        if root is None:
            root = node
        else:
            parent = pending[-1]
            parent.children.append(node)
            if len(parent.children) == k:
                pending.pop()
        if symbol == "I":
            pending.append(node)
    if root is None or pending:
        raise ValueError("preorder string ends before the tree is complete")
    return root
```

---

## 6.8 Threaded Binary Trees

The traversals of Section 6.6 need an auxiliary structure: a stack for PreOrder, InOrder and PostOrder, a queue for level order. This section introduces traversals that need **neither**. They are called _threaded binary tree traversals_ or _stack/queue-less traversals_.

### Issues with regular binary tree traversals

- The stack or queue can need a lot of space (O(h) or O(w)).
- Most pointers of a binary tree are `None`: a tree with `n` nodes has `n + 1` of them, all wasted.
- Finding the _successor_ of a given node (in PreOrder, InOrder or PostOrder) is awkward without parent pointers.

![tree_linked show-in-dark](assets/threaded_null_pointers_dark.svg#gh-light-mode-only)
![tree_linked show-in-light](assets/threaded_null_pointers_light.svg#gh-dark-mode-only)

### Motivation

A traversal needs a stack or queue only to _remember where to continue_ after finishing a left subtree. If that information is stored in the otherwise empty pointers, the memory is no longer needed. The usual convention stores **predecessor / successor** information there; such special pointers are called **threads**, and trees that use them are **threaded binary trees**.

### Classification

| Kind                         | What is stored in the empty pointers                                        |
| ---------------------------- | --------------------------------------------------------------------------- |
| Left threaded                | predecessor in the empty **left** pointers only                             |
| Right threaded               | successor in the empty **right** pointers only                              |
| Fully threaded (or threaded) | predecessor in the empty left pointers **and** successor in the empty right |

The rest of this section uses fully threaded trees.

| Type by traversal  | Empty left pointer holds | Empty right pointer holds |
| ------------------ | ------------------------ | ------------------------- |
| PreOrder threaded  | PreOrder predecessor     | PreOrder successor        |
| InOrder threaded   | InOrder predecessor      | InOrder successor         |
| PostOrder threaded | PostOrder predecessor    | PostOrder successor       |

The representations are alike, so the discussion below uses **InOrder** threaded trees.

### Node structure

A program must be able to tell a real child from a thread, so every node gets two tag fields:

![node_threaded show-in-dark](assets/threaded_node_structure_dark.svg#gh-light-mode-only)
![node_threaded show-in-light](assets/threaded_node_structure_light.svg#gh-dark-mode-only)

| Tag              | Regular binary tree        | Threaded binary tree                              |
| ---------------- | -------------------------- | ------------------------------------------------- |
| `left_tag == 0`  | `left` is `None`           | `left` is a **thread** to the InOrder predecessor |
| `left_tag == 1`  | `left` is the left child   | `left` is the left child                          |
| `right_tag == 0` | `right` is `None`          | `right` is a **thread** to the InOrder successor  |
| `right_tag == 1` | `right` is the right child | `right` is the right child                        |

All code of this section is in [`threaded_binary_tree.py`](implementation/concepts/threaded_binary_tree.py).

```python
class ThreadedBinaryTreeNode:
    __slots__ = ("data", "left", "left_tag", "right", "right_tag")

    def __init__(self, data: int | None) -> None:
        self.data = data
        self.left: ThreadedBinaryTreeNode | None = None
        self.left_tag = 0
        self.right: ThreadedBinaryTreeNode | None = None
        self.right_tag = 0
```

An InOrder threaded tree looks like the one below (dotted arrows are the threads). The left pointer of the leftmost node (2) and the right pointer of the rightmost node (31) would still hang in the air.

![tree_threaded show-in-dark](assets/threaded_inorder_tree_dark.svg#gh-light-mode-only)
![tree_threaded show-in-light](assets/threaded_inorder_tree_light.svg#gh-dark-mode-only)

**Where should those two pointers point?** The convention is a special **header** (dummy) node that is present even for an empty tree. Its `right_tag` is 1 and its `right` points to itself; its `left` points to the root (`left_tag == 1`), or to itself with `left_tag == 0` for an empty tree. The leftmost node's left thread and the rightmost node's right thread then point to the header, which is also how a traversal knows it is finished.

![header_node show-in-dark](assets/threaded_header_node_dark.svg#gh-light-mode-only)
![header_node show-in-light](assets/threaded_header_node_light.svg#gh-dark-mode-only)

With this convention the tree above looks like this:

![tree_threaded_header show-in-dark](assets/threaded_tree_with_header_dark.svg#gh-light-mode-only)
![tree_threaded_header show-in-light](assets/threaded_tree_with_header_light.svg#gh-dark-mode-only)

### Finding the InOrder successor

**Strategy.** If `P`'s right pointer is a thread, it _is_ the successor. Otherwise `P` has a right subtree and its successor is the **leftmost node of that subtree**. The predecessor is symmetric.

```python
def inorder_successor(node: ThreadedBinaryTreeNode) -> ThreadedBinaryTreeNode:
    if node.right_tag == 0:
        return node.right
    position = node.right
    while position.left_tag == 1:
        position = position.left
    return position


def inorder_predecessor(node: ThreadedBinaryTreeNode) -> ThreadedBinaryTreeNode:
    if node.left_tag == 0:
        return node.left
    position = node.left
    while position.right_tag == 1:
        position = position.right
    return position
```

Time: O(h) in the worst case (one descent), but O(1) _amortised_ over a complete traversal because every edge is walked at most twice. Space: O(1).

### InOrder traversal

Start at the header and keep asking for the successor until the header comes back.

```python
def inorder_traversal(header: ThreadedBinaryTreeNode) -> Iterator[int]:
    node = inorder_successor(header)
    while node is not header:
        yield node.data
        node = inorder_successor(node)


def reverse_inorder_traversal(header: ThreadedBinaryTreeNode) -> Iterator[int]:
    node = inorder_predecessor(header)
    while node is not header:
        yield node.data
        node = inorder_predecessor(node)
```

O(n) time, **O(1) space**.

### Finding the PreOrder successor in an InOrder threaded tree

**Strategy.** If `P` has a left child, that child is next. Otherwise follow the right threads upward until a node with a _real_ right child is found; that child is next. (The thread chain may end at the header, which signals the end of the traversal.)

```python
def preorder_successor(node: ThreadedBinaryTreeNode) -> ThreadedBinaryTreeNode:
    if node.left_tag == 1:
        return node.left
    position = node
    while position.right_tag == 0:
        position = position.right
    return position.right
```

### PreOrder traversal

```python
def preorder_traversal(header: ThreadedBinaryTreeNode) -> Iterator[int]:
    node = preorder_successor(header)
    while node is not header:
        yield node.data
        node = preorder_successor(node)
```

O(n) time, O(1) space.

> **Note.** InOrder and PreOrder successors are easy in a threaded tree. The **PostOrder** successor is hard without a stack, which is why PostOrder threading is rarely used.

### Inserting nodes

Attach a node `Q` as the **right child** of `P`. Two cases:

- `P` has no right child: `Q` simply takes over `P`'s right thread, and `P` becomes `Q`'s predecessor thread.

  ![threaded_tree_insert show-in-dark](assets/threaded_insert_no_right_child_dark.svg#gh-light-mode-only)
  ![threaded_tree_insert show-in-light](assets/threaded_insert_no_right_child_light.svg#gh-dark-mode-only)

- `P` has a right child `R`: `Q` takes over the whole right subtree, and the _leftmost node of that subtree_ must now have its left thread point to `Q` (it used to point to `P`).

  ![threaded_tree_insert show-in-dark](assets/threaded_insert_with_right_child_dark.svg#gh-light-mode-only)
  ![threaded_tree_insert show-in-light](assets/threaded_insert_with_right_child_light.svg#gh-dark-mode-only)

The same four assignments handle both cases:

```python
def insert_right(p: ThreadedBinaryTreeNode, q: ThreadedBinaryTreeNode) -> None:
    q.right = p.right
    q.right_tag = p.right_tag
    q.left = p
    q.left_tag = 0
    p.right = q
    p.right_tag = 1
    if q.right_tag == 1:  # q inherited a subtree: fix the thread of its leftmost node
        leftmost = q.right
        while leftmost.left_tag == 1:
            leftmost = leftmost.left
        leftmost.left = q
```

O(h) time in the second case (finding the leftmost node), O(1) otherwise.

### A complete threaded search tree

`ThreadedBinaryTree` puts the pieces together: a binary search tree whose `insert` adds a new leaf and fills in _both_ of its threads, and which can be iterated in ascending, descending or PreOrder order without a stack.

```python
class ThreadedBinaryTree:
    def __init__(self) -> None:
        self.header = ThreadedBinaryTreeNode(None)
        self.header.left = self.header  # empty tree: left thread to itself
        self.header.right = self.header
        self.header.right_tag = 1

    def insert(self, key: int) -> None:
        new = ThreadedBinaryTreeNode(key)
        header = self.header
        if header.left_tag == 0:  # empty tree: the new node is the root
            new.left = new.right = header
            header.left = new
            header.left_tag = 1
            return
        node = header.left
        while True:
            if key == node.data:
                return
            if key < node.data:
                if node.left_tag == 0:  # free left slot: inherit the predecessor thread
                    new.left = node.left
                    new.right = node
                    node.left = new
                    node.left_tag = 1
                    return
                node = node.left
            else:
                if node.right_tag == 0:  # free right slot: inherit the successor thread
                    new.right = node.right
                    new.left = node
                    node.right = new
                    node.right_tag = 1
                    return
                node = node.right

    def __iter__(self) -> Iterator[int]:
        return inorder_traversal(self.header)

    def preorder(self) -> Iterator[int]:
        return preorder_traversal(self.header)

    def reversed(self) -> Iterator[int]:
        return reverse_inorder_traversal(self.header)
```

### Threaded Binary Trees: Problems & Solutions

| Problem | Short name         | File                                                                             |
| ------- | ------------------ | -------------------------------------------------------------------------------- |
| 45      | PreOrder successor | [`p45_preorder_successor.py`](implementation/problems/p45_preorder_successor.py) |
| 46      | InOrder successor  | [`p46_inorder_successor.py`](implementation/problems/p46_inorder_successor.py)   |

### 45. PreOrder Successor

**Problem:** Find the PreOrder successor of a node in an ordinary (unthreaded) binary tree without changing any pointer.
**File:** [`p45_preorder_successor.py`](implementation/problems/p45_preorder_successor.py)

If the node has a left child, that child is next. Otherwise climb through the remembered ancestors until one has a right child; that child is next. The ancestors live on a stack **owned by the caller**: start at the root with an empty list and pass each returned node back in. One call is O(h) in the worst case, O(1) amortised over a whole walk.

```python
def preorder_successor(
    node: BinaryTreeNode, ancestors: list[BinaryTreeNode]
) -> BinaryTreeNode | None:
    if node.left is not None:
        ancestors.append(node)
        return node.left
    current = node
    while current.right is None:
        if not ancestors:
            return None
        current = ancestors.pop()
    return current.right


def pre_order_walk(root: BinaryTreeNode[T] | None) -> Iterator[BinaryTreeNode[T]]:
    ancestors: list[BinaryTreeNode[T]] = []
    node = root
    while node is not None:
        yield node
        node = preorder_successor(node, ancestors)
```

---

### 46. InOrder Successor

**Problem:** Find the InOrder successor of a node in an ordinary (unthreaded) binary tree.
**File:** [`p46_inorder_successor.py`](implementation/problems/p46_inorder_successor.py)

The first node of an InOrder walk is the leftmost node; on the way down, nodes whose left child was followed are pushed on a caller-owned stack. The successor of a node is the leftmost node of its right subtree (pushing the nodes passed on the way) or, without a right child, the node popped from the stack. A whole walk is O(n) time with O(h) stack. (The original chapter used module-level "static" variables for this state; an explicit stack parameter is reentrant and works for several walks at once.)

```python
def first_in_order(
    root: BinaryTreeNode[T] | None, ancestors: list[BinaryTreeNode[T]]
) -> BinaryTreeNode[T] | None:
    node = root
    while node is not None and node.left is not None:
        ancestors.append(node)
        node = node.left
    return node


def inorder_successor(
    node: BinaryTreeNode[T], ancestors: list[BinaryTreeNode[T]]
) -> BinaryTreeNode[T] | None:
    if node.right is None:
        return ancestors.pop() if ancestors else None
    current = node.right
    while current.left is not None:
        ancestors.append(current)
        current = current.left
    return current


def in_order_walk(root: BinaryTreeNode[T] | None) -> Iterator[BinaryTreeNode[T]]:
    ancestors: list[BinaryTreeNode[T]] = []
    node = first_in_order(root, ancestors)
    while node is not None:
        yield node
        node = inorder_successor(node, ancestors)
```

---

## 6.9 Expression Trees

An **expression tree** is a binary tree whose _leaves are operands_ and whose _internal nodes are operators_; the children of an operator are its operands. A unary operator has one empty subtree. The tree for $(A + B * C) / D$:

![tree_expression show-in-dark](assets/expr_tree_example_dark.svg#gh-light-mode-only)
![tree_expression show-in-light](assets/expr_tree_example_light.svg#gh-dark-mode-only)

The structure of the tree encodes precedence and associativity, so no parentheses are needed, and the three depth-first traversals give the three notations:

| Traversal | Result for the tree above            | Notation                 |
| --------- | ------------------------------------ | ------------------------ |
| PreOrder  | `/ + A * B C D`                      | prefix                   |
| InOrder   | `A + B * C / D` (parentheses needed) | infix                    |
| PostOrder | `A B C * + D /`                      | postfix (Reverse Polish) |

All code is in [`expression_tree.py`](implementation/concepts/expression_tree.py).

### Building the tree from a postfix expression

Scan the postfix expression from left to right with a **stack of subtrees**:

- an **operand** becomes a one-node tree that is pushed;
- an **operator** pops two trees (`T1` first, then `T2`), becomes the root of a new tree with `T2` as its left and `T1` as its right child, and the new tree is pushed.

A valid expression leaves exactly one tree on the stack; a malformed expression or an unexpected character raises `ValueError`. O(n) time and space.

```python
_OPERATORS = frozenset("+-*/^")


def build_expression_tree(postfix: str) -> BinaryTreeNode:
    stack: list[BinaryTreeNode] = []
    for position, char in enumerate(postfix):
        if char.isspace():
            continue
        if char.isalnum():
            stack.append(BinaryTreeNode(char))
        elif char in _OPERATORS:
            if len(stack) < 2:
                raise ValueError(f"operator {char!r} is missing an operand")
            right = stack.pop()
            left = stack.pop()
            stack.append(BinaryTreeNode(char, left, right))
        else:
            raise ValueError(f"unexpected character {char!r} at position {position}")
    if len(stack) != 1:
        raise ValueError("malformed postfix expression")
    return stack[0]
```

**Example:** for the input $A\ B\ C\ *\ +\ D\ /$ the first three symbols are operands, so three one-node trees are pushed:

![stack_expression_tree_1 show-in-dark](assets/expr_build_step_1_dark.svg#gh-light-mode-only)
![stack_expression_tree_1 show-in-light](assets/expr_build_step_1_light.svg#gh-dark-mode-only)

`*` is read: two trees are popped, `*` becomes their root, and the new tree is pushed.

![stack_expression_tree_2 show-in-dark](assets/expr_build_step_2_dark.svg#gh-light-mode-only)
![stack_expression_tree_2 show-in-light](assets/expr_build_step_2_light.svg#gh-dark-mode-only)

`+` is read: the same step again.

![stack_expression_tree_3 show-in-dark](assets/expr_build_step_3_dark.svg#gh-light-mode-only)
![stack_expression_tree_3 show-in-light](assets/expr_build_step_3_light.svg#gh-dark-mode-only)

The operand `D` is read: a one-node tree is pushed.

![stack_expression_tree_4 show-in-dark](assets/expr_build_step_4_dark.svg#gh-light-mode-only)
![stack_expression_tree_4 show-in-light](assets/expr_build_step_4_light.svg#gh-dark-mode-only)

Finally `/` is read: the last two trees are merged and the finished tree is left on the stack.

![stack_expression_tree_5 show-in-dark](assets/expr_build_step_5_dark.svg#gh-light-mode-only)
![stack_expression_tree_5 show-in-light](assets/expr_build_step_5_light.svg#gh-dark-mode-only)

### Using the tree

**Evaluation** is a PostOrder traversal: evaluate both subtrees, then apply the operator. Digits are numbers, letters are looked up in a dictionary. **Infix output** is an InOrder traversal that parenthesises every operator node, which makes the structure explicit.

```python
def evaluate(root: BinaryTreeNode, variables: dict[str, float] | None = None) -> float:
    values = variables or {}
    operations = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b,
        "^": lambda a, b: a**b,
    }

    def visit(node: BinaryTreeNode) -> float:
        if node.data in operations:
            return operations[node.data](visit(node.left), visit(node.right))
        return int(node.data) if node.data.isdigit() else values[node.data]

    return visit(root)


def to_infix(root: BinaryTreeNode) -> str:
    if root.left is None and root.right is None:
        return root.data
    return f"({to_infix(root.left)}{root.data}{to_infix(root.right)})"
```

---

## 6.10 XOR Trees

This idea is the tree counterpart of the _memory-efficient doubly linked list_ of the Linked Lists chapter. Like threaded trees, it lets a program move **back (to the parent) and forth (to the children)** without a stack or queue, using the ⊕ (XOR) operation. Instead of storing addresses, each node stores:

| Field   | Stores                                 |
| ------- | -------------------------------------- |
| `left`  | address(parent) ⊕ address(left child)  |
| `right` | address(parent) ⊕ address(right child) |

The root's parent and the leaves' children are `NULL` (address 0).

![tree_linked_2 show-in-dark](assets/xor_tree_links_dark.svg#gh-light-mode-only)
![tree_linked_2 show-in-light](assets/xor_tree_links_light.svg#gh-dark-mode-only)

The tree above is therefore stored as:

![tree_xor show-in-dark](assets/xor_tree_layout_dark.svg#gh-light-mode-only)
![tree_xor show-in-light](assets/xor_tree_layout_light.svg#gh-dark-mode-only)

**Moving around.** XOR is its own inverse, so one known address recovers the other:

| You are at | You know              | Compute                 | You reach          |
| ---------- | --------------------- | ----------------------- | ------------------ |
| root       | parent = `NULL`       | `root.left ⊕ NULL`      | its left child `B` |
| `B`        | parent `A`            | `B.left ⊕ A`            | its left child `D` |
| `B`        | left child `D`        | `B.left ⊕ D`            | its parent `A`     |
| `B`        | right child (any one) | `B.right ⊕ right child` | its parent `A`     |

Going _down_ needs the address of the node you came from, and the traversal starts at the root, whose parent is `NULL`. A complete traversal also has to know which child to visit next when it climbs back up, so practical implementations keep a little extra bookkeeping.

**Trade-offs.** The representation saves one pointer per node compared with a tree that has parent pointers, but it needs a language in which addresses can be manipulated as integers (C, C++), it cannot be used with garbage collectors that move objects, and it hides the pointers from debuggers. In Python, where references are opaque, it is a curiosity; it is included to show that structure can be encoded arithmetically.

---

## 6.11 Binary Search Trees (BSTs)

### Why binary search trees?

In the trees seen so far the data of a node is unrestricted, so searching for an element means looking in _both_ subtrees: O(n) in the worst case. A **binary search tree** imposes an order on the data, so each comparison discards a whole subtree and the search cost drops to O(h), O(log n) for a balanced tree.

### The BST property

For **every** node:

- all keys in its left subtree are **smaller** than its key,
- all keys in its right subtree are **greater** than its key,
- both subtrees are binary search trees themselves.

(Keys are assumed to be distinct in this chapter.)

![bst_subtrees show-in-dark](assets/bst_property_dark.svg#gh-light-mode-only)
![bst_subtrees show-in-light](assets/bst_property_light.svg#gh-dark-mode-only)

**Example.** The left tree is a BST; the right one is not (the property fails at node 6).

![bst_tree_example show-in-dark](assets/bst_valid_vs_invalid_dark.svg#gh-light-mode-only)
![bst_tree_example show-in-light](assets/bst_valid_vs_invalid_light.svg#gh-dark-mode-only)

All BST code is in [`binary_search_tree.py`](implementation/concepts/binary_search_tree.py). `insert` and `delete` **return the (possibly new) root**, so callers write `root = insert(root, key)`; inserting a key that is already present leaves the tree unchanged. Every operation comes in a _recursive_ form (O(h) stack) and an _iterative_ form (O(1) space) that behave identically.

```python
class BinarySearchTreeNode:
    __slots__ = ("data", "left", "right")

    def __init__(
        self,
        data: int,
        left: BinarySearchTreeNode | None = None,
        right: BinarySearchTreeNode | None = None,
    ) -> None:
        self.data = data
        self.left = left
        self.right = right
```

### Operations

| Kind      | Operations                                                                                            |
| --------- | ----------------------------------------------------------------------------------------------------- |
| Main      | find, find minimum, find maximum, insert, delete                                                      |
| Auxiliary | check whether a tree is a BST, k-th smallest element, predecessor / successor, range queries, sorting |

**Important notes**

- An InOrder traversal of a BST yields the keys in **sorted order**.
- Most BST algorithms have the shape _process left subtree → process the node → process right subtree_; only the middle step changes from problem to problem.
- A search skips one of the two subtrees at every node, which is why it is faster than in an unordered binary tree.
- Every basic operation follows a single root-to-leaf path, so it takes time proportional to the height `h`. For a balanced tree `h = O(log n)`; for a skew tree (for example after inserting already sorted keys) `h = n` and the BST degenerates into a linked list. That is the motivation for the balanced trees of Sections 6.12 and 6.13.

| Operation              | Balanced BST | Skew BST |
| ---------------------- | ------------ | -------- |
| find / insert / delete | O(log n)     | O(n)     |
| minimum / maximum      | O(log n)     | O(n)     |
| sorted traversal       | O(n)         | O(n)     |

### Finding an element

Start at the root and move left or right using the BST property. If the key equals the node's data, the node is found; if it is smaller continue in the left subtree, otherwise in the right subtree. If the key is absent the walk ends at a `None` link. Time O(h); space O(h) for the recursive version and O(1) for the iterative one.

```python
def find(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode | None:
    if root is None or root.data == data:
        return root
    return find(root.left, data) if data < root.data else find(root.right, data)


def find_iterative(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode | None:
    node = root
    while node is not None and node.data != data:
        node = node.left if data < node.data else node.right
    return node
```

### Finding the minimum element

The minimum is the **leftmost** node, the one without a left child (in the figure below it is 4).

![bst_linked show-in-dark](assets/bst_find_min_dark.svg#gh-light-mode-only)
![bst_linked show-in-light](assets/bst_find_min_light.svg#gh-dark-mode-only)

```python
def find_min(root: BinarySearchTreeNode | None) -> BinarySearchTreeNode | None:
    if root is None or root.left is None:
        return root
    return find_min(root.left)


def find_min_iterative(root: BinarySearchTreeNode | None) -> BinarySearchTreeNode | None:
    node = root
    while node is not None and node.left is not None:
        node = node.left
    return node
```

### Finding the maximum element

The maximum is the **rightmost** node, the one without a right child (in the figure below it is 16).

![bst_linked_2 show-in-dark](assets/bst_find_max_dark.svg#gh-light-mode-only)
![bst_linked_2 show-in-light](assets/bst_find_max_light.svg#gh-dark-mode-only)

```python
def find_max(root: BinarySearchTreeNode | None) -> BinarySearchTreeNode | None:
    if root is None or root.right is None:
        return root
    return find_max(root.right)


def find_max_iterative(root: BinarySearchTreeNode | None) -> BinarySearchTreeNode | None:
    node = root
    while node is not None and node.right is not None:
        node = node.right
    return node
```

### Where are the InOrder predecessor and successor?

Assume all keys are distinct and let `X` be a node.

- If `X` has two children, its predecessor is the **maximum of its left subtree** and its successor is the **minimum of its right subtree**.

  ![pred_succ show-in-dark](assets/bst_pred_succ_two_children_dark.svg#gh-light-mode-only)
  ![pred_succ show-in-light](assets/bst_pred_succ_two_children_light.svg#gh-dark-mode-only)

- If `X` has no left child, its predecessor is its **first ancestor reached by going right** (its first left ancestor); the successor is the mirror image.

  ![pred_chain show-in-dark](assets/bst_pred_no_left_child_dark.svg#gh-light-mode-only)
  ![pred_chain show-in-light](assets/bst_pred_no_left_child_light.svg#gh-dark-mode-only)

Both cases are covered by one walk from the root that remembers the last node where it turned right (for the predecessor) or left (for the successor); the key itself does not have to be present. O(h).

```python
def inorder_predecessor(root: BinarySearchTreeNode | None, data: int) -> int | None:
    best: int | None = None
    node = root
    while node is not None:
        if data <= node.data:
            node = node.left
        else:
            best = node.data
            node = node.right
    return best


def inorder_successor(root: BinarySearchTreeNode | None, data: int) -> int | None:
    best: int | None = None
    node = root
    while node is not None:
        if data >= node.data:
            node = node.right
        else:
            best = node.data
            node = node.left
    return best
```

### Inserting an element

![bst_insert show-in-dark](assets/bst_insert_dark.svg#gh-light-mode-only)
![bst_insert show-in-light](assets/bst_insert_light.svg#gh-dark-mode-only)

First find where the key belongs by following the same path as a search. If the key is already there, do nothing; otherwise attach the new node at the empty position where the search ended. In the figure the dotted node 5 is inserted: at key 4 the search must go right, there is no right subtree, so 5 becomes the right child of 4.

In the recursive version each call returns the (possibly new) subtree root to its parent, which re-attaches it; as a result the whole tree is updated. Time O(h); space O(h) for recursion, O(1) iteratively.

```python
def insert(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode:
    if root is None:
        return BinarySearchTreeNode(data)
    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)
    return root


def insert_iterative(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode:
    new_node = BinarySearchTreeNode(data)
    if root is None:
        return new_node
    node = root
    while True:
        if data < node.data:
            if node.left is None:
                node.left = new_node
                return root
            node = node.left
        elif data > node.data:
            if node.right is None:
                node.right = new_node
                return root
            node = node.right
        else:  # duplicate key
            return root
```

### Deleting an element

Deletion is the most delicate operation because the node to remove may have children. First find the node, then distinguish three cases:

- **Leaf:** return `None` to its parent, i.e. clear the corresponding child pointer. (Deleting 5 sets the pointer of its parent 2 to `None`.)

  ![bst_delete_1 show-in-dark](assets/bst_delete_leaf_dark.svg#gh-light-mode-only)
  ![bst_delete_1 show-in-light](assets/bst_delete_leaf_light.svg#gh-dark-mode-only)

- **One child:** send the child up to the parent. (Deleting 4 hands its left subtree to its parent 2.)

  ![bst_delete_2 show-in-dark](assets/bst_delete_one_child_dark.svg#gh-light-mode-only)
  ![bst_delete_2 show-in-light](assets/bst_delete_one_child_light.svg#gh-dark-mode-only)

- **Two children:** replace the node's key with the **largest key of its left subtree** (its InOrder predecessor) and delete that node instead. That node cannot have a right child, so its deletion is one of the easy cases. (Deleting 8 copies 7 into its place and then removes the old 7.)

  ![bst_delete_3 show-in-dark](assets/bst_delete_two_children_dark.svg#gh-light-mode-only)
  ![bst_delete_3 show-in-light](assets/bst_delete_two_children_light.svg#gh-dark-mode-only)

The **minimum of the right subtree** (the successor) works equally well. Using the predecessor every time can make the tree lopsided over many deletions; production code alternates between the two or uses a balanced tree. Time O(h); space O(h) for recursion, O(1) for the iterative version, which keeps track of the parent explicitly.

```python
def delete(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode | None:
    if root is None:
        return None
    if data < root.data:
        root.left = delete(root.left, data)
    elif data > root.data:
        root.right = delete(root.right, data)
    elif root.left is not None and root.right is not None:
        predecessor = find_max(root.left)
        root.data = predecessor.data
        root.left = delete(root.left, predecessor.data)
    else:  # leaf or one child
        return root.right if root.left is None else root.left
    return root


def delete_iterative(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode | None:
    parent: BinarySearchTreeNode | None = None
    node = root
    while node is not None and node.data != data:
        parent = node
        node = node.left if data < node.data else node.right
    if node is None:
        return root
    if node.left is not None and node.right is not None:
        predecessor_parent, predecessor = node, node.left
        while predecessor.right is not None:
            predecessor_parent, predecessor = predecessor, predecessor.right
        node.data = predecessor.data
        parent, node = predecessor_parent, predecessor  # now remove the predecessor node
    child = node.left if node.left is not None else node.right
    if parent is None:
        return child
    if parent.left is node:
        parent.left = child
    else:
        parent.right = child
    return root
```

### Binary Search Trees: Problems & Solutions

| Problem | Short name                   | File                                                                               |
| ------- | ---------------------------- | ---------------------------------------------------------------------------------- |
| 47      | LCA in a BST                 | [`p47_lca_bst.py`](implementation/problems/p47_lca_bst.py)                         |
| 48      | BST shortest path            | [`p48_bst_shortest_path.py`](implementation/problems/p48_bst_shortest_path.py)     |
| 49, 71  | Count BSTs                   | [`p49_count_bsts.py`](implementation/problems/p49_count_bsts.py)                   |
| 50–53   | Validate BST                 | [`p50_validate_bst.py`](implementation/problems/p50_validate_bst.py)               |
| 54, 55  | BST to circular DLL          | [`p54_bst_to_circular_dll.py`](implementation/problems/p54_bst_to_circular_dll.py) |
| 56      | Sorted DLL to balanced BST   | [`p56_dll_to_bst.py`](implementation/problems/p56_dll_to_bst.py)                   |
| 57      | Sorted array to balanced BST | [`p57_sorted_array_to_bst.py`](implementation/problems/p57_sorted_array_to_bst.py) |
| 58, 59  | Sorted list to balanced BST  | [`p58_sorted_list_to_bst.py`](implementation/problems/p58_sorted_list_to_bst.py)   |
| 60      | k-th smallest                | [`p60_kth_smallest.py`](implementation/problems/p60_kth_smallest.py)               |
| 61      | Floor and ceiling            | [`p61_floor_ceiling.py`](implementation/problems/p61_floor_ceiling.py)             |
| 62–64   | BST union and intersection   | [`p62_union_intersection.py`](implementation/problems/p62_union_intersection.py)   |
| 65–67   | Keys in a range              | [`p65_keys_in_range.py`](implementation/problems/p65_keys_in_range.py)             |
| 68      | Trim a BST (= Problem 87)    | [`p87_prune_bst.py`](implementation/problems/p87_prune_bst.py)                     |
| 69, 70  | Same elements                | [`p69_same_elements.py`](implementation/problems/p69_same_elements.py)             |
| 72      | Count keys greater than k    | [`p72_count_greater.py`](implementation/problems/p72_count_greater.py)             |

### 47. LCA in a BST

**Problem:** Find the lowest common ancestor (LCA) of two keys of a BST.
**File:** [`p47_lca_bst.py`](implementation/problems/p47_lca_bst.py)

![tree_lca show-in-dark](assets/p47_bst_lca_dark.svg#gh-light-mode-only)
![tree_lca show-in-light](assets/p47_bst_lca_light.svg#gh-dark-mode-only)

Walk down from the root. The first node whose key lies between the two keys ($\alpha \le \text{node.data} \le \beta$) is the LCA: if the node's key is greater than both, the LCA is in the left subtree; if it is smaller than both, in the right subtree. The order of the two keys does not matter. **O(h) time, O(1) space** (the walk is a loop; only a recursive formulation needs O(h) stack).

```python
def lca_bst(root: BinaryTreeNode | None, a: int, b: int) -> BinaryTreeNode | None:
    node = root
    while node is not None:
        if a < node.data and b < node.data:
            node = node.left
        elif a > node.data and b > node.data:
            node = node.right
        else:
            return node
    return None
```

---

### 48. BST Shortest Path

**Problem:** Return the shortest path between the nodes holding two keys of a BST, as a list of keys (the number of edges is `len(path) − 1`).
**File:** [`p48_bst_shortest_path.py`](implementation/problems/p48_bst_shortest_path.py)

In a tree the only simple path between two nodes goes **up to their LCA and then down**. Find the LCA as in Problem 47, then follow a plain BST search from the LCA to each key; reverse the first half and join. O(h) time and space; a missing key raises `ValueError`.

```python
def _path_down(start: BinaryTreeNode[int], key: int) -> list[int]:
    path: list[int] = []
    node: BinaryTreeNode[int] | None = start
    while node is not None:
        path.append(node.data)
        if key == node.data:
            return path
        node = node.left if key < node.data else node.right
    raise ValueError(f"key {key} is not in the tree")


def shortest_path(root: BinaryTreeNode[int] | None, a: int, b: int) -> list[int]:
    node = root
    while node is not None and not (a <= node.data <= b or b <= node.data <= a):
        node = node.left if max(a, b) < node.data else node.right
    if node is None:
        raise ValueError("a key is not in the tree")
    up = _path_down(node, a)
    down = _path_down(node, b)
    return up[::-1] + down[1:]
```

---

### 49. Count BSTs

**Problem:** How many structurally different BSTs store the keys $1 \dots n$? (Problem 71 asks exactly the same.)
**File:** [`p49_count_bsts.py`](implementation/problems/p49_count_bsts.py)

Each key can be the root. With key `i` at the root, keys $1 \dots i-1$ form the left subtree and $i+1 \dots n$ the right one:

$$C(n) = \sum_{i=1}^{n} C(i-1)\,C(n-i), \qquad C(0) = 1$$

These are the Catalan numbers again (1, 1, 2, 5, 14, 42, ...), the same as the number of binary tree _shapes_ (Problem 32): the keys of a BST are fully determined by its shape. The file also generates every tree, which verifies the count.

```python
def count_bsts(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    return comb(2 * n, n) // (n + 1)


def generate_bsts(lo: int, hi: int) -> Iterator[BinaryTreeNode[int] | None]:
    if lo > hi:
        yield None
        return
    for root_key in range(lo, hi + 1):
        for left in generate_bsts(lo, root_key - 1):
            for right in generate_bsts(root_key + 1, hi):
                yield BinaryTreeNode(root_key, left, right)
```

### 71. Count BSTs (Restated)

**Problem:** For the keys $1 \dots n$, how many structurally unique BSTs exist?

The strategy is the same as in Problem 49: let each value be the root and combine the counts of the left and right subtrees. See [`p49_count_bsts.py`](implementation/problems/p49_count_bsts.py).

---

### 50. Validate BST (Wrong Check)

**Problem:** Check whether a binary tree is a BST.
**File:** [`p50_validate_bst.py`](implementation/problems/p50_validate_bst.py) (also solves Problems 51, 52 and 53)

![bst_check show-in-dark](assets/p50_not_a_bst_dark.svg#gh-light-mode-only)
![bst_check show-in-light](assets/p50_not_a_bst_light.svg#gh-dark-mode-only)

A tempting program checks, for each node, only that its left child is smaller and its right child larger. **That is wrong**: it accepts the tree above, where a deeper node violates an ancestor. Checking the current node is not enough.

```python
def is_bst_local_check(root: BinaryTreeNode[int] | None) -> bool:
    if root is None:
        return True
    if root.left is not None and root.left.data >= root.data:
        return False
    if root.right is not None and root.right.data <= root.data:
        return False
    return is_bst_local_check(root.left) and is_bst_local_check(root.right)
```

### 51. Validate BST (Min/Max)

**Problem:** Find a correct algorithm for Problem 50.

For each node check that the **maximum of the left subtree** is smaller and the **minimum of the right subtree** is larger than the node's key. Correct, but each node re-scans its subtrees: **O(n²) time**, O(h) stack.

```python
def _minimum(node: BinaryTreeNode[int]) -> int:
    return min(
        [node.data]
        + ([_minimum(node.left)] if node.left else [])
        + ([_minimum(node.right)] if node.right else [])
    )


def _maximum(node: BinaryTreeNode[int]) -> int:
    return max(
        [node.data]
        + ([_maximum(node.left)] if node.left else [])
        + ([_maximum(node.right)] if node.right else [])
    )


def is_bst_min_max(root: BinaryTreeNode[int] | None) -> bool:
    if root is None:
        return True
    if root.left is not None and _maximum(root.left) >= root.data:
        return False
    if root.right is not None and _minimum(root.right) <= root.data:
        return False
    return is_bst_min_max(root.left) and is_bst_min_max(root.right)
```

### 52. Validate BST (Bounds)

**Problem:** Check a BST in O(n).

Pass an open interval `(low, high)` down the tree: the root is unbounded; going left makes the node's key the new upper bound, going right makes it the new lower bound. Every key must lie strictly inside its interval. **O(n) time**, O(h) stack.

```python
def is_bst_bounds(root: BinaryTreeNode[int] | None) -> bool:
    def check(node: BinaryTreeNode[int] | None, low: int | None, high: int | None) -> bool:
        if node is None:
            return True
        if (low is not None and node.data <= low) or (high is not None and node.data >= high):
            return False
        return check(node.left, low, node.data) and check(node.right, node.data, high)

    return check(root, None, None)
```

### 53. Validate BST (InOrder)

**Problem:** Is there another O(n) method?

An InOrder traversal of a BST is strictly increasing, so keep the previously visited key and compare. Using `None` for "no previous key" avoids initialising with a sentinel such as `INT_MIN`, which would reject a tree that legitimately contains that value. O(n) time, O(h) stack.

```python
def is_bst_inorder(root: BinaryTreeNode[int] | None) -> bool:
    stack: list[BinaryTreeNode[int]] = []
    previous: int | None = None
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if previous is not None and node.data <= previous:
            return False
        previous = node.data
        node = node.right
    return True
```

---

### 54. BST to Circular DLL

**Problem:** Rearrange the pointers of a BST _in place_ so that its nodes form a sorted circular doubly linked list (`left` = previous, `right` = next; the smallest node's `left` points to the largest). Return the smallest node.
**File:** [`p54_bst_to_circular_dll.py`](implementation/problems/p54_bst_to_circular_dll.py) (also solves Problem 55)

Convert the nodes in InOrder order, linking each node to the one visited before it, and close the ring at the end. The traversal is iterative; `right` is read _before_ it is overwritten with the "next" link. O(n) time, O(h) stack.

```python
def bst_to_circular_dll(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    head: BinaryTreeNode[T] | None = None
    tail: BinaryTreeNode[T] | None = None
    stack: list[BinaryTreeNode[T]] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        following = node.right  # read before the pointer is reused as "next"
        if tail is None:
            head = node
        else:
            tail.right = node
            node.left = tail
        tail = node
        node = following
    if head is not None and tail is not None:
        tail.right = head
        head.left = tail
    return head
```

### 55. BST to Circular DLL (Divide and Conquer)

**Problem:** Is there another way?

Convert the left and right subtrees into circular lists recursively, turn the root into a one-node circular list, and **splice** the three lists together. Joining two circular lists is O(1) because the tail is the head's `left` pointer. O(n) time, O(h) stack.

```python
def bst_to_circular_dll_divide_conquer(
    root: BinaryTreeNode[T] | None,
) -> BinaryTreeNode[T] | None:
    def join(first: BinaryTreeNode[T] | None, second: BinaryTreeNode[T] | None):
        if first is None:
            return second
        if second is None:
            return first
        first_tail, second_tail = first.left, second.left
        first_tail.right = second
        second.left = first_tail
        second_tail.right = first
        first.left = second_tail
        return first

    if root is None:
        return None
    left_list = bst_to_circular_dll_divide_conquer(root.left)
    right_list = bst_to_circular_dll_divide_conquer(root.right)
    root.left = root.right = root  # a one-node circular list
    return join(join(left_list, root), right_list)
```

---

### 56. Sorted DLL to Balanced BST

**Problem:** Convert a sorted doubly linked list into a height-balanced BST, reusing the nodes (`prev` becomes left, `next` becomes right).
**File:** [`p56_dll_to_bst.py`](implementation/problems/p56_dll_to_bst.py)

Find the middle node with a slow and a fast pointer; it becomes the root, the part before it the left subtree and the part after it the right subtree. Finding a middle costs O(n) per level: $T(n) = 2T(n/2) + O(n) = O(n \log n)$.

```python
@dataclass(eq=False, slots=True)
class DNode:
    data: int
    prev: DNode | None = None
    next: DNode | None = None


def dll_to_bst(head: DNode | None) -> DNode | None:
    if head is None:
        return None
    slow = fast = head
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next
    before, after = slow.prev, slow.next
    left_head = head if slow is not head else None
    if before is not None:
        before.next = None  # cut the left part off
    if after is not None:
        after.prev = None  # cut the right part off
    slow.prev = dll_to_bst(left_head)
    slow.next = dll_to_bst(after)
    return slow
```

---

### 57. Sorted Array to Balanced BST

**Problem:** Build a height-balanced BST from a strictly ascending array.
**File:** [`p57_sorted_array_to_bst.py`](implementation/problems/p57_sorted_array_to_bst.py)

Divide and conquer: the middle element is the root; the left half becomes the left subtree and the right half the right subtree, so subtree heights differ by at most one. O(n) time, O(log n) stack. A non-ascending array raises `ValueError`.

```python
class BinarySearchTreeNode:
    __slots__ = ("data", "left", "right")

    def __init__(self, data: int) -> None:
        self.data = data
        self.left: BinarySearchTreeNode | None = None
        self.right: BinarySearchTreeNode | None = None


def _build(values: Sequence[int], left: int, right: int) -> BinarySearchTreeNode | None:
    if left > right:
        return None
    middle = (left + right) // 2
    node = BinarySearchTreeNode(values[middle])
    node.left = _build(values, left, middle - 1)
    node.right = _build(values, middle + 1, right)
    return node


def sorted_array_to_bst(values: Sequence[int]) -> BinarySearchTreeNode | None:
    if any(values[i] >= values[i + 1] for i in range(len(values) - 1)):
        raise ValueError("values must be in strictly ascending order")
    return _build(values, 0, len(values) - 1)
```

---

### 58. Sorted List to Balanced BST

**Problem:** Convert a singly linked list sorted in ascending order into a height-balanced BST.
**File:** [`p58_sorted_list_to_bst.py`](implementation/problems/p58_sorted_list_to_bst.py) (also solves Problem 59)

The naive way applies Problem 56 directly: in every recursive call walk half of the segment to find the middle. Each level of the recursion costs O(n) and there are $\log n$ levels, so the time is **O(n log n)**.

```python
@dataclass(eq=False, slots=True)
class ListNode:
    data: int
    next: ListNode | None = None


@dataclass(eq=False, slots=True)
class TreeNode:
    data: int
    left: TreeNode | None = None
    right: TreeNode | None = None


def sorted_list_to_bst_naive(head: ListNode | None) -> TreeNode | None:
    def build(start: ListNode | None, end: ListNode | None) -> TreeNode | None:
        if start is end:
            return None
        slow, fast = start, start
        while fast is not end and fast.next is not end:
            slow = slow.next
            fast = fast.next.next
        node = TreeNode(slow.data)
        node.left = build(start, slow)
        node.right = build(slow.next, end)
        return node

    return build(head, None)
```

### 59. Sorted List to Balanced BST (Bottom-Up)

**Problem:** Can the complexity be improved?

_Hint:_ insert the nodes in list order, so the middle never has to be searched for. Build the tree **bottom-up** in InOrder order: count the list length once, then `build(count)` creates the left subtree from the first `count // 2` nodes, consumes the _next list node_ as the root, and builds the right subtree from the rest. The list is traversed exactly once: **O(n) time**, O(log n) stack. (If you get stuck with a top-down approach, bottom-up is worth a try, though top-down is usually easier to verify.)

```python
def sorted_list_to_bst(head: ListNode | None) -> TreeNode | None:
    length = 0
    node = head
    while node is not None:
        length += 1
        node = node.next

    current = head

    def build(count: int) -> TreeNode | None:
        nonlocal current
        if count <= 0:
            return None
        left = build(count // 2)
        root = TreeNode(current.data)
        current = current.next
        root.left = left
        root.right = build(count - count // 2 - 1)
        return root

    return build(length)
```

---

### 60. k-th Smallest

**Problem:** Find the k-th smallest element of a BST (`k = 1` is the minimum).
**File:** [`p60_kth_smallest.py`](implementation/problems/p60_kth_smallest.py)

An InOrder traversal yields the keys in sorted order, so count the visited nodes and stop at the k-th. O(h + k) time, O(h) stack; `k` outside `1..n` raises `ValueError`. (If every node also stores its subtree size, the answer can be found in O(h) by comparing `k` with the size of the left subtree; see [`augmented_tree.py`](implementation/concepts/augmented_tree.py) in Section 6.14.)

```python
def kth_smallest(root: BinaryTreeNode[int] | None, k: int) -> int:
    stack: list[BinaryTreeNode[int]] = []
    node = root
    remaining = k
    while (stack or node is not None) and remaining > 0:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        remaining -= 1
        if remaining == 0:
            return node.data
        node = node.right
    raise ValueError("k is out of range")


def kth_smallest_recursive(root: BinaryTreeNode[int] | None, k: int) -> int:
    seen = 0
    answer: int | None = None

    def visit(node: BinaryTreeNode[int] | None) -> None:
        nonlocal seen, answer
        if node is None or answer is not None:
            return
        visit(node.left)
        seen += 1
        if seen == k and answer is None:
            answer = node.data
            return
        visit(node.right)

    visit(root)
    if answer is None:
        raise ValueError("k is out of range")
    return answer
```

---

### 61. Floor and Ceiling

**Problem:** The _floor_ of `x` is the largest key $\le x$, the _ceiling_ the smallest key $\ge x$. For the keys $\{1, 2, 8, 10, 12, 19\}$:

| x   | floor | ceiling |
| --- | ----- | ------- |
| 0   | none  | 1       |
| 1   | 1     | 1       |
| 5   | 2     | 8       |
| 20  | 19    | none    |

**File:** [`p61_floor_ceiling.py`](implementation/problems/p61_floor_ceiling.py)

_Walk down once._ For the floor: if the node's key equals `x` it is the answer; if it is larger go left; if it is smaller remember it as the best candidate so far and go right. The ceiling is the mirror image. **O(h) time, O(1) space**.

_InOrder alternative:_ traverse in sorted order and return the last key that does not exceed `x`; simple but O(n).

```python
def floor(root: BinaryTreeNode[int] | None, x: int) -> int | None:
    best: int | None = None
    node = root
    while node is not None:
        if node.data == x:
            return x
        if node.data < x:
            best = node.data
            node = node.right
        else:
            node = node.left
    return best


def ceiling(root: BinaryTreeNode[int] | None, x: int) -> int | None:
    best: int | None = None
    node = root
    while node is not None:
        if node.data == x:
            return x
        if node.data > x:
            best = node.data
            node = node.left
        else:
            node = node.right
    return best


def floor_inorder(root: BinaryTreeNode[int] | None, x: int) -> int | None:
    previous: int | None = None
    stack: list[BinaryTreeNode[int]] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if node.data > x:
            return previous
        previous = node.data
        node = node.right
    return previous
```

---

### 62. BST Union and Intersection

**Problem:** Given two BSTs with `m` and `n` keys, compute the union and the intersection of their key sets in sorted order.
**File:** [`p62_union_intersection.py`](implementation/problems/p62_union_intersection.py) (also solves Problems 63 and 64)

**With parent pointers** (Problem 62). The InOrder successor of any node can be found without a stack, so the problem is the merge step of merge sort: advance whichever tree has the smaller current key (and both when the keys are equal). **O(m + n) time, O(1) space.**

```python
@dataclass(eq=False, slots=True)
class BSTNode:
    data: int
    left: BSTNode | None = None
    right: BSTNode | None = None
    parent: BSTNode | None = None


def _leftmost(node: BSTNode) -> BSTNode:
    while node.left is not None:
        node = node.left
    return node


def _successor(node: BSTNode) -> BSTNode | None:
    if node.right is not None:
        return _leftmost(node.right)
    while node.parent is not None and node is node.parent.right:
        node = node.parent
    return node.parent


def _keys_with_parents(root: BSTNode | None) -> Iterator[int]:
    node = _leftmost(root) if root is not None else None
    while node is not None:
        yield node.data
        node = _successor(node)


def _merge(
    first: Iterator[int] | list[int], second: Iterator[int] | list[int], keep_union: bool
) -> list[int]:
    a, b = iter(first), iter(second)
    x, y = next(a, None), next(b, None)
    result: list[int] = []
    while x is not None or y is not None:
        if y is None or (x is not None and x < y):
            if keep_union:
                result.append(x)
            x = next(a, None)
        elif x is None or y < x:
            if keep_union:
                result.append(y)
            y = next(b, None)
        else:  # equal keys belong to both sets
            result.append(x)
            x, y = next(a, None), next(b, None)
    return result


def union_with_parents(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    return _merge(_keys_with_parents(first), _keys_with_parents(second), keep_union=True)


def intersection_with_parents(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    return _merge(_keys_with_parents(first), _keys_with_parents(second), keep_union=False)
```

### 63. Union and Intersection (No Parent Pointers)

**Problem:** What if parent pointers are not available?

Flatten each BST into a sorted list with an iterative InOrder traversal (O(m + n)), then merge the lists with the same routine. To obtain a _tree_ again, build a balanced BST from the merged list (Problem 57) in O(m + n). Total O(m + n) time and space.

```python
def _keys_with_stack(root: BSTNode | None) -> list[int]:
    keys: list[int] = []
    stack: list[BSTNode] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        keys.append(node.data)
        node = node.right
    return keys


def union_via_lists(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    return _merge(_keys_with_stack(first), _keys_with_stack(second), keep_union=True)


def intersection_via_lists(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    return _merge(_keys_with_stack(first), _keys_with_stack(second), keep_union=False)


def balanced_bst_from_sorted(keys: list[int]) -> BSTNode | None:
    def build(low: int, high: int, parent: BSTNode | None) -> BSTNode | None:
        if low > high:
            return None
        middle = (low + high) // 2
        node = BSTNode(keys[middle], parent=parent)
        node.left = build(low, middle - 1, node)
        node.right = build(middle + 1, high, node)
        return node

    return build(0, len(keys) - 1, None)
```

### 64. Union and Intersection (Hash Table)

**Problem:** Is there an alternative?

Traverse one BST InOrder and store its keys in a hash set, then traverse the other and compare with the set. The intersection is O(m + n) time and O(min(m, n)) extra space and comes out sorted (it follows the InOrder of one tree); the union has to be sorted afterwards, so it costs O((m + n) log(m + n)).

```python
def intersection_hash(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    seen = set(_keys_with_stack(first))
    return [key for key in _keys_with_stack(second) if key in seen]


def union_hash(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    return sorted(set(_keys_with_stack(first)) | set(_keys_with_stack(second)))
```

---

### 65. Keys in a Range

**Problem:** Given a BST and numbers $K_1 \le K_2$, print all keys $k$ with $K_1 \le k \le K_2$.
**File:** [`p65_keys_in_range.py`](implementation/problems/p65_keys_in_range.py) (also solves Problems 66 and 67)

An InOrder traversal that **skips subtrees that cannot contain a key of the range**: visit the left subtree only if $K_1 < \text{node.key}$ and the right subtree only if $\text{node.key} < K_2$. The output is sorted. O(h + r) time for `r` reported keys, O(h) stack.

```python
def keys_in_range(root: BinaryTreeNode[int] | None, k1: int, k2: int) -> Iterator[int]:
    if root is None:
        return
    if k1 < root.data:
        yield from keys_in_range(root.left, k1, k2)
    if k1 <= root.data <= k2:
        yield root.data
    if root.data < k2:
        yield from keys_in_range(root.right, k1, k2)
```

### 66. Keys in a Range (Level Order)

**Problem:** Is there an alternative?

Level order traversal; while adding children to the queue, check the range (add the left child only if $K_1 < \text{node.key}$, the right child only if $\text{node.key} < K_2$). The keys are reported in level order, not sorted. O(n) worst case, O(w) space.

```python
def keys_in_range_level_order(root: BinaryTreeNode[int] | None, k1: int, k2: int) -> list[int]:
    found: list[int] = []
    queue: deque[BinaryTreeNode[int]] = deque([root] if root is not None else [])
    while queue:
        node = queue.popleft()
        if k1 <= node.data <= k2:
            found.append(node.data)
        if node.left is not None and k1 < node.data:
            queue.append(node.left)
        if node.right is not None and node.data < k2:
            queue.append(node.right)
    return found
```

### 67. Keys in a Range (Successor)

**Problem:** Can we still think of another way?

Locate $K_1$ with a normal search (recording the path on a stack), then repeatedly take the **InOrder successor** until a key exceeds $K_2$ (see the successor routine of Problem 46). Sorted output, O(h + r) time, O(h) space.

```python
def keys_in_range_successor(root: BinaryTreeNode[int] | None, k1: int, k2: int) -> Iterator[int]:
    stack: list[BinaryTreeNode[int]] = []  # nodes still to be visited after the current subtree
    node = root
    while node is not None:  # find the first key >= k1
        if node.data >= k1:
            stack.append(node)
            node = node.left
        else:
            node = node.right
    while stack:
        node = stack.pop()
        if node.data > k2:
            return
        yield node.data
        node = node.right
        while node is not None:
            stack.append(node)
            node = node.left
```

---

### 68. Trim a BST

**Problem:** Given a BST and two numbers `A` and `B`, trim the tree so that all keys of the new tree lie between `A` and `B`.

This returns a _modified tree_, not a list of keys, so it is **not** the same as Problem 65; it is exactly Problem 87 (prune a BST to a range). See [`p87_prune_bst.py`](implementation/problems/p87_prune_bst.py).

---

### 69. Same Elements

**Problem:** Check whether two BSTs contain the same set of keys, in any shape. For example, the BSTs built from `10 5 20 15 30` and `10 20 15 30 5` hold the same keys, so the answer is _true_; for `10 5 20 15 30` and `10 15 30 20 6` it is _false_.
**File:** [`p69_same_elements.py`](implementation/problems/p69_same_elements.py) (also solves Problem 70)

> **Correction.** The original example claimed `10 5 20 15 30` and `10 15 30 20 5` give _false_, but both contain exactly the keys {5, 10, 15, 20, 30}, so the answer is true; the second dataset above now contains a 6 instead of the 5.

Traverse the first tree InOrder and store its keys in a hash set; then traverse the second tree and remove each key from the set, failing if a key is missing. The trees agree if the set is empty at the end (this catches extra keys in the first tree). O(m + n) time, O(m) space.

```python
def _in_order(root: BinaryTreeNode[int] | None) -> Iterator[int]:
    stack: list[BinaryTreeNode[int]] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        yield node.data
        node = node.right


def same_elements_hash(
    first: BinaryTreeNode[int] | None, second: BinaryTreeNode[int] | None
) -> bool:
    remaining = set(_in_order(first))
    for key in _in_order(second):
        if key not in remaining:
            return False
        remaining.discard(key)
    return not remaining
```

### 70. Same Elements (Parallel InOrder)

**Problem:** Can the time or space be reduced?

Run an InOrder traversal of **both** trees in lock step. Both produce their keys sorted, so the two sequences must match element by element, and the walk stops at the first difference. O(m + n) time, but only **O(h₁ + h₂) space** for the two traversal stacks (the original claim of O(1) ignored these stacks).

```python
def same_elements_parallel(
    first: BinaryTreeNode[int] | None, second: BinaryTreeNode[int] | None
) -> bool:
    missing = object()
    pairs = zip_longest(_in_order(first), _in_order(second), fillvalue=missing)
    return all(x == y for x, y in pairs)
```

---

### 72. Count Keys Greater Than k

**Problem:** Every node `r` of a BST has an extra field `r.size`, the number of keys in the subtree rooted at `r` (including `r`). Give an O(h) algorithm `count_greater(r, k)` that counts the keys strictly greater than `k`.
**File:** [`p72_count_greater.py`](implementation/problems/p72_count_greater.py)

Walk down from the root. At a node with key $> k$, the node _and its whole right subtree_ are greater: add `1 + size(right)` and continue in the left subtree. At a node with key $\le k$, neither the node nor its left subtree counts, so continue in the right subtree. Treating `==` like `<` also makes the loop correct when duplicate keys are stored. O(h) time: O(log n) on average, O(n) for a skew tree.

```python
@dataclass(eq=False, slots=True)
class SizedNode:
    data: int
    size: int = 1
    left: SizedNode | None = None
    right: SizedNode | None = None


def count_greater(root: SizedNode | None, k: int) -> int:
    count = 0
    node = root
    while node is not None:
        if node.data > k:
            count += 1 + _size(node.right)
            node = node.left
        else:  # node.data <= k: the node and its left subtree are not greater
            node = node.right
    return count
```

---

## 6.12 Balanced Binary Search Trees

The trees so far have O(n) worst-case operations because they can become skew. A _balanced_ tree restricts the heights so that the worst case drops to O(log n).

In general, height-balanced trees are written **HB(k)**, where `k` is the largest allowed difference between the heights of the left and the right subtree of any node; `k` is called the **balance factor**.

### Full balanced binary search trees: HB(0)

For `k = 0` the two subtree heights must be _equal_ at every node, so the tree is a **full (perfect) binary tree**: it can only have $2^{h+1} - 1$ nodes. This is too rigid for general use, since no HB(0) tree exists for most values of `n`, but it is a useful reference shape. Problems 73 and 74 build one.

![balanced_bst show-in-dark](assets/hb0_perfect_bst_dark.svg#gh-light-mode-only)
![balanced_bst show-in-light](assets/hb0_perfect_bst_light.svg#gh-dark-mode-only)

---

## 6.13 AVL Trees

For `k = 1` we obtain the **AVL tree** (Adelson-Velskii and Landis, 1962), the first self-balancing BST. It relaxes HB(0) just enough to exist for every `n`.

### Properties of AVL trees

A binary tree is an AVL tree if

- it is a **binary search tree**, and
- for **every** node `X` the heights of the left and the right subtree of `X` differ by **at most 1**.

Rebalancing after an insertion or deletion uses four kinds of rotations: Left-Left (LL), Right-Right (RR), Left-Right (LR) and Right-Left (RL).

![avl_tree show-in-dark](assets/avl_vs_non_avl_dark.svg#gh-light-mode-only)
![avl_tree show-in-light](assets/avl_vs_non_avl_light.svg#gh-dark-mode-only)

Of the two search trees above, the left one is **not** an AVL tree and the right one is.

### Minimum and maximum number of nodes of an AVL tree

Let `N(h)` be the number of nodes of an AVL tree of height `h`.

**Minimum.** To use as few nodes as possible, give one subtree height `h − 1` and the other height `h − 2` (both minimal):

$$N(h) = N(h-1) + N(h-2) + 1, \qquad N(0) = 1,\; N(1) = 2$$

- $N(h-1)$ and $N(h-2)$ are the minimal sizes of the two subtrees, and
- the extra `1` is the root.

The sizes for $h = 0, 1, 2, \dots$ are 1, 2, 4, 7, 12, 20, 33, ... The recurrence is the Fibonacci recurrence shifted by one, and solving it gives

$$N(h) = F_{h+3} - 1 \approx \frac{\varphi^{\,h+3}}{\sqrt 5}, \qquad \varphi = \frac{1+\sqrt 5}{2} \approx 1.618$$

so $N(h) = \Theta(\varphi^{h})$ and, solving for the height, $h \lesssim 1.44 \log_2 n = O(\log n)$.

**Maximum.** To use as many nodes as possible, make both subtrees as large as possible (height `h − 1`):

$$N(h) = 2N(h-1) + 1 \implies N(h) = 2^{h+1} - 1$$

This is the full binary tree, and $h = \log_2(n+1) - 1 = O(\log n)$.

**Both cases give the same conclusion: the AVL property keeps the height of an AVL tree with `n` nodes within $\log_2 (n+1) - 1 \le h \le 1.44 \log_2 n$, i.e. $O(\log n)$.**

![height_recurrence show-in-dark](assets/avl_height_recurrence_dark.svg#gh-light-mode-only)
![height_recurrence show-in-light](assets/avl_height_recurrence_light.svg#gh-dark-mode-only)

### AVL tree declaration

An AVL tree is a BST, so its declaration is that of a BST. To make the operations cheap each node also stores its **height**. All code of this section is in [`avl_tree.py`](implementation/concepts/avl_tree.py). A leaf has height 0 and an empty subtree has height −1.

```python
class AVLTreeNode:
    __slots__ = ("data", "height", "left", "right")

    def __init__(
        self,
        data: int,
        left: AVLTreeNode | None = None,
        right: AVLTreeNode | None = None,
    ) -> None:
        self.data = data
        self.left = left
        self.right = right
        self.height = max(node_height(left), node_height(right)) + 1
```

### Finding the height and the balance factor

Because heights are stored, both are O(1):

```python
def node_height(node: AVLTreeNode | None) -> int:
    return node.height if node is not None else -1


def balance_factor(node: AVLTreeNode | None) -> int:
    if node is None:
        return 0
    return node_height(node.left) - node_height(node.right)
```

### Rotations

When an insertion or deletion changes the tree, the AVL property may be lost. Adding or removing one node changes the height of a subtree by at most 1, so if the property fails at a node `X`, the heights of `left(X)` and `right(X)` differ by exactly **2**. **Rotations** restore it; they are local pointer changes of O(1) cost that keep the InOrder order of the keys (so the tree stays a BST).

**Observation.** After an insertion only the nodes on the path from the insertion point to the root can change their balance. Walk up that path and look for the **first** unbalanced node. Fixing that node restores the original height of its subtree, so every node above it is automatically balanced again: _one rebalancing step is enough after an insertion_.

### Types of violations

Let `X` be the node that has to be rebalanced. Since a node has two children and the imbalance is 2, the violation is caused by an insertion into one of four places:

| Case | Insertion into the ...                  | Name | Fix             |
| ---- | --------------------------------------- | ---- | --------------- |
| 1    | left subtree of the left child of `X`   | LL   | single rotation |
| 2    | right subtree of the left child of `X`  | LR   | double rotation |
| 3    | left subtree of the right child of `X`  | RL   | double rotation |
| 4    | right subtree of the right child of `X` | RR   | single rotation |

Cases 1 and 4 are mirror images of each other, and so are cases 2 and 3.

### Single rotations

**Left-Left (LL) rotation [Case 1].** Node `X` violates the AVL property. The rotation need not happen at the root of the whole tree: start at the inserted node and travel up, updating heights, until an unbalanced node is found.

![single_rotation_example show-in-dark](assets/avl_ll_rotation_dark.svg#gh-light-mode-only)
![single_rotation_example show-in-light](assets/avl_ll_rotation_light.svg#gh-dark-mode-only)

In the figure, after inserting 7 into the AVL tree on the left, node 9 becomes unbalanced. A single LL rotation at 9 (rotating it with its left child) produces the tree on the right. O(1) time and space.

```python
def _update_height(node: AVLTreeNode) -> None:
    node.height = max(node_height(node.left), node_height(node.right)) + 1


def rotate_with_left_child(x: AVLTreeNode) -> AVLTreeNode:
    w = x.left
    if w is None:
        raise ValueError("node has no left child")
    x.left = w.right
    w.right = x
    _update_height(x)
    _update_height(w)
    return w
```

**Right-Right (RR) rotation [Case 4].** The mirror image: the right subtree of the right child is too tall.

![left_rotation show-in-dark](assets/avl_rr_rotation_dark.svg#gh-light-mode-only)
![left_rotation show-in-light](assets/avl_rr_rotation_light.svg#gh-dark-mode-only)

In the next figure, after inserting 29 into the AVL tree on the left, node 15 becomes unbalanced. A single RR rotation at 15 gives the tree on the right. O(1) time and space.

![bst_left_rotation_example show-in-dark](assets/avl_rr_rotation_example_dark.svg#gh-light-mode-only)
![bst_left_rotation_example show-in-light](assets/avl_rr_rotation_example_light.svg#gh-dark-mode-only)

```python
def rotate_with_right_child(w: AVLTreeNode) -> AVLTreeNode:
    x = w.right
    if x is None:
        raise ValueError("node has no right child")
    w.right = x.left
    x.left = w
    _update_height(w)
    _update_height(x)
    return x
```

### Double rotations

**Left-Right (LR) rotation [Case 2].** In cases 2 and 3 a single rotation does _not_ help: the tall grandchild is on the "inside". Two rotations are needed: first rotate the left child with _its_ right child, which turns the problem into an LL case, then rotate `X` with its left child.

![double_rotation_1 show-in-dark](assets/avl_lr_rotation_dark.svg#gh-light-mode-only)
![double_rotation_1 show-in-light](assets/avl_lr_rotation_light.svg#gh-dark-mode-only)

Example: inserting 7 creates a case-2 violation at 8. The picture shows the tree after the insertion (left), after the first rotation (middle) and after the second rotation (right).

![avl_rebalance show-in-dark](assets/avl_lr_rotation_example_dark.svg#gh-light-mode-only)
![avl_rebalance show-in-light](assets/avl_lr_rotation_example_light.svg#gh-dark-mode-only)

```python
def double_rotate_with_left_child(x: AVLTreeNode) -> AVLTreeNode:
    if x.left is None:
        raise ValueError("node has no left child")
    x.left = rotate_with_right_child(x.left)
    return rotate_with_left_child(x)
```

**Right-Left (RL) rotation [Case 3].** The mirror image: first rotate the right child with its left child, then rotate `X` with its right child.

![double_rotation_2 show-in-dark](assets/avl_rl_rotation_dark.svg#gh-light-mode-only)
![double_rotation_2 show-in-light](assets/avl_rl_rotation_light.svg#gh-dark-mode-only)

Example: inserting 5 creates a case-3 violation at 4 (the original text said 6, but 6 is already in the tree in the figure; the new node is 5). Left: after the insertion, middle: after the first rotation, right: after the second.

![avl_rebalance_2 show-in-dark](assets/avl_rl_rotation_example_dark.svg#gh-light-mode-only)
![avl_rebalance_2 show-in-light](assets/avl_rl_rotation_example_light.svg#gh-dark-mode-only)

```python
def double_rotate_with_right_child(w: AVLTreeNode) -> AVLTreeNode:
    if w.right is None:
        raise ValueError("node has no right child")
    w.right = rotate_with_left_child(w.right)
    return rotate_with_right_child(w)
```

### Insertion into an AVL tree

Insert as into an ordinary BST. On the way back up, every node recomputes its height and checks its balance factor; an unbalanced node chooses the rotation from the table of violations:

| Balance factor of `X`   | Balance factor of the taller child | Rotation          |
| ----------------------- | ---------------------------------- | ----------------- |
| `> 1` (left too tall)   | `>= 0` (left-heavy or even)        | LL: single, right |
| `> 1`                   | `< 0` (right-heavy)                | LR: double        |
| `< -1` (right too tall) | `<= 0`                             | RR: single, left  |
| `< -1`                  | `> 0`                              | RL: double        |

Insertion costs O(log n) time (one path down and back up) and O(log n) stack, and needs at most **one** single or double rotation. (Deletion may need a rotation at every level on the way up, O(log n) rotations in total.) Sorted input, which wrecks a plain BST, produces a perfectly balanced tree here.

```python
def _rebalance(node: AVLTreeNode) -> AVLTreeNode:
    _update_height(node)
    balance = balance_factor(node)
    if balance > 1:  # left side too tall
        if balance_factor(node.left) < 0:  # Left-Right case
            return double_rotate_with_left_child(node)
        return rotate_with_left_child(node)  # Left-Left case
    if balance < -1:  # right side too tall
        if balance_factor(node.right) > 0:  # Right-Left case
            return double_rotate_with_right_child(node)
        return rotate_with_right_child(node)  # Right-Right case
    return node


def insert(root: AVLTreeNode | None, data: int) -> AVLTreeNode:
    if root is None:
        return AVLTreeNode(data)
    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)
    else:
        return root
    return _rebalance(root)
```

### AVL Trees: Problems & Solutions

| Problem | Short name                       | File                                                                                         |
| ------- | -------------------------------- | -------------------------------------------------------------------------------------------- |
| 73, 74  | Build HB(0)                      | [`p73_build_hb0.py`](implementation/problems/p73_build_hb0.py)                               |
| 75, 78  | Minimal AVL trees                | [`p75_minimal_avl.py`](implementation/problems/p75_minimal_avl.py)                           |
| 76      | Count minimal AVL shapes         | [`p76_min_avl_shapes.py`](implementation/problems/p76_min_avl_shapes.py)                     |
| 77      | Is it an AVL tree?               | [`p77_is_avl.py`](implementation/problems/p77_is_avl.py)                                     |
| 79      | Count nodes in a range           | [`p79_count_in_range.py`](implementation/problems/p79_count_in_range.py)                     |
| 80, 81  | Replace with inorder predecessor | [`p80_replace_with_predecessor.py`](implementation/problems/p80_replace_with_predecessor.py) |
| 82, 83  | Closest value                    | [`p82_closest_value.py`](implementation/problems/p82_closest_value.py)                       |
| 84      | Running median                   | [`p84_running_median.py`](implementation/problems/p84_running_median.py)                     |
| 85      | Remove half nodes                | [`p85_remove_half_nodes.py`](implementation/problems/p85_remove_half_nodes.py)               |
| 86      | Remove leaves                    | [`p86_remove_leaves.py`](implementation/problems/p86_remove_leaves.py)                       |
| 87      | Prune a BST                      | [`p87_prune_bst.py`](implementation/problems/p87_prune_bst.py)                               |
| 88, 89  | Connect same-level nodes         | [`p34_next_sibling.py`](implementation/problems/p34_next_sibling.py) (same task as 34, 35)   |
| 90, 91  | Balanced vs. complete tree       | (reasoning questions, no code)                                                               |
| 92      | Max path sum                     | [`p92_max_path_sum.py`](implementation/problems/p92_max_path_sum.py)                         |
| 93      | What does it compute?            | [`p93_what_does_it_compute.py`](implementation/problems/p93_what_does_it_compute.py)         |

### 73. Build HB(0)

**Problem:** Given a height `h`, generate the HB(0) tree.
**File:** [`p73_build_hb0.py`](implementation/problems/p73_build_hb0.py) (also solves Problem 74)

HB(0) is simply a **full (perfect) binary tree**. With the height of a single node being 0 it has $2^{h+1} - 1$ nodes, which can be numbered $1 \dots 2^{h+1} - 1$ so that the tree is a valid BST. Recurse on the height and number the nodes with a counter that is incremented _between_ the left and the right subtree (InOrder numbering). O(n) time, O(log n) stack (the height of the tree).

```python
def build_hb0(height: int) -> BinaryTreeNode[int] | None:
    counter = 0

    def build(h: int) -> BinaryTreeNode[int] | None:
        nonlocal counter
        if h < 0:
            return None
        left = build(h - 1)
        counter += 1
        return BinaryTreeNode(counter, left, build(h - 1))

    return build(height)
```

### 74. Build HB(0) (Range)

**Problem:** Is there an alternative?

Use the _merge sort_ idea: recurse on a key **range** instead of a height. The middle key of $[low, high]$ is the root and the two halves are the subtrees, so no global counter is needed. The initial call covers $1 \dots 2^{h+1} - 1$, written `(1 << (h + 1)) - 1` (the original text wrote `1 << h`, which is one bit short). O(n) time, O(log n) stack.

```python
def build_hb0_range(height: int) -> BinaryTreeNode[int] | None:
    def build(low: int, high: int) -> BinaryTreeNode[int] | None:
        if low > high:
            return None
        middle = (low + high) // 2
        return BinaryTreeNode(middle, build(low, middle - 1), build(middle + 1, high))

    return build(1, (1 << (height + 1)) - 1) if height >= 0 else None
```

---

### 75. Minimal AVL Trees

**Problem:** Construct minimal AVL trees (fewest nodes) of height 0, 1, 2, 3, 4 and 5. How many nodes does a minimal AVL tree of height 6 have?
**File:** [`p75_minimal_avl.py`](implementation/problems/p75_minimal_avl.py) (also solves Problem 78)

Let $N(h)$ be the number of nodes of a minimal AVL tree of height `h`. It has a minimal subtree of height `h − 1` on one side and a minimal subtree of height `h − 2` on the other:

$$N(h) = 1 + N(h-1) + N(h-2), \qquad N(0) = 1,\; N(1) = 2$$

| `h`    | 0   | 1   | 2   | 3   | 4   | 5   | **6**  |
| ------ | --- | --- | --- | --- | --- | --- | ------ |
| `N(h)` | 1   | 2   | 4   | 7   | 12  | 20  | **33** |

So a minimal AVL tree of height 6 has **33 nodes**.

![avl_min_nodes show-in-dark](assets/p75_avl_min_nodes_dark.svg#gh-light-mode-only)
![avl_min_nodes show-in-light](assets/p75_avl_min_nodes_light.svg#gh-dark-mode-only)

```python
def min_avl_nodes(h: int) -> int:
    if h < 0:
        raise ValueError("height must be non-negative")
    previous, current = 1, 2  # N(0), N(1)
    if h == 0:
        return previous
    for _ in range(h - 1):
        previous, current = current, 1 + current + previous
    return current
```

### 78. Generate a Minimal AVL Tree

**Problem:** Given a height `h`, generate an AVL tree with the minimum number of nodes.

Build the tree recursively: fill one side with a minimal tree of height `h − 1` and the other with one of height `h − 2`, numbering the nodes in InOrder so that the result is a BST holding $1 \dots N(h)$. O(N(h)) time, O(h) stack.

```python
def build_min_avl(h: int) -> BinaryTreeNode[int] | None:
    counter = 0

    def build(level: int) -> BinaryTreeNode[int] | None:
        nonlocal counter
        if level < 0:
            return None
        left = build(level - 1)
        counter += 1
        node = BinaryTreeNode(counter, left)
        node.right = build(level - 2)
        return node

    return build(h)
```

---

### 76. Count Minimal AVL Shapes

**Problem:** How many different shapes can a minimal AVL tree of height `h` have?
**File:** [`p76_min_avl_shapes.py`](implementation/problems/p76_min_avl_shapes.py)

Let $NS(h)$ be the number of shapes. The root has a minimal subtree of height `h − 1` and one of height `h − 2`, and the two can be exchanged:

$$NS(h) = 2 \cdot NS(h-1) \cdot NS(h-2), \qquad NS(0) = 1,\; NS(1) = 2$$

| `h`     | 0   | 1   | 2   | 3   | 4   | 5    | 6       |
| ------- | --- | --- | --- | --- | --- | ---- | ------- |
| `NS(h)` | 1   | 2   | 4   | 16  | 128 | 4096 | 1048576 |

![avl_skew_count show-in-dark](assets/p76_avl_min_shapes_dark.svg#gh-light-mode-only)
![avl_skew_count show-in-light](assets/p76_avl_min_shapes_light.svg#gh-dark-mode-only)

> **Figure note.** The figure's third line reads `NS(3) = 2 * 4 * 1 = 8`. Using $NS(1) = 2$ from the line above, the value is $2 \cdot 4 \cdot 2 = 16$. Exhaustive enumeration of all binary trees with $N(h)$ nodes confirms $NS = 1, 2, 4, 16, 128$ for $h = 0 \dots 4$.

```python
def count_min_avl_shapes(h: int) -> int:
    if h < -1:
        raise ValueError("height must be at least -1")
    if h <= 0:
        return 1
    two_back, one_back = 1, 1  # NS(h - 2), NS(h - 1) starting from NS(-1), NS(0)
    for _ in range(h):
        two_back, one_back = one_back, 2 * one_back * two_back
    return one_back


def enumerate_min_avl_shapes(h: int) -> Iterator[tuple | None]:
    if h < 0:
        yield None
        return
    if h == 0:
        yield (None, None)
        return
    for tall in enumerate_min_avl_shapes(h - 1):
        for short in enumerate_min_avl_shapes(h - 2):
            yield (tall, short)
            yield (short, tall)
```

---

### 77. Is It an AVL Tree?

**Problem:** Check whether a binary tree is an AVL tree: a BST in which the subtree heights of every node differ by at most 1.
**File:** [`p77_is_avl.py`](implementation/problems/p77_is_avl.py)

Verify the balance recursively while _returning the actual heights_, so each node is examined once; the recursion stops as soon as a node is unbalanced (height `−1` is the failure signal). That check covers **balance only**, so a separate BST test is still needed for an arbitrary tree. `is_avl_tree` checks both in one pass by also passing an open key interval down (as in Problem 52). O(n) time, O(h) stack.

```python
def _balanced_height(node: BinaryTreeNode[T] | None) -> int:
    if node is None:
        return 0
    left = _balanced_height(node.left)
    if left == -1:
        return -1
    right = _balanced_height(node.right)
    if right == -1 or abs(left - right) > 1:
        return -1
    return max(left, right) + 1


def is_height_balanced(root: BinaryTreeNode[T] | None) -> bool:
    return _balanced_height(root) != -1


def is_avl_tree(root: BinaryTreeNode[int] | None) -> bool:
    def check(node: BinaryTreeNode[int] | None, low: int | None, high: int | None) -> int:
        if node is None:
            return 0
        if (low is not None and node.data <= low) or (high is not None and node.data >= high):
            return -1
        left = check(node.left, low, node.data)
        if left == -1:
            return -1
        right = check(node.right, node.data, high)
        if right == -1 or abs(left - right) > 1:
            return -1
        return max(left, right) + 1

    return check(root, None, None) != -1
```

---

### 79. Count Nodes in a Range

**Problem:** Given an AVL tree (or any BST) with `n` integers and integers $a \le b$, count the keys in $[a, b]$.
**File:** [`p79_count_in_range.py`](implementation/problems/p79_count_in_range.py)

![tree_pointers_ab show-in-dark](assets/p79_range_count_dark.svg#gh-light-mode-only)
![tree_pointers_ab show-in-light](assets/p79_range_count_light.svg#gh-dark-mode-only)

Use the recursive structure of a BST. A node's key is either _inside_ the range (count it and look at both subtrees), _below_ `a` (only the right subtree can contain answers) or _above_ `b` (only the left subtree can). Only subtrees that may contain answers are visited.

The cost resembles an InOrder traversal that skips whole subtrees: **O(n)** in the worst case, when the range covers every node, but **O(h) = O(log n)** when the range is small, because only one path to the small subtree is followed and the higher subtrees are pruned. (See Problem 65 for the same idea in a BST.)

```python
def count_in_range(root: BinaryTreeNode[int] | None, a: int, b: int) -> int:
    if a > b:
        raise ValueError("a must not exceed b")
    if root is None:
        return 0
    if root.data < a:
        return count_in_range(root.right, a, b)
    if root.data > b:
        return count_in_range(root.left, a, b)
    return 1 + count_in_range(root.left, a, b) + count_in_range(root.right, a, b)


def count_in_range_iterative(root: BinaryTreeNode[int] | None, a: int, b: int) -> int:
    if a > b:
        raise ValueError("a must not exceed b")
    count = 0
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        if node.data < a:
            if node.right is not None:
                stack.append(node.right)
        elif node.data > b:
            if node.left is not None:
                stack.append(node.left)
        else:
            count += 1
            for child in (node.left, node.right):
                if child is not None:
                    stack.append(child)
    return count
```

---

### 80. Replace With InOrder Predecessor

**Problem:** Every node of a BST (or AVL tree) holds two data elements: its key and the number of nodes below it. Convert the tree _in place_ so that the second element of every node holds the **previous key in InOrder** (the InOrder predecessor); nodes keep their positions.
**File:** [`p80_replace_with_predecessor.py`](implementation/problems/p80_replace_with_predecessor.py) (also solves Problem 81)

![tree_cells show-in-dark](assets/p80_pred_pair_cells_dark.svg#gh-light-mode-only)
![tree_cells show-in-light](assets/p80_pred_pair_cells_light.svg#gh-dark-mode-only)

For the keys `6, 4, 9, 2, 5, 7, 8` (the left tree) the result is:

| key          | 2    | 4   | 5   | 6   | 7   | 8   | 9   |
| ------------ | ---- | --- | --- | --- | --- | --- | --- |
| second field | none | 2   | 4   | 5   | 6   | 7   | 8   |

> **Figure note.** The right-hand tree of the figure is only a schematic: it shows fewer nodes than the input and not every second field is a predecessor (for example `7 | 8`, although 7's predecessor is 6). The code follows the written statement above.

**Level order solution.** Visit the nodes level by level and, for each, search from the root for its predecessor (the last node where the search turned right). Each search is O(h), so the whole conversion is **O(n log n)** on a balanced tree, with O(w) queue space. (Taking the maximum of the left subtree or the minimum of the right subtree, as sometimes suggested, is not enough: a node _without_ a left child gets its predecessor from an ancestor.)

```python
@dataclass(eq=False, slots=True)
class PairNode:
    data: int
    aux: int | None = None
    left: PairNode | None = None
    right: PairNode | None = None


def _predecessor_key(root: PairNode, key: int) -> int | None:
    best: int | None = None
    node: PairNode | None = root
    while node is not None:
        if key <= node.data:
            node = node.left
        else:
            best = node.data
            node = node.right
    return best


def replace_level_order(root: PairNode | None) -> None:
    if root is None:
        return
    queue: deque[PairNode] = deque([root])
    while queue:
        node = queue.popleft()
        node.aux = _predecessor_key(root, node.data)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
```

### 81. Replace With InOrder Predecessor (Faster)

**Problem:** Can the time be reduced?

Use the idea of Problem 60: an InOrder traversal visits the keys in sorted order, so just remember the previously visited key and store it in the current node. **O(n) time**, O(h) stack.

```python
def replace_in_order(root: PairNode | None) -> None:
    previous: int | None = None
    stack: list[PairNode] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        node.aux = previous
        previous = node.data
        node = node.right
```

---

### 82. Closest Value

**Problem:** Given a BST and a key, find the element of the BST closest to the key (the smaller one if two are equally close; `None` for an empty tree).
**File:** [`p82_closest_value.py`](implementation/problems/p82_closest_value.py) (also solves Problem 83)

The simple solution scans every node in level order and keeps the element with the smallest difference. O(n) time and space.

```python
def _nearer(target: int, a: int, b: int) -> int:
    return min(a, b, key=lambda value: (abs(value - target), value))


def closest_value_level_order(root: BSTNode | None, target: int) -> int | None:
    if root is None:
        return None
    best = root.data
    queue: deque[BSTNode] = deque([root])
    while queue:
        node = queue.popleft()
        best = _nearer(target, best, node.data)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return best
```

### 83. Closest Value (Recursive)

**Problem:** Can it be solved recursively?

1. If the root is `None`, there is no closest value.
2. If the root's key equals the given key, it is the answer.
3. Otherwise take the root as the candidate and recurse into the **one** subtree where the key would be (left if the key is smaller, right if larger); call the result `temp`.
4. Return the root or `temp`, whichever is nearer to the key.

O(h) time and stack: O(log n) on average, O(n) in the worst case (skew tree). The same descent as a loop needs only O(1) space.

```python
def closest_value_recursive(root: BSTNode | None, target: int) -> int | None:
    if root is None:
        return None
    if root.data == target:
        return root.data
    child = root.left if target < root.data else root.right
    candidate = closest_value_recursive(child, target)
    return root.data if candidate is None else _nearer(target, root.data, candidate)


def closest_value(root: BSTNode | None, target: int) -> int | None:
    best: int | None = None
    node = root
    while node is not None:
        best = node.data if best is None else _nearer(target, best, node.data)
        if node.data == target:
            break
        node = node.left if target < node.data else node.right
    return best
```

---

### 84. Running Median

**Problem:** Integers arrive one at a time. After each arrival report the median of all numbers so far (the middle value, or the average of the two middle values for an even count).
**File:** [`p84_running_median.py`](implementation/problems/p84_running_median.py)

**With a search tree.** Store the number of nodes of every subtree in each node. The median is the element of rank $\lceil n/2 \rceil$ (and $\lfloor n/2 \rfloor + 1$ for even `n`), found by descending with the sizes in O(log n). A plain BST would make insertion O(n) on sorted input, so use a _balanced_ BST. (Requiring `|left| − |right| ∈ {0, 1}` at every node would make the root the median, but that exact size balance is hard to maintain with rotations alone; an AVL tree augmented with sizes is simpler.) Insertion O(log n), median O(log n); like an AVL tree except that rotations also update the size fields.

```python
@dataclass(eq=False, slots=True)
class _Node:
    data: int
    left: _Node | None = None
    right: _Node | None = None
    height: int = 1
    size: int = 1


def _height(node: _Node | None) -> int:
    return node.height if node is not None else 0


def _size(node: _Node | None) -> int:
    return node.size if node is not None else 0


def _update(node: _Node) -> None:
    node.height = 1 + max(_height(node.left), _height(node.right))
    node.size = 1 + _size(node.left) + _size(node.right)


def _rotate_right(node: _Node) -> _Node:
    pivot = node.left
    node.left, pivot.right = pivot.right, node
    _update(node)
    _update(pivot)
    return pivot


def _rotate_left(node: _Node) -> _Node:
    pivot = node.right
    node.right, pivot.left = pivot.left, node
    _update(node)
    _update(pivot)
    return pivot


def _insert(node: _Node | None, value: int) -> _Node:
    if node is None:
        return _Node(value)
    if value < node.data:
        node.left = _insert(node.left, value)
    else:
        node.right = _insert(node.right, value)
    _update(node)
    balance = _height(node.left) - _height(node.right)
    if balance > 1:
        if _height(node.left.left) < _height(node.left.right):
            node.left = _rotate_left(node.left)
        return _rotate_right(node)
    if balance < -1:
        if _height(node.right.right) < _height(node.right.left):
            node.right = _rotate_right(node.right)
        return _rotate_left(node)
    return node


class MedianTree:
    def __init__(self) -> None:
        self._root: _Node | None = None

    def __len__(self) -> int:
        return _size(self._root)

    @property
    def height(self) -> int:
        return _height(self._root)

    def add(self, value: int) -> None:
        self._root = _insert(self._root, value)

    def _kth(self, k: int) -> int:
        node = self._root
        while node is not None:
            left = _size(node.left)
            if k <= left:
                node = node.left
            elif k == left + 1:
                return node.data
            else:
                k -= left + 1
                node = node.right
        raise IndexError("rank out of range")

    def median(self) -> float:
        n = len(self)
        if n == 0:
            raise ValueError("median of an empty stream")
        if n % 2:
            return self._kth((n + 1) // 2)
        return (self._kth(n // 2) + self._kth(n // 2 + 1)) / 2
```

**With two heaps** (the usual best solution; see the _Priority Queues and Heaps_ chapter). A max heap holds the smaller half and a min heap the larger half, kept equal in size (the max heap may hold one more). Insertion is O(log n) and the median is **O(1)**.

```python
class MedianHeaps:
    def __init__(self) -> None:
        self._low: list[int] = []  # max heap (values negated): the smaller half
        self._high: list[int] = []  # min heap: the larger half

    def __len__(self) -> int:
        return len(self._low) + len(self._high)

    def add(self, value: int) -> None:
        if self._low and value > -self._low[0]:
            heapq.heappush(self._high, value)
        else:
            heapq.heappush(self._low, -value)
        if len(self._low) > len(self._high) + 1:
            heapq.heappush(self._high, -heapq.heappop(self._low))
        elif len(self._high) > len(self._low):
            heapq.heappush(self._low, -heapq.heappop(self._high))

    def median(self) -> float:
        if not self._low:
            raise ValueError("median of an empty stream")
        if len(self._low) > len(self._high):
            return -self._low[0]
        return (-self._low[0] + self._high[0]) / 2
```

---

### 85. Remove Half Nodes

**Problem:** Remove all half nodes (nodes with exactly one child) from a binary tree, replacing each by its only child. Leaves must not be touched.
**File:** [`p85_remove_half_nodes.py`](implementation/problems/p85_remove_half_nodes.py)

**PostOrder:** process the left subtree, then the right subtree, then the node itself, so the new tree is formed bottom-up from the leaves. When a node is examined, both subtrees are already cleaned; a node left with exactly one child is replaced by that child. O(n) time. The iterative version walks a root-first order backwards (children before parents) and remembers each node's replacement.

```python
def remove_half_nodes(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    if root is None:
        return None
    root.left = remove_half_nodes(root.left)
    root.right = remove_half_nodes(root.right)
    if root.left is None and root.right is not None:
        return root.right
    if root.right is None and root.left is not None:
        return root.left
    return root


def remove_half_nodes_iterative(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    if root is None:
        return None
    order: list[BinaryTreeNode[T]] = []
    stack = [root]
    while stack:
        node = stack.pop()
        order.append(node)
        for child in (node.left, node.right):
            if child is not None:
                stack.append(child)
    replacement: dict[BinaryTreeNode[T], BinaryTreeNode[T]] = {}
    for node in reversed(order):  # children are processed before their parent
        node.left = replacement[node.left] if node.left is not None else None
        node.right = replacement[node.right] if node.right is not None else None
        if node.left is None and node.right is not None:
            replacement[node] = node.right
        elif node.right is None and node.left is not None:
            replacement[node] = node.left
        else:
            replacement[node] = node
    return replacement[root]
```

---

### 86. Remove Leaves

**Problem:** Remove all leaves of a binary tree (once; nodes that become leaves stay).
**File:** [`p86_remove_leaves.py`](implementation/problems/p86_remove_leaves.py)

A leaf is replaced by `None`; every other node reassigns its children to the results of the recursive calls (PostOrder works, and other traversals would too). The iterative version cuts the leaf children off each node of a level order walk. O(n) time.

```python
def remove_leaves(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    if root is None or (root.left is None and root.right is None):
        return None
    root.left = remove_leaves(root.left)
    root.right = remove_leaves(root.right)
    return root


def remove_leaves_iterative(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    if root is None or (root.left is None and root.right is None):
        return None
    queue: deque[BinaryTreeNode[T]] = deque([root])
    while queue:
        node = queue.popleft()
        for side in ("left", "right"):
            child = getattr(node, side)
            if child is None:
                continue
            if child.left is None and child.right is None:
                setattr(node, side, None)
            else:
                queue.append(child)
    return root
```

---

### 87. Prune a BST

**Problem:** Given a BST and a range $[A, B]$, remove every node whose key lies outside the range (this also solves Problem 68, "trim the tree").
**File:** [`p87_prune_bst.py`](implementation/problems/p87_prune_bst.py)

![prune_bst show-in-dark](assets/p87_prune_bst_dark.svg#gh-light-mode-only)
![prune_bst show-in-light](assets/p87_prune_bst_light.svg#gh-dark-mode-only)

Every node must be examined and a subtree change must be reflected in the parent, so use **PostOrder**: process the nodes from the leaves towards the root, so that when a node is judged both of its subtrees are already valid pruned BSTs. Each call returns the node that should take its place:

- $A \le \text{key} \le B$: keep the node, return it;
- $\text{key} < A$: the node and its **left** subtree are too small; return the (already pruned) **right** subtree;
- $\text{key} > B$: the node and its **right** subtree are too large; return the (already pruned) **left** subtree.

O(n) time, O(h) stack. Deciding _before_ recursing (`prune_bst_fast`) avoids visiting the discarded subtrees: O(h + k) time for `k` kept nodes.

```python
def prune_bst(root: BinaryTreeNode[int] | None, low: int, high: int) -> BinaryTreeNode[int] | None:
    if root is None:
        return None
    root.left = prune_bst(root.left, low, high)
    root.right = prune_bst(root.right, low, high)
    if root.data < low:
        return root.right
    if root.data > high:
        return root.left
    return root


def prune_bst_fast(
    root: BinaryTreeNode[int] | None, low: int, high: int
) -> BinaryTreeNode[int] | None:
    if root is None:
        return None
    if root.data < low:
        return prune_bst_fast(root.right, low, high)
    if root.data > high:
        return prune_bst_fast(root.left, low, high)
    root.left = prune_bst_fast(root.left, low, high)
    root.right = prune_bst_fast(root.right, low, high)
    return root
```

---

### 88. Connect Same-Level Nodes

**Problem:** Connect every node to its right neighbour on the same level with a `next` pointer.

This is the same task as Problem 34: the queue-based solution is O(n) time and space (Problem 88), and Problem 89 asks for better space, which the pointer-reuse solution gives in **O(1)** extra space (it walks the already linked level while linking the next one, with no queue and no recursion). All solutions are in [`p34_next_sibling.py`](implementation/problems/p34_next_sibling.py).

### 89. Connect Same-Level Nodes (Better Space)

See Problems 34 and 35 above; `fill_next_siblings` is the O(1)-space version.

---

### 90. Balanced vs. Complete Tree (1)

**Problem:** A set `S` of `n` numbers is stored in a balanced binary search tree (depth O(log n)), each node holding its key, its child pointers and the number of nodes in its subtree. Give reasons why a balanced binary tree can be a better choice than a complete binary tree for storing `S`.

_Reasoning question, no code._

- **Dynamic updates.** A balanced BST supports insertion and deletion of arbitrary keys in O(log n) by changing a few pointers. A complete binary tree must keep its exact shape, and a complete tree that is also _ordered_ needs O(n) elements moved to insert a key.
- **Memory.** Pointer-based nodes are allocated one at a time; nothing has to be reserved or contiguous, and no empty slots exist, whereas an array-based complete tree needs a single contiguous block.

### 91. Balanced vs. Complete Tree (2)

**Problem:** Give reasons why a complete binary tree can be a better choice than a balanced one for storing `S`.

_Reasoning question, no code._

- **Space.** A complete tree needs no extra flags: a balanced tree usually stores balance information per node (for example one color bit in a red-black tree, a height or a size in an AVL tree).
- **No pointers.** A complete tree lives in an array, with the children of node `i` at `2i + 1` and `2i + 2`, so there are no pointers at all and memory access is cache friendly.
- **Static sets.** If `S` is built once and only searched, a complete tree (for example a sorted array laid out level by level) is smaller and faster.

---

### 92. Max Path Sum

**Problem:** Find the maximum path sum of a binary tree. The path may start and end at any node.
**File:** [`p92_max_path_sum.py`](implementation/problems/p92_max_path_sum.py)

For every node compute the best _downward_ path that starts at it: `value + max(0, best_left, best_right)` (a negative branch is dropped). A path that **bends** at the node uses both branches: `value + max(0, best_left) + max(0, best_right)`; the answer is the largest such value over all nodes. One bottom-up pass, **O(n) time**, O(h) stack; the iterative version processes a reversed root-first order. An empty tree raises `ValueError`.

```python
def max_path_sum(root: BinaryTreeNode[int] | None) -> int:
    if root is None:
        raise ValueError("an empty tree has no path")
    best = root.data

    def downward(node: BinaryTreeNode[int] | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left = max(0, downward(node.left))
        right = max(0, downward(node.right))
        best = max(best, node.data + left + right)
        return node.data + max(left, right)

    downward(root)
    return best


def max_path_sum_iterative(root: BinaryTreeNode[int] | None) -> int:
    if root is None:
        raise ValueError("an empty tree has no path")
    order: list[BinaryTreeNode[int]] = []
    stack = [root]
    while stack:
        node = stack.pop()
        order.append(node)
        for child in (node.left, node.right):
            if child is not None:
                stack.append(child)
    gain: dict[BinaryTreeNode[int], int] = {}  # best downward path starting at the node
    best = root.data
    for node in reversed(order):
        left = max(0, gain[node.left]) if node.left is not None else 0
        right = max(0, gain[node.right]) if node.right is not None else 0
        best = max(best, node.data + left + right)
        gain[node] = node.data + max(left, right)
    return best
```

---

### 93. What Does It Compute?

**Problem:** Let `T` be a _proper_ binary tree (every node has 0 or 2 children) with root `r`. What does the following algorithm compute?

```text
TreeTraversal(r):
    if r is a leaf: return 1
    a = TreeTraversal(left(r))
    b = TreeTraversal(right(r))
    return a + b
```

1. It always returns the value 1.
2. It computes the number of nodes in the tree.
3. It computes the depth of the nodes.
4. It computes the height of the tree.
5. It computes the number of leaves in the tree.

**File:** [`p93_what_does_it_compute.py`](implementation/problems/p93_what_does_it_compute.py)

**Answer: 5.** Every leaf contributes 1 and each internal node adds the totals of its two subtrees, so the result is the number of leaves.

> **Careful with the base case.** If the code tests `root is None` (returning 1 for every _missing_ child), it counts the `None` links instead: $n + 1$ for any tree with `n` nodes, which is $2 \cdot \text{leaves}$ for a proper tree. The original Python translation had that base case, which does not match the pseudocode above; both versions are shown.

```python
def tree_traversal(root: BinaryTreeNode[T]) -> int:
    if root.left is None and root.right is None:
        return 1
    return tree_traversal(root.left) + tree_traversal(root.right)


def tree_traversal_none_base(root: BinaryTreeNode[T] | None) -> int:
    if root is None:
        return 1
    return tree_traversal_none_base(root.left) + tree_traversal_none_base(root.right)
```

---

## 6.14 Other Variations on Trees

So far we have seen the AVL tree, a BST with a balance condition. This section surveys other balanced search trees and some trees that are _augmented_ to answer special queries.

| Tree      | Balance rule                                                   | Height / cost guarantee                                   | Rotations or restructuring on insert   | Typical use                                             |
| --------- | -------------------------------------------------------------- | --------------------------------------------------------- | -------------------------------------- | ------------------------------------------------------- |
| AVL       | subtree heights differ by ≤ 1                                  | $h \le 1.44 \log_2 n$, all operations O(log n) worst case | at most 1 (single or double) rotation  | read-heavy workloads, strict balance                    |
| Red-black | node colours: no red-red, same black count on every path       | $h \le 2 \log_2 (n+1)$, O(log n) worst case               | at most 2 rotations (plus recolouring) | general-purpose maps and sets (many standard libraries) |
| Splay     | none stored; every access moves the node to the root           | O(log n) **amortised**, one operation may take O(n)       | rotations on every access              | caches, skewed access patterns, no extra memory         |
| B-tree    | all leaves at the same depth, every node holds t−1 … 2t−1 keys | $h = O(\log_t n)$                                         | node splits (no rotations)             | databases, file systems (disk blocks)                   |
| Scapegoat | no child holds more than a fraction α of its parent's nodes    | O(log n) search, O(log n) amortised updates               | rebuild of a whole subtree             | simple code, no balance data in nodes                   |

### 6.14.1 Red-Black Trees

In a red-black tree every node has an extra attribute, its **colour**, red or black. To obtain logarithmic height the following properties are imposed.

**Definition.** A red-black tree is a binary search tree in which

- **Root property:** the root is black.
- **External property:** every (empty, `None`) leaf is considered black.
- **Internal property:** the children of a red node are black (no two reds in a row).
- **Depth property:** every path from a node to the leaves below it contains the same number of black nodes (the _black height_).

Together these force the longest root-to-leaf path to be at most twice the shortest, hence $h \le 2 \log_2 (n+1)$. As in AVL trees, an imbalance is repaired with rotations (plus recolouring). In the worst case, in O(log n) time, a red-black tree supports

- insertion and deletion,
- finding the predecessor and the successor,
- finding the minimum and the maximum.

Compared with AVL trees, red-black trees keep the balance a little looser, so lookups are slightly slower but updates need fewer rotations.

### 6.14.2 Splay Trees

**Splay trees** are BSTs with a _self-adjusting_ property: every access (find, insert or delete) **splays** the accessed node to the root with a sequence of rotations. They need no balance information in the nodes, are easier to program, and make recently accessed items fast to reach again.

Splay trees cannot guarantee O(log n) for one operation (a single operation may take O(n)), but they guarantee **amortised** O(log n): starting from an empty tree, any sequence of `K` operations on at most `n` nodes takes O(K log n) in total. Expensive operations are paid for by cheap ones, so the average cost per operation is logarithmic.

### 6.14.3 B-Trees

A **B-tree** is, like the AVL and red-black trees, a self-balancing search tree, but each node holds _many_ keys and has many children. It is built for storage where reading a node is expensive, such as a disk.

A B-tree of **minimum degree** `t` has these properties:

- Every node except the root has at least `t − 1` keys; every node has at most `2t − 1` keys (so at most `2t` children).
- A node with `n` keys has `n + 1` children.
- The keys of a node are sorted: $k_1 < k_2 < \dots < k_n$; the child between $k_i$ and $k_{i+1}$ holds the keys in between.
- The root holds at least one key (the tree is empty if there is no root).
- All leaves are at the same depth; the tree grows in height only when the root is split.

Because the branching factor is large, few nodes need to be visited to find a key, which minimises the number of disk accesses. `t` is usually chosen so that a node fills a multiple of the storage block size.

- **Search** is like binary search tree search, except that a node contains several keys that are compared in turn: if the key is found there the search ends, otherwise move down to the child between the two surrounding keys.
- **Insertion** works bottom-up from a root-to-leaf walk. If the target child is not full, the key is inserted. If it is full, it is split around its median key, which moves up into the parent, and then the key is inserted. A full root is split first (the only way the tree grows taller).
- **Deletion** must keep every node above the minimum. A key in a leaf with enough keys is simply removed. A key in an inner node is replaced by its predecessor from the corresponding child; if that would leave the child with too few keys, the child is merged with a sibling and the key is deleted from the inner node.

### 6.14.4 Augmented Trees

Many questions, such as the k-th smallest element, take O(n) in an ordinary BST. In an **augmented tree** every node stores extra information that depends on the question, which often brings the cost down to O(h): O(log n) when the tree is balanced.

_Example: the k-th smallest element._ Store in each node `X` the number of nodes in its subtree:

$$\text{size}(X) = \text{size}(X.\text{left}) + \text{size}(X.\text{right}) + 1$$

Then `kth_smallest` compares `k` with the rank of the current node, `r = size(left) + 1`: if `k == r` the node is the answer, if `k < r` continue left, otherwise continue right looking for the `(k − r)`-th element. The sizes must be **stored** and kept up to date by `insert`; recomputing `size` by traversing the subtree at every step would make the query O(n) again. `rank(x)`, the number of keys smaller than `x`, is the companion query.

![tree_rounded show-in-dark](assets/augmented_tree_sizes_dark.svg#gh-light-mode-only)
![tree_rounded show-in-light](assets/augmented_tree_sizes_light.svg#gh-dark-mode-only)

With a balanced tree (red-black, AVL, ...) the same augmentation works unchanged; rotations only have to recompute `size` for the two nodes they move. Time O(h) = O(log n), space O(1) per query.

Code: [`augmented_tree.py`](implementation/concepts/augmented_tree.py).

```python
class SizedNode:
    __slots__ = ("data", "left", "right", "size")

    def __init__(self, data: int) -> None:
        self.data = data
        self.left: SizedNode | None = None
        self.right: SizedNode | None = None
        self.size = 1


def size(node: SizedNode | None) -> int:
    return node.size if node is not None else 0


def insert(root: SizedNode | None, key: int) -> SizedNode:
    if root is None:
        return SizedNode(key)
    if key < root.data:
        root.left = insert(root.left, key)
    elif key > root.data:
        root.right = insert(root.right, key)
    else:
        return root
    root.size = 1 + size(root.left) + size(root.right)
    return root


def kth_smallest(root: SizedNode | None, k: int) -> int | None:
    if k < 1 or k > size(root):
        return None
    node = root
    while node is not None:
        r = size(node.left) + 1
        if k == r:
            return node.data
        if k < r:
            node = node.left
        else:
            k -= r
            node = node.right
    return None


def rank(root: SizedNode | None, key: int) -> int:
    count = 0
    node = root
    while node is not None:
        if key <= node.data:
            node = node.left
        else:
            count += size(node.left) + 1
            node = node.right
    return count
```

### 6.14.5 Segment Trees and Interval Trees

Two data structures are easily confused:

| Structure         | Stores               | Answers                                                                          |
| ----------------- | -------------------- | -------------------------------------------------------------------------------- |
| **Segment tree**  | an _array_           | "combine the values in positions `i..j`" (sum, min, max, ...) with point updates |
| **Interval tree** | a set of _intervals_ | "which intervals contain the point `q`?"                                         |

#### Segment trees

Consider range queries on an array, for example "what is the maximum in positions α to β?". A brute-force scan is fine for a single query, or if all queries are known in advance, but if different queries arrive over time, examining every element for each one becomes impractical. Sorting the array does not help much either.

Take range **sums**. Keep a second array whose entry `i` is the sum of the first `i + 1` elements (a _prefix sum_): a query now takes **O(1)**. But when an element changes, up to `n` prefix sums must be rewritten: **O(n) per update**. The plain array has O(n) queries and O(1) updates, the prefix array the reverse. Which one do we choose? A **segment tree** gives O(log n) for _both_.

A segment tree is a heap-like, height-balanced binary tree with a **static structure**, defined recursively for the interval $[i, j]$:

- the root holds the information for the interval $[i, j]$;
- if $i < j$, its left and right children hold the intervals $[i, \lfloor (i+j)/2 \rfloor]$ and $[\lfloor (i+j)/2 \rfloor + 1, j]$; a leaf holds a single element.

Each node stores the combination (sum, minimum, maximum, ...) of its interval. Because the shape is fixed it is somewhat less flexible than a balanced BST, but its recursive nature makes it very easy to think about and to code. The same code answers range minimum/maximum/sum queries:

- **build:** O(n) time and space;
- **query** `[lo, hi]`: O(log n): nodes completely inside the query are used whole, nodes that only partly overlap are split, disjoint nodes contribute the neutral element;
- **update** one element: O(log n): only the nodes on the path from the leaf to the root are recomputed.

(The original text quoted "T(n log n)" for building; the build is O(n), and the cost of `q` queries is O(q log n).)

Code: [`segment_tree.py`](implementation/concepts/segment_tree.py).

```python
class SegmentTree:
    def __init__(
        self,
        values: Sequence,
        combine: Callable = operator.add,
        identity=0,
    ) -> None:
        if len(values) == 0:
            raise ValueError("a segment tree needs at least one value")
        self._n = len(values)
        self._combine = combine
        self._identity = identity
        self._tree = [identity] * (4 * self._n)
        self._build(1, 0, self._n - 1, values)

    def _build(self, node: int, lo: int, hi: int, values: Sequence) -> None:
        if lo == hi:
            self._tree[node] = values[lo]
            return
        mid = (lo + hi) // 2
        self._build(2 * node, lo, mid, values)
        self._build(2 * node + 1, mid + 1, hi, values)
        self._tree[node] = self._combine(self._tree[2 * node], self._tree[2 * node + 1])

    def query(self, lo: int, hi: int):
        if not 0 <= lo <= hi < self._n:
            raise ValueError("invalid range")
        return self._query(1, 0, self._n - 1, lo, hi)

    def _query(self, node: int, node_lo: int, node_hi: int, lo: int, hi: int):
        if hi < node_lo or node_hi < lo:  # disjoint
            return self._identity
        if lo <= node_lo and node_hi <= hi:  # fully covered
            return self._tree[node]
        mid = (node_lo + node_hi) // 2
        return self._combine(
            self._query(2 * node, node_lo, mid, lo, hi),
            self._query(2 * node + 1, mid + 1, node_hi, lo, hi),
        )

    def update(self, index: int, value) -> None:
        if not 0 <= index < self._n:
            raise IndexError("index out of range")
        self._update(1, 0, self._n - 1, index, value)

    def _update(self, node: int, lo: int, hi: int, index: int, value) -> None:
        if lo == hi:
            self._tree[node] = value
            return
        mid = (lo + hi) // 2
        if index <= mid:
            self._update(2 * node, lo, mid, index, value)
        else:
            self._update(2 * node + 1, mid + 1, hi, index, value)
        self._tree[node] = self._combine(self._tree[2 * node], self._tree[2 * node + 1])
```

#### Interval trees

An **interval tree** is a binary search tree that stores interval information in its nodes. We maintain a set of `n` intervals $[i_1, i_2]$ so that the intervals containing a query point `Q` can be found efficiently.

**Example.** For $S = \{[2,5], [6,7], [6,10], [8,9], [12,15], [15,23], [25,30]\}$, the query $Q = 9$ returns $[6,10]$ and $[8,9]$, and $Q = 23$ returns $[15,23]$.

![query_line show-in-dark](assets/interval_query_line_dark.svg#gh-light-mode-only)
![query_line show-in-light](assets/interval_query_line_light.svg#gh-dark-mode-only)

**Construction.** Given `n` intervals (2n endpoints), build recursively:

1. Sort the `2n` endpoints.
2. Let $X_{mid}$ be their median, the centre of the node.
3. Intervals entirely to the left of $X_{mid}$ go to the left subtree, those entirely to the right to the right subtree, and those containing $X_{mid}$ stay in the node, kept in two sorted lists (by left end and by right end).

Since the median is chosen, the endpoints are halved at every level, the tree is approximately balanced and its depth is O(log n); the whole construction takes **O(n log n)**.

![interval_tree show-in-dark](assets/interval_tree_construction_dark.svg#gh-light-mode-only)
![interval_tree show-in-light](assets/interval_tree_construction_light.svg#gh-dark-mode-only)

**Query.** Follow one root-to-leaf path. At a node with $Q < X_{mid}$ every stored interval ends at or after $X_{mid} > Q$, so it contains `Q` exactly when its left end is $\le Q$: scan the list sorted by left end until it fails and continue in the left subtree. $Q > X_{mid}$ is symmetric; $Q = X_{mid}$ reports every interval of the node. Time **O(log n + k)** for `k` reported intervals.

Code: [`interval_tree.py`](implementation/concepts/interval_tree.py).

```python
class _Node:
    __slots__ = ("by_high", "by_low", "center", "left", "right")

    def __init__(self, intervals: list[Interval]) -> None:
        endpoints = sorted(point for interval in intervals for point in interval)
        self.center = endpoints[len(endpoints) // 2]
        left = [iv for iv in intervals if iv[1] < self.center]
        right = [iv for iv in intervals if iv[0] > self.center]
        here = [iv for iv in intervals if iv[0] <= self.center <= iv[1]]
        self.by_low = sorted(here)
        self.by_high = sorted(here, key=lambda iv: iv[1], reverse=True)
        self.left = _Node(left) if left else None
        self.right = _Node(right) if right else None


class IntervalTree:
    def __init__(self, intervals: Iterable[Interval]) -> None:
        items = list(intervals)
        if any(low > high for low, high in items):
            raise ValueError("every interval needs low <= high")
        self._root = _Node(items) if items else None

    def stab(self, point: int) -> list[Interval]:
        found: list[Interval] = []
        node = self._root
        while node is not None:
            if point < node.center:
                for interval in node.by_low:
                    if interval[0] > point:
                        break
                    found.append(interval)
                node = node.left
            elif point > node.center:
                for interval in node.by_high:
                    if interval[1] < point:
                        break
                    found.append(interval)
                node = node.right
            else:
                found.extend(node.by_low)
                break
        return sorted(found)
```

### 6.14.6 Scapegoat Trees

A **scapegoat tree**, discovered by Arne Andersson (and independently by Galperin and Rivest), is a self-balancing BST with worst-case O(log n) search and O(log n) _amortised_ insertion and deletion. It stores **no balance information** in the nodes.

AVL trees rebalance when the heights of two sibling subtrees differ by more than one; scapegoat trees rebalance when the **size** of a child exceeds a fraction α of its parent's size.

- **Insertion.** After inserting, walk back up the tree. If a node is found whose child holds more than α times the node's nodes, that node (the _scapegoat_) is **rebuilt** into a perfectly balanced subtree. There may be several candidates; any one will do.
- **Deletion.** Remove as in a normal BST, but when the total size becomes smaller than α times the largest size since the last full rebuild, rebuild the _entire_ tree.
- **The parameter α** can be any number between 0.5 and 1. The value 0.5 forces perfect balance (and constant rebuilding); the value 1 means rebalancing never happens, which turns the structure into a plain BST. Typical values are around 0.6 to 0.75.

---

## Chapter Summary

### Choosing a tree

| You need ...                                     | Use                                                    |
| ------------------------------------------------ | ------------------------------------------------------ |
| Hierarchical data, no ordering                   | Binary tree / generic tree (first child, next sibling) |
| Fast ordered search, insert, delete              | Balanced BST: AVL (read heavy), red-black (general)    |
| Sorted order plus rank queries (k-th, count < x) | Augmented balanced BST (subtree sizes)                 |
| Priority queue / min or max                      | Heap (complete tree in an array, next chapter)         |
| Range sums / minima with updates                 | Segment tree                                           |
| "Which intervals contain this point?"            | Interval tree                                          |
| Data too large for memory                        | B-tree                                                 |
| Parsing or evaluating expressions                | Expression tree                                        |

### Patterns used by the problems

| Pattern                                 | Idea                                                                        | Problems                          |
| --------------------------------------- | --------------------------------------------------------------------------- | --------------------------------- |
| Recursion on the two subtrees           | combine `f(left)`, `f(right)` and the node                                  | 1, 6, 10, 14–17, 22, 24, 25, 42   |
| Bottom-up return of extra data          | return a height or gain and update a global best on the way (one O(n) pass) | 18, 77, 92                        |
| Level order with a "level size" loop    | process exactly `len(queue)` nodes per level                                | 8, 10 (iterative), 19, 30, 34, 88 |
| Explicit stack instead of recursion     | avoid the recursion limit; carry `(node, state)` pairs                      | 3, 6 (iterative), 17, 21, 29, 36  |
| PostOrder (children before parent)      | delete, reduce, restructure bottom-up                                       | 9, 18, 85–87, 92                  |
| Open interval of bounds                 | a node must lie in `(low, high)`; narrow the interval going down            | 52, 77                            |
| InOrder with a `previous` value         | sorted order of a BST gives checks, predecessors and ranks in one pass      | 53, 54, 60, 61, 80, 81            |
| Single downward walk in a BST           | O(h): follow one path, remember a candidate                                 | 47, 61, 72, 82, 83                |
| Divide and conquer on a sorted sequence | middle element becomes the root                                             | 56–59, 73, 74                     |
| Dictionary of value → index             | turns a linear search into O(1) (O(n²) → O(n))                              | 27, 28                            |
| Parallel / merged traversals            | two sorted streams merged like merge sort                                   | 62, 63, 69, 70                    |
| Catalan recurrence                      | choose the root, multiply the counts of the two sides                       | 32, 49, 71                        |

---

[[chapter-5-queues.md|← Previous]] · [[chapter-7-priority-queues-and-heaps.md|Next →]]
