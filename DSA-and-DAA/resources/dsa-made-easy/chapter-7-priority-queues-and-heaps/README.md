# Chapter 7: Priority Queues and Heaps

## Contents <!-- omit from toc -->

- [7.1 What is a Priority Queue?](#71-what-is-a-priority-queue)
- [7.2 Priority Queue ADT](#72-priority-queue-adt)
- [7.3 Priority Queue Applications](#73-priority-queue-applications)
- [7.4 Priority Queue Implementations](#74-priority-queue-implementations)
- [7.5 Heaps and Binary Heaps](#75-heaps-and-binary-heaps)
- [7.6 Binary Heaps](#76-binary-heaps)
- [7.7 Heapsort](#77-heapsort)
- [7.8 Priority Queues and Heaps: Problems \& Solutions](#78-priority-queues-and-heaps-problems--solutions)
- [7.9 Chapter Summary](#79-chapter-summary)

---

## How to use this chapter <!-- omit from toc -->

All code lives in [`implementation/`](implementation/) and is split in two:

| Folder                                  | Contains                                                                                                                                             |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`concepts/`](implementation/concepts/) | Code that goes with the **explanations**: the array heap, a class-based heap with heapsort, a practical priority queue, Huffman coding and Dijkstra. |
| [`problems/`](implementation/problems/) | **One file per problem** (`pNN_short_name.py`): the statement, every solution and its variants, tests.                                               |

- A file named after problem _N_ also contains the follow-up problems that reuse the same idea (for example `p15_kth_smallest.py` solves Problems 15 and 16). Each section below names its file.
- Every file is standalone: `python implementation/problems/p15_kth_smallest.py` runs the `doctest` examples in its docstrings and exits with a non-zero status on failure. Python 3.10 or newer is needed (`int.bit_count`, `X | None` annotations).
- Code blocks in this README are copied from those files with the docstrings removed; open the file for the full documentation and the runnable examples.
- Unless stated otherwise: arrays are **0-based**, the root of a tree has height 0, `n` is the number of elements and `k`, `m`, `w`, `d` are the parameters named in each problem. Complexities are worst case unless marked _amortised_ or _average_.

---

## 7.1 What is a Priority Queue?

In some situations we need to find the minimum or the maximum element of a collection again and again, while elements keep arriving. A **priority queue** is an abstract data type (ADT) that supports exactly this: `Insert`, and `DeleteMin` (return and remove the smallest element) or `DeleteMax` (return and remove the largest).

These operations correspond to `EnQueue` and `DeQueue` of an ordinary queue. The difference is the _order of service_: in a standard queue the first element to arrive is the first to leave (FIFO), while in a priority queue the element with the highest _priority_ leaves first, whenever it arrived. A typical example is job scheduling, where jobs are served by urgency rather than first come, first served.

![priority_queue show-in-dark](assets/pq_overview_dark.svg#gh-light-mode-only)
![priority_queue show-in-light](assets/pq_overview_light.svg#gh-dark-mode-only)

- An **ascending-priority queue** (min-priority queue) serves the item with the _smallest_ key first, so `DeleteMin` is its removal operation.
- A **descending-priority queue** (max-priority queue) serves the item with the _largest_ key first, so `DeleteMax` is its removal operation.

> A priority queue is an **ADT**: it says _what_ operations exist. A **heap** (Section 7.5) is one _data structure_ that implements it efficiently. Keep the two apart: a priority queue can also be built from a sorted array, a balanced search tree and so on, and a heap can be used for things other than priority queues, such as heapsort.

---

## 7.2 Priority Queue ADT

**Main operations**

| Operation                   | Meaning                                                        |
| --------------------------- | -------------------------------------------------------------- |
| `Insert(key, data)`         | Add `data` with its associated priority `key`.                 |
| `DeleteMin` / `DeleteMax`   | Remove and return the element with the smallest / largest key. |
| `GetMinimum` / `GetMaximum` | Return that element without removing it.                       |

**Auxiliary operations**

| Operation                                | Meaning                                                       |
| ---------------------------------------- | ------------------------------------------------------------- |
| $k^{th}$-`Smallest` / $k^{th}$-`Largest` | Return the $k^{th}$ smallest or largest key (Problems 15-18). |
| `Size`                                   | Number of elements currently stored.                          |
| `HeapSort`                               | Sort the elements by key (Section 7.7).                       |

Real programs often also need two operations that the textbook ADT omits: **`DecreaseKey`** (make the priority of a queued item more urgent, as in Dijkstra's algorithm) and **`Union`/`Merge`** (combine two queues, Problems 12-14 and 32). The implementations of the next sections differ mostly in how cheaply they support these.

---

## 7.3 Priority Queue Applications

| Application                     | Role of the priority queue                                                              |
| ------------------------------- | --------------------------------------------------------------------------------------- |
| **Data compression**            | Huffman coding repeatedly merges the two least frequent symbols.                        |
| **Shortest paths**              | Dijkstra's algorithm always expands the closest unfinished node.                        |
| **Minimum spanning trees**      | Prim's algorithm always adds the cheapest edge leaving the tree.                        |
| **Event-driven simulation**     | The next event is the one with the earliest time (customer queues, network simulators). |
| **Selection problems**          | The $k$ largest or smallest elements of a large collection (Problems 15-21).            |
| **Operating-system schedulers** | The next process to run is the one with the highest static or dynamic priority.         |
| **Merging sorted streams**      | The next output is the smallest head of $k$ sorted inputs (Problem 24).                 |
| **Median maintenance**          | Two heaps track the middle of a stream (Problem 27).                                    |

Two of these in working code ([`pq_applications.py`](implementation/concepts/pq_applications.py)). **Huffman coding:** put every symbol in a min-heap by frequency, then repeatedly remove the two least frequent nodes and push a node whose frequency is their sum; walking the finished tree spells each symbol's code (`0` left, `1` right). `k` symbols cost O(k log k). A counter breaks ties so tree nodes are never compared.

```python
def huffman_codes(frequencies: Mapping[str, int]) -> dict[str, str]:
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
```

**Dijkstra's algorithm:** keep a min-heap of `(distance, node)`, pop the closest unfinished node and relax its edges. Instead of `DecreaseKey`, an improved distance is simply _pushed again_, and stale entries are skipped when they are popped (lazy deletion). O((V + E) log V).

```python
def dijkstra(
    graph: Mapping[Hashable, Mapping[Hashable, float]], source: Hashable
) -> dict[Hashable, float]:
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
```

---

## 7.4 Priority Queue Implementations

Before binary heaps, compare the obvious underlying data structures:

| Implementation              | Insert           | DeleteMin / DeleteMax | Find Min / Find Max | Merge                         |
| :-------------------------- | :--------------- | :-------------------- | :------------------ | :---------------------------- |
| Unordered array / list      | $O(1)$           | $O(n)$                | $O(n)$              | $O(1)$ (list), $O(n)$ (array) |
| Ordered array / list        | $O(n)$           | $O(1)$                | $O(1)$              | $O(m + n)$                    |
| Binary search tree          | $O(\log n)$ avg. | $O(\log n)$ avg.      | $O(\log n)$ avg.    | $O(m \log n)$                 |
| Balanced binary search tree | $O(\log n)$      | $O(\log n)$           | $O(\log n)$         | $O(m \log n)$                 |
| **Binary heap**             | $O(\log n)$      | $O(\log n)$           | $O(1)$              | $O(m + n)$                    |
| Binomial heap               | $O(\log n)$      | $O(\log n)$           | $O(\log n)$         | $O(\log n)$                   |
| Fibonacci heap              | $O(1)$ amortised | $O(\log n)$ amortised | $O(1)$              | $O(1)$                        |

The binary heap gives the best balance: `O(1)` access to the extreme key and logarithmic insertion and deletion, in a plain array with no pointers. Heaps that merge faster (Section 7.8, Problems 14 and 32) pay for it with more complicated code.

### Priority queues in Python

Python's standard library provides a binary **min**-heap on a list in the `heapq` module. The usual patterns:

| Need                             | Pattern                                                                                                                      |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| min-heap of numbers              | `heapq.heappush(h, x)`, `heapq.heappop(h)`, `h[0]` is the minimum                                                            |
| heapify an existing list in O(n) | `heapq.heapify(items)`                                                                                                       |
| **max**-heap                     | store negated keys: push `-x`, and negate again after popping                                                                |
| items with priorities            | push tuples `(priority, tiebreak, item)`; the tiebreak keeps equal priorities FIFO and stops Python from comparing the items |
| replace the top in one step      | `heapq.heapreplace(h, x)` (pop then push) or `heapq.heappushpop(h, x)` (push then pop)                                       |
| k largest / smallest             | `heapq.nlargest(k, it)` / `heapq.nsmallest(k, it)`                                                                           |
| merge sorted inputs              | `heapq.merge(*sorted_iterables)` (lazy, O(log k) per item)                                                                   |

`heapq` has no `DecreaseKey` and no removal of an arbitrary item. The usual answer is **lazy deletion**: mark the old entry as removed and push a fresh one, discarding stale entries when they surface. `PriorityQueue` in [`priority_queue.py`](implementation/concepts/priority_queue.py) packages the recipe: FIFO tie-breaking, `update(item, priority)` and `remove(item)`, all O(log n) or better.

```python
class PriorityQueue:
    def __init__(self) -> None:
        self._heap: list[list[Any]] = []
        self._entries: dict[Hashable, list[Any]] = {}
        self._counter = itertools.count()

    def __len__(self) -> int:
        return len(self._entries)

    def __contains__(self, item: Hashable) -> bool:
        return item in self._entries

    def push(self, item: Hashable, priority: float) -> None:
        if item in self._entries:
            self.remove(item)
        entry = [priority, next(self._counter), item]
        self._entries[item] = entry
        heapq.heappush(self._heap, entry)

    update = push  # changing a priority is the same operation

    def remove(self, item: Hashable) -> None:
        entry = self._entries.pop(item)
        entry[-1] = _REMOVED

    def _discard_stale(self) -> None:
        while self._heap and self._heap[0][-1] is _REMOVED:
            heapq.heappop(self._heap)

    def peek(self) -> Hashable:
        self._discard_stale()
        if not self._heap:
            raise IndexError("peek at an empty priority queue")
        return self._heap[0][-1]

    def pop(self) -> Hashable:
        self._discard_stale()
        if not self._heap:
            raise IndexError("pop from an empty priority queue")
        item = heapq.heappop(self._heap)[-1]
        del self._entries[item]
        return item
```

---

## 7.5 Heaps and Binary Heaps

A **heap** is a tree-based data structure with two properties:

1. **Heap property.** Every node is greater than or equal to its children (**max-heap**), or less than or equal to them (**min-heap**).
2. **Shape property (complete binary tree).** Every level except possibly the last is completely filled, and the last level is filled from left to right. Equivalently, all leaves lie at height $h$ or $h-1$.

![heap_tree_1 show-in-dark](assets/heap_example_dark.svg#gh-light-mode-only)
![heap_tree_1 show-in-light](assets/heap_example_light.svg#gh-dark-mode-only)

In the examples below the left tree is a (max-)heap, since every element is greater than its children, and the right tree is not, since 11 is greater than 2 (its parent).

![two_binary_trees show-in-dark](assets/heap_vs_non_heap_dark.svg#gh-light-mode-only)
![two_binary_trees show-in-light](assets/heap_vs_non_heap_light.svg#gh-dark-mode-only)

### Types of heaps

- **Min-heap:** the key at every node is less than or equal to the keys of its children; the **minimum** is at the root.

  ![min_heap show-in-dark](assets/min_heap_example_dark.svg#gh-light-mode-only)
  ![min_heap show-in-light](assets/min_heap_example_light.svg#gh-dark-mode-only)

- **Max-heap:** the key at every node is greater than or equal to the keys of its children; the **maximum** is at the root.

  ![max_heap show-in-dark](assets/max_heap_example_dark.svg#gh-light-mode-only)
  ![max_heap show-in-light](assets/max_heap_example_light.svg#gh-dark-mode-only)

### Heap or binary search tree?

Both are binary trees with an ordering rule, but the rules differ, and so do their strengths:

| Property                    | Heap                                                | Binary search tree                              |
| --------------------------- | --------------------------------------------------- | ----------------------------------------------- |
| Order rule                  | parent vs. children only                            | whole left subtree < node < whole right subtree |
| Shape                       | always complete (height $\lfloor \log_2 n \rfloor$) | any shape (balanced only if maintained)         |
| Find min / max              | $O(1)$ for the one at the root                      | $O(h)$ for both                                 |
| Search for an arbitrary key | $O(n)$                                              | $O(h)$                                          |
| Sorted traversal            | not available (needs heapsort, $O(n \log n)$)       | InOrder, $O(n)$                                 |
| Storage                     | array, no pointers                                  | nodes with pointers                             |
| Build from `n` keys         | $O(n)$                                              | $O(n \log n)$                                   |

A heap is _not_ sorted: siblings are unordered and a node may be smaller than its parent's other child. It only guarantees that the best key is at the root.

---

## 7.6 Binary Heaps

In a binary heap each node has at most two children. Because a binary heap is a **complete** binary tree it needs no pointers: it is stored in a plain array with no wasted slots and no link overhead.

### Representing heaps

With the array starting at index 0, the elements are stored level by level, left to right. For the element at index `i`:

| Relation    | Index                                                                          |
| ----------- | ------------------------------------------------------------------------------ |
| parent      | $\lfloor (i-1)/2 \rfloor$                                                      |
| left child  | $2i + 1$                                                                       |
| right child | $2i + 2$                                                                       |
| first leaf  | $\lfloor n/2 \rfloor$ (so the last internal node is $\lfloor n/2 \rfloor - 1$) |

The max-heap of the previous section is stored as:

![heap_array show-in-dark](assets/heap_array_layout_dark.svg#gh-light-mode-only)
![heap_array show-in-light](assets/heap_array_layout_light.svg#gh-dark-mode-only)

**Conventions used in the code** (all of it is in [`array_heap.py`](implementation/concepts/array_heap.py), so every snippet below runs together):

- Every function takes the `Heap` object; the ordering is decided in one place, `has_priority`, so the same functions serve min-heaps and max-heaps.
- Where the original C code returned `-1` as an error value, the Python code returns `None` (for a missing node) or raises an exception (for an invalid operation). This avoids confusing an error code with a legitimate key such as `-1`.
- Percolation is iterative: O(1) extra space and no recursion limit.

### Declaration of the heap

```python
class HeapType(Enum):
    MIN = 0
    MAX = 1


@dataclass
class Heap:
    capacity: int
    heap_type: HeapType = HeapType.MAX
    array: list[int] = field(init=False, repr=False)
    count: int = field(default=0, init=False)

    def __post_init__(self) -> None:
        if self.capacity < 0:
            raise ValueError("capacity must be non-negative")
        self.array = [0] * self.capacity


def has_priority(h: Heap, a: int, b: int) -> bool:
    return a > b if h.heap_type is HeapType.MAX else a < b
```

### Creating a heap

```python
def create_heap(capacity: int, heap_type: HeapType = HeapType.MAX) -> Heap:
    return Heap(capacity, heap_type)
```

Python allocates and initialises the object and raises `MemoryError` by itself if memory runs out, so the `NULL` checks of the C version are not needed.

### Parent and children of a node

For a node at index $i$ the parent is at $\lfloor (i-1)/2 \rfloor$ and the children are at $2i + 1$ and $2i + 2$. In the example above the element 6 is at index 2: its parent is at index 0, and its children 2 and 5 are at indices $5 = 2 \cdot 2 + 1$ and $6 = 2 \cdot 2 + 2$.

```python
def parent(h: Heap, i: int) -> int | None:
    if i <= 0 or i >= h.count:
        return None
    return (i - 1) // 2


def left_child(h: Heap, i: int) -> int | None:
    left = 2 * i + 1
    return left if left < h.count else None


def right_child(h: Heap, i: int) -> int | None:
    right = 2 * i + 2
    return right if right < h.count else None
```

Note the floor division `//` and the parentheses in `(i - 1) // 2`: the expression `i - 1 // 2` is evaluated as `i - (1 // 2)`, which is just `i`. Time: $O(1)$ each.

### Getting the maximum (or minimum)

The extreme element is at the root, `array[0]`; the same function serves both heap types, so it is called `peek`.

```python
def peek(h: Heap) -> int:
    if h.count == 0:
        raise IndexError("peek from an empty heap")
    return h.array[0]
```

Time: $O(1)$.

### Heapifying an element (percolate down)

After a change, a node may no longer satisfy the heap property. To _heapify_ it in a max-heap, find the larger of its children and swap it with the node; repeat from the child's position until the node is at least as large as its children. Because the node moves from the top towards the leaves, this is called **percolate down**.

![heapifying_an_element_1 show-in-dark](assets/percolate_down_step_1_dark.svg#gh-light-mode-only)
![heapifying_an_element_1 show-in-light](assets/percolate_down_step_1_light.svg#gh-dark-mode-only)

**Observation.** In the heap above only node 1 (dashed) is out of place: it is smaller than its children 9 and 10. Its parent 31 is fine, and so is everything else. A key that is too _small_ for its children never breaks the nodes _above_ it, so a single percolate down from that node restores the whole heap. (This is why deleting the root and building a heap work.)

To heapify 1, find the larger of its children and swap with it:

![heapifying_an_element_2 show-in-dark](assets/percolate_down_step_2_dark.svg#gh-light-mode-only)
![heapifying_an_element_2 show-in-light](assets/percolate_down_step_2_light.svg#gh-dark-mode-only)

The element may still be smaller than its new children, so the process continues: swap 1 with 8.

![heapifying_an_element_3 show-in-dark](assets/percolate_down_step_3_dark.svg#gh-light-mode-only)
![heapifying_an_element_3 show-in-light](assets/percolate_down_step_3_light.svg#gh-dark-mode-only)

Now the tree satisfies the heap property.

```python
def percolate_down(h: Heap, i: int) -> None:
    array, count = h.array, h.count
    while True:
        best = i  # index of the key that should sit highest among i and its children
        left, right = 2 * i + 1, 2 * i + 2
        if left < count and has_priority(h, array[left], array[best]):
            best = left
        if right < count and has_priority(h, array[right], array[best]):
            best = right
        if best == i:  # heap property satisfied, stop
            return
        array[i], array[best] = array[best], array[i]
        i = best
```

Time: $O(\log n)$: in the worst case the element travels from the root to a leaf, which is the height of the complete tree. Space: $O(1)$.

### Deleting the root

The only element a standard heap removes is the root (the maximum of a max-heap). Copy the root into a variable, move the **last** element to the root's place, shrink the heap by one and percolate the new root down; moving the last element keeps the tree complete.

```python
def delete_top(h: Heap) -> int:
    if h.count == 0:
        raise IndexError("delete from an empty heap")
    top = h.array[0]
    h.count -= 1
    if h.count > 0:
        h.array[0] = h.array[h.count]  # move the last element to the root
        percolate_down(h, 0)
    return top
```

Time: $O(\log n)$ (that of `percolate_down`).

> Deletion uses _percolate down_; insertion uses _percolate up_.

### Inserting an element

1. Increase the heap size,
2. place the new element at the end of the heap (the next free leaf), and
3. heapify it **from the bottom up**: while it belongs above its parent, swap them.

Only the new element can be out of order (against its parent), so this one upward walk restores the heap. In the example the element 19 was inserted at the end and violates the heap property.

![heap_insert_1 show-in-dark](assets/percolate_up_step_1_dark.svg#gh-light-mode-only)
![heap_insert_1 show-in-light](assets/percolate_up_step_1_light.svg#gh-dark-mode-only)

Compare 19 with its parent and swap them (19 and 14):

![heap_insert_2 show-in-dark](assets/percolate_up_step_2_dark.svg#gh-light-mode-only)
![heap_insert_2 show-in-light](assets/percolate_up_step_2_light.svg#gh-dark-mode-only)

Swap 19 and 16 again:

![heap_insert_3 show-in-dark](assets/percolate_up_step_3_dark.svg#gh-light-mode-only)
![heap_insert_3 show-in-light](assets/percolate_up_step_3_light.svg#gh-dark-mode-only)

The heap property holds again. Because the walk moves towards the root it is called **percolate up**. The implementation shifts parents down into a "hole" and writes the new key once at the end, which halves the number of assignments compared with repeated swaps.

```python
def percolate_up(h: Heap, i: int) -> None:
    array = h.array
    item = array[i]
    while i > 0:
        parent_index = (i - 1) // 2
        if not has_priority(h, item, array[parent_index]):
            break
        array[i] = array[parent_index]  # shift the parent down into the hole
        i = parent_index
    array[i] = item


def insert(h: Heap, key: int) -> None:
    if h.count >= h.capacity:
        raise OverflowError("heap is full")
    h.array[h.count] = key  # place the new key at the end of the tree
    h.count += 1
    percolate_up(h, h.count - 1)
```

Time: $O(\log n)$ (the same argument as for `percolate_down`).

### Destroying a heap

In C, `DestroyHeap` calls `free` on the array and then on the structure. Python's garbage collector releases an object once nothing refers to it, so no manual deallocation is needed. An explicit function is still useful to empty a heap and drop its references immediately:

```python
def destroy_heap(h: Heap | None) -> None:
    if h is None:
        return
    h.array = []
    h.count = 0
    h.capacity = 0
```

Afterwards the caller drops its own reference (`h = None` or `del h`) and Python frees the memory. In a class-based design the same idea is a `clear` method, and `__enter__` / `__exit__` make the heap usable in a `with` block.

### Heapifying the array (BuildHeap)

One way to build a heap is to insert the $n$ items one at a time: $n$ insertions of $O(\log n)$ each cost $O(n \log n)$. If the whole list is already available, the heap can be built in $O(n)$.

**Observation.** Leaves already satisfy the heap property, so it is enough to heapify the **internal** nodes, from the last one back to the root. The last element is at index $n - 1$, so the first node to heapify is its parent, at index $\lfloor n/2 \rfloor - 1$.

![heapify_non_leaf show-in-dark](assets/build_heap_internal_nodes_dark.svg#gh-light-mode-only)
![heapify_non_leaf show-in-light](assets/build_heap_internal_nodes_light.svg#gh-dark-mode-only)

When a node is heapified, both of its subtrees are already heaps, so a single percolate down is enough.

```python
def build_heap(h: Heap, items: Iterable[int]) -> None:
    keys = list(items)
    if len(keys) > h.capacity:
        raise OverflowError("items exceed heap capacity")
    h.array[: len(keys)] = keys
    h.count = len(keys)
    # Leaves are already valid heaps, so start at the parent of the last element
    # and move back to the root.
    for i in range(h.count // 2 - 1, -1, -1):
        percolate_down(h, i)
```

**Time complexity: $O(n)$.** Percolating a node down costs at most its _height_, so the total is the sum of the heights of all nodes. Half of the nodes are leaves (height 0), a quarter have height 1, an eighth height 2, and so on: at most $\lceil n / 2^{h+1} \rceil$ nodes have height $h$, hence

$$T(n) \le \sum_{h=0}^{\lfloor \log_2 n \rfloor} \left\lceil \frac{n}{2^{h+1}} \right\rceil h = O\!\left(n \sum_{h=0}^{\infty} \frac{h}{2^{h}}\right) = O(2n) = O(n)$$

For a perfect tree of $n = 2^{h+1} - 1$ nodes the sum of the heights is exactly $n - h - 1 = n - \log_2(n+1)$ (Problem 10). Intuitively: most nodes are near the bottom and move only a few levels, while the few nodes near the top that can move far are very few.

> **Why not insert one by one?** Repeated insertion percolates _up_, and half of the nodes are at the bottom where the trip is longest, so it costs $O(n \log n)$. Building bottom-up percolates _down_, where the trip is shortest for most nodes.

### Class-based implementation

[`binary_heap.py`](implementation/concepts/binary_heap.py) wraps the same ideas in a class. `BinaryHeap` is a max-heap by default or a min-heap with `max_heap=False`, uses the chapter's ADT names (`peek` = GetMaximum / GetMinimum, `insert`, `pop` = DeleteMax / DeleteMin), and `BinaryHeap(items)` heapifies its input in $O(n)$, which is `BuildHeap`.

| Operation           | Time        |
| ------------------- | ----------- |
| `peek`              | $O(1)$      |
| `insert`            | $O(\log n)$ |
| `pop`               | $O(\log n)$ |
| `BinaryHeap(items)` | $O(n)$      |

---

## 7.7 Heapsort

Heapsort is an **in-place, non-stable** sorting algorithm. It converts the array into a max-heap with `BuildHeap`, then repeatedly swaps the root (the maximum) with the last element of the heap, shrinks the heap by one and percolates the new root down. The maximum of each round lands in its final position at the end of the array, so after $n - 1$ rounds the array is sorted in ascending order. The function sorts the list it is given, in place, and returns nothing, like `list.sort`.

```python
def _max_first(a: T, b: T) -> bool:
    return b < a


def _percolate_down(array: list[T], i: int, size: int, first: Callable[[T, T], bool]) -> None:
    while True:
        best = i
        left, right = left_child_index(i), right_child_index(i)
        if left < size and first(array[left], array[best]):
            best = left
        if right < size and first(array[right], array[best]):
            best = right
        if best == i:
            return
        array[i], array[best] = array[best], array[i]
        i = best


def heapsort(items: list[T]) -> None:
    size = len(items)
    for i in range(size // 2 - 1, -1, -1):  # BuildHeap: a max-heap
        _percolate_down(items, i, size, _max_first)
    for end in range(size - 1, 0, -1):
        items[0], items[end] = items[end], items[0]  # move the maximum to its final place
        _percolate_down(items, 0, end, _max_first)
```

| Phase                                   | Cost                                            |
| --------------------------------------- | ----------------------------------------------- |
| `BuildHeap`                             | $O(n)$                                          |
| $n - 1$ rounds of swap + percolate down | $O(n \log n)$                                   |
| **Total**                               | $O(n \log n)$ in every case, $O(1)$ extra space |

| Algorithm  | Worst case                    | Extra space | Stable | Note                                        |
| ---------- | ----------------------------- | ----------- | ------ | ------------------------------------------- |
| Heapsort   | $O(n \log n)$                 | $O(1)$      | no     | worst case guaranteed, poor cache behaviour |
| Merge sort | $O(n \log n)$                 | $O(n)$      | yes    | needs a second array                        |
| Quicksort  | $O(n^2)$ (avg. $O(n \log n)$) | $O(\log n)$ | no     | usually the fastest in practice             |

Heapsort is a good choice when a hard $O(n \log n)$ bound _and_ constant extra space are both required. Python's own `sorted` and `list.sort` use Timsort, which is stable and faster on real-world data.

---

## 7.8 Priority Queues and Heaps: Problems & Solutions

Each problem has a short name, a one-line statement (**Problem**), the idea, its complexity and the code. Problems that are variants of one task share a file; Problem 31 and Problems 19/20 are separate tasks that reuse the same tools.

| Problems       | Short name                    | File                                                                                   |
| -------------- | ----------------------------- | -------------------------------------------------------------------------------------- |
| 1              | Heap size bounds              | [`p01_heap_size_bounds.py`](implementation/problems/p01_heap_size_bounds.py)           |
| 2, 3, 4, 5     | Sorted traversals of heaps    | [`p02_sorted_traversal.py`](implementation/problems/p02_sorted_traversal.py)           |
| 6              | Heap height                   | [`p06_heap_height.py`](implementation/problems/p06_heap_height.py)                     |
| 7              | Max in a min-heap             | [`p07_max_in_min_heap.py`](implementation/problems/p07_max_in_min_heap.py)             |
| 8, 9           | Delete arbitrary element      | [`p08_delete_arbitrary.py`](implementation/problems/p08_delete_arbitrary.py)           |
| 10             | Sum of node heights           | [`p10_sum_of_heights.py`](implementation/problems/p10_sum_of_heights.py)               |
| 11             | Elements less than k          | [`p11_elements_less_than_k.py`](implementation/problems/p11_elements_less_than_k.py)   |
| 12, 13, 14, 32 | Merge heaps / mergeable heaps | [`p12_merge_heaps.py`](implementation/problems/p12_merge_heaps.py)                     |
| 15, 16         | k-th smallest in a min-heap   | [`p15_kth_smallest.py`](implementation/problems/p15_kth_smallest.py)                   |
| 17, 18         | k largest in a max-heap       | [`p17_k_largest.py`](implementation/problems/p17_k_largest.py)                         |
| 19             | Stack with a heap             | [`p19_stack_with_heap.py`](implementation/problems/p19_stack_with_heap.py)             |
| 20             | Queue with a heap             | [`p20_queue_with_heap.py`](implementation/problems/p20_queue_with_heap.py)             |
| 21             | Top 10 of billions            | [`p21_top_k_stream.py`](implementation/problems/p21_top_k_stream.py)                   |
| 22, 23, 24     | Merge k sorted lists          | [`p22_merge_k_sorted.py`](implementation/problems/p22_merge_k_sorted.py)               |
| 25             | Largest n pair sums           | [`p25_largest_n_pairs.py`](implementation/problems/p25_largest_n_pairs.py)             |
| 26             | Min-max heap                  | [`p26_min_max_heap.py`](implementation/problems/p26_min_max_heap.py)                   |
| 27, 33         | Running median                | [`p27_running_median.py`](implementation/problems/p27_running_median.py)               |
| 28, 29, 30     | Sliding window maximum        | [`p28_sliding_window_max.py`](implementation/problems/p28_sliding_window_max.py)       |
| 31             | Withdraw middle priority      | [`p31_middle_priority_queue.py`](implementation/problems/p31_middle_priority_queue.py) |
| 34             | 3-ary heap insertions         | [`p34_d_ary_insert.py`](implementation/problems/p34_d_ary_insert.py)                   |
| 35             | Max depth of 9                | [`p35_max_depth_in_min_heap.py`](implementation/problems/p35_max_depth_in_min_heap.py) |
| 36             | d-ary heap indexing           | [`p36_d_ary_indexing.py`](implementation/problems/p36_d_ary_indexing.py)               |

---

### 1. Heap Size Bounds

**Problem:** What are the minimum and maximum numbers of elements in a heap of height $h$ (root at height 0)?
**File:** [`p01_heap_size_bounds.py`](implementation/problems/p01_heap_size_bounds.py)

The **minimum** occurs when the last level holds a single element and all levels above it are full:

$$\text{Minimum} = (2^h - 1) + 1 = 2^h$$

The **maximum** occurs when every level up to $h$ is full:

$$\text{Maximum} = \sum_{i=0}^{h} 2^i = 2^{h+1} - 1$$

```python
def heap_element_bounds(h: int) -> tuple[int, int]:
    if h < 0:
        raise ValueError("height must be non-negative")
    return 2**h, 2 ** (h + 1) - 1
```

---

### 2. Sorted Preorder (Min-Heap)

**Problem:** Is there a min-heap with seven distinct elements whose PreOrder traversal lists them in ascending order?
**File:** [`p02_sorted_traversal.py`](implementation/problems/p02_sorted_traversal.py) (also solves Problems 3, 4 and 5)

![binary_tree_root_1 show-in-dark](assets/p02_min_heap_sorted_preorder_dark.svg#gh-light-mode-only)
![binary_tree_root_1 show-in-light](assets/p02_min_heap_sorted_preorder_light.svg#gh-dark-mode-only)

**Yes.** Every parent is smaller than its children, and the left subtree holds smaller values than the right one. The heap `[1, 2, 5, 3, 4, 6, 7]` above has the PreOrder traversal $1\ 2\ 3\ 4\ 5\ 6\ 7$. Rather than only asserting the answer, `find_heap_with_sorted_traversal` (shown under Problem 5) decides it by searching every arrangement of the seven elements.

```python
def preorder(heap: Sequence[T]) -> list[T]:
    out: list[T] = []

    def visit(i: int) -> None:
        if i < len(heap):
            out.append(heap[i])
            visit(2 * i + 1)
            visit(2 * i + 2)

    visit(0)
    return out


def is_min_heap(array: Sequence[int]) -> bool:
    return all(array[(i - 1) // 2] <= array[i] for i in range(1, len(array)))
```

### 3. Sorted Preorder (Max-Heap)

**Problem:** The same question for a max-heap and descending order.

![binary_tree_root_7 show-in-dark](assets/p03_max_heap_sorted_preorder_dark.svg#gh-light-mode-only)
![binary_tree_root_7 show-in-light](assets/p03_max_heap_sorted_preorder_light.svg#gh-dark-mode-only)

**Yes.** Each parent is larger than its children and the left child is larger than the right one: the heap `[7, 6, 3, 5, 4, 2, 1]` above has the PreOrder traversal $7\ 6\ 5\ 4\ 3\ 2\ 1$.

```python
def is_max_heap(array: Sequence[int]) -> bool:
    return all(array[(i - 1) // 2] >= array[i] for i in range(1, len(array)))
```

### 4. Sorted Inorder

**Problem:** Can the InOrder traversal of a min-heap or a max-heap be sorted?

**No.** An InOrder traversal visits the root _between_ its two subtrees. But the root of a min-heap is the overall minimum, which must come **first** in ascending order (or **last** in descending order); with at least three elements the root has both a left and a right subtree, so it can be neither first nor last. The same holds for a max-heap. The exhaustive search confirms it: for seven elements no arrangement of either kind of heap has a sorted InOrder traversal, in either direction.

```python
def inorder(heap: Sequence[T]) -> list[T]:
    out: list[T] = []

    def visit(i: int) -> None:
        if i < len(heap):
            visit(2 * i + 1)
            out.append(heap[i])
            visit(2 * i + 2)

    visit(0)
    return out
```

### 5. Sorted Postorder

**Problem:** Can the PostOrder traversal of a min-heap or a max-heap be sorted?

![two_trees_root show-in-dark](assets/p05_sorted_postorder_heaps_dark.svg#gh-light-mode-only)
![two_trees_root show-in-light](assets/p05_sorted_postorder_heaps_light.svg#gh-dark-mode-only)

**Yes, in one direction.** PostOrder (left, right, root) visits the root **last**, which matches the global maximum of a max-heap (ascending order) and the global minimum of a min-heap (descending order). In the figure the left max-heap has the PostOrder $1\ 2\ 3\ 4\ 5\ 6\ 7$ and the right min-heap has $6\ 7\ 5\ 4\ 3\ 2\ 1$. The other combinations (max-heap descending, min-heap ascending) are impossible, since the root would have to come first.

The search function answers all four of Problems 2-5, for example `find_heap_with_sorted_traversal(7, "postorder", max_heap=True, ascending=True)`.

```python
def postorder(heap: Sequence[T]) -> list[T]:
    out: list[T] = []

    def visit(i: int) -> None:
        if i < len(heap):
            visit(2 * i + 1)
            visit(2 * i + 2)
            out.append(heap[i])

    visit(0)
    return out


_TRAVERSALS: dict[str, Callable[[Sequence[int]], list[int]]] = {
    "preorder": preorder,
    "inorder": inorder,
    "postorder": postorder,
}


def find_heap_with_sorted_traversal(
    n: int, traversal: Traversal, *, max_heap: bool, ascending: bool
) -> list[int] | None:
    if not 0 <= n <= 8:
        raise ValueError("n must be between 0 and 8")
    walk = _TRAVERSALS[traversal]
    for arrangement in permutations(range(1, n + 1)):
        heap = list(arrangement)
        if not (is_max_heap(heap) if max_heap else is_min_heap(heap)):
            continue
        sequence = walk(heap)
        if sequence == sorted(sequence, reverse=not ascending):
            return heap
    return None
```

---

### 6. Heap Height

**Problem:** What is the height of a heap with $n$ elements?
**File:** [`p06_heap_height.py`](implementation/problems/p06_heap_height.py)

A heap is a complete binary tree, so with the bounds of Problem 1:

$$2^h \le n \le 2^{h+1} - 1 < 2^{h+1}$$

Taking base-2 logarithms:

$$h \le \log_2 n < h + 1 \implies h = \lfloor \log_2 n \rfloor$$

The code uses `int.bit_length` instead of a floating-point `log2`; it is exact for every $n$.

```python
def heap_height(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    return n.bit_length() - 1
```

---

### 7. Max in a Min-Heap

**Problem:** Find the maximum element of a min-heap stored in an array.
**File:** [`p07_max_in_min_heap.py`](implementation/problems/p07_max_in_min_heap.py)

![min_heap_dashed show-in-dark](assets/p07_min_heap_leaves_dark.svg#gh-light-mode-only)
![min_heap_dashed show-in-light](assets/p07_min_heap_leaves_light.svg#gh-dark-mode-only)

In a min-heap every internal node is at most as large as its children, so the maximum must be a **leaf**. With $n$ elements the leaves occupy the indices $\lfloor n/2 \rfloor \dots n - 1$, so only half of the array has to be scanned: $O(n)$ time. This cannot be improved asymptotically: about half of the elements are leaves, any of them can be the maximum, and no comparison with other leaves is ever implied, so every leaf must be inspected.

```python
def max_in_min_heap(heap: Sequence[float]) -> float:
    if not heap:
        raise ValueError("an empty heap has no maximum")
    return max(heap[len(heap) // 2 :])
```

---

### 8. Delete Arbitrary Key

**Problem:** Delete the element with key $x$ from a min-heap.
**File:** [`p08_delete_arbitrary.py`](implementation/problems/p08_delete_arbitrary.py) (also solves Problem 9)

A heap has no search structure, so first find the key in $O(n)$ time. Then delete by index as in Problem 9. Overall $O(n)$.

```python
def delete_key(heap: list[T], key: T) -> bool:
    for index, value in enumerate(heap):
        if not (value < key) and not (key < value):  # equal, using only ``<``
            delete_at(heap, index)
            return True
    return False
```

### 9. Delete at Index

**Problem:** Delete the element at a given index $i$ of a min-heap.

Copy the last element into `array[i]`, shrink the heap and repair it. The moved element comes from a _different subtree_, so it may be too **small** for its new parent (percolate **up**) or too **large** for its new children (percolate **down**); only one of the two is ever needed, but both must be considered, because percolating down alone would leave the heap invalid when the moved key is smaller than the parent of position $i$. $O(\log n)$. The function deletes in place and returns the removed value.

```python
def _percolate_up(heap: list[T], i: int) -> None:
    item = heap[i]
    while i > 0 and item < heap[(i - 1) // 2]:
        heap[i] = heap[(i - 1) // 2]
        i = (i - 1) // 2
    heap[i] = item


def _percolate_down(heap: list[T], i: int) -> None:
    size = len(heap)
    while True:
        smallest = i
        left, right = 2 * i + 1, 2 * i + 2
        if left < size and heap[left] < heap[smallest]:
            smallest = left
        if right < size and heap[right] < heap[smallest]:
            smallest = right
        if smallest == i:
            return
        heap[i], heap[smallest] = heap[smallest], heap[i]
        i = smallest


def delete_at(heap: list[T], index: int) -> T:
    if not 0 <= index < len(heap):
        raise IndexError("heap index out of range")
    removed = heap[index]
    last = heap.pop()
    if index < len(heap):  # the removed element was not the last one
        heap[index] = last
        if index > 0 and last < heap[(index - 1) // 2]:
            _percolate_up(heap, index)
        else:
            _percolate_down(heap, index)
    return removed
```

---

### 10. Sum of Node Heights

**Problem:** Compute the sum of the heights of all nodes of a complete binary tree.
**File:** [`p10_sum_of_heights.py`](implementation/problems/p10_sum_of_heights.py)

In a perfect tree of height $h$ with $n = 2^{h+1} - 1$ nodes there are $2^i$ nodes on level $i$, each of height $h - i$:

$$S = \sum_{i=0}^{h} 2^i (h - i) = 2^{h+1} - 1 - (h + 1) = n - h - 1 = O(n)$$

This is why `BuildHeap` is linear. For a complete tree of **any** size $n$ the sum is $n$ minus the number of 1 bits of $n$ (`n - n.bit_count()`), which is always below $n$; for $n = 2^{h+1} - 1$ it gives back $n - h - 1$. The file verifies the formulas against a direct computation.

```python
def sum_of_node_heights(h: int) -> int:
    if h < 0:
        raise ValueError("height must be non-negative")
    n: int = 2 ** (h + 1) - 1
    return n - h - 1


def sum_of_heights(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    return n - n.bit_count()


def sum_of_heights_by_definition(n: int) -> int:
    heights = [0] * n
    for i in range(n - 1, -1, -1):  # children have larger indices than their parent
        left, right = 2 * i + 1, 2 * i + 2
        best = -1
        if left < n:
            best = max(best, heights[left])
        if right < n:
            best = max(best, heights[right])
        heights[i] = best + 1
    return sum(heights)
```

---

### 11. Elements Less Than k

**Problem:** Report all elements of a min-heap that are less than $k$.
**File:** [`p11_elements_less_than_k.py`](implementation/problems/p11_elements_less_than_k.py)

Walk the tree in PreOrder from the root. If a node is $< k$, record it and visit both children; if it is $\ge k$, stop: its whole subtree is $\ge k$ because children are never smaller than their parent. Only the reported elements and their children are examined, so the cost is $O(m)$ for $m$ reported elements. The implementation uses an explicit stack.

```python
def elements_less_than(heap: Sequence[float], k: float) -> list[float]:
    result: list[float] = []
    stack = [0]
    while stack:
        i = stack.pop()
        if i >= len(heap) or heap[i] >= k:
            continue
        result.append(heap[i])
        stack.append(2 * i + 2)  # pushed first, so the left subtree is visited first
        stack.append(2 * i + 1)
    return result
```

---

### 12. Merge Heaps (Naive)

**Problem:** Merge two binary max-heaps $A$ and $B$ of sizes $m$ and $n$.
**File:** [`p12_merge_heaps.py`](implementation/problems/p12_merge_heaps.py) (also solves Problems 13, 14 and 32)

Insert the elements of both heaps one by one into a new heap: $O((m+n) \log(m+n))$. The inputs are left unchanged.

```python
def _percolate_up(heap: list[T], i: int) -> None:
    item = heap[i]
    while i > 0 and heap[(i - 1) // 2] < item:
        heap[i] = heap[(i - 1) // 2]
        i = (i - 1) // 2
    heap[i] = item


def naive_merge_max_heaps(a: Sequence[T], b: Sequence[T]) -> list[T]:
    merged: list[T] = []
    for item in (*a, *b):
        merged.append(item)
        _percolate_up(merged, len(merged) - 1)
    return merged
```

### 13. Merge Heaps (Linear)

**Problem:** Merge the two max-heaps in linear time.

Concatenate the two arrays and run `BuildHeap` on the result: $O(m + n)$.

```python
def _percolate_down(heap: list[T], i: int) -> None:
    size = len(heap)
    while True:
        largest = i
        left, right = 2 * i + 1, 2 * i + 2
        if left < size and heap[largest] < heap[left]:
            largest = left
        if right < size and heap[largest] < heap[right]:
            largest = right
        if largest == i:
            return
        heap[i], heap[largest] = heap[largest], heap[i]
        i = largest


def efficient_merge_max_heaps(a: Sequence[T], b: Sequence[T]) -> list[T]:
    merged = [*a, *b]
    for i in range(len(merged) // 2 - 1, -1, -1):
        _percolate_down(merged, i)
    return merged
```

### 14. Merge Heaps (Advanced)

**Problem:** Can the merge be faster than linear?

Array-based heaps need $\Theta(m + n)$, since the elements must be physically combined. A **binomial heap** merges in $O(\log n)$ by representing the heap as a _list of binomial trees_, at most one per degree. A binomial tree of degree $k$ has exactly $2^k$ nodes, so a heap of $n$ elements has one tree for every 1 bit of the binary number $n$:

![binomial_trees show-in-dark](assets/p14_binomial_trees_dark.svg#gh-light-mode-only)
![binomial_trees show-in-light](assets/p14_binomial_trees_light.svg#gh-dark-mode-only)

**Merging is binary addition.** Add the two tree lists degree by degree: where two trees of the same degree meet, _link_ them into one tree of the next degree (the larger root stays on top for a max-heap; the other root becomes its last child). The link is the carry. There are $O(\log n)$ degrees, so `merge` is $O(\log n)$. `insert` is a merge with a one-node heap ($O(\log n)$ worst case, $O(1)$ amortised, like incrementing a counter), and `pop` removes the best root and merges its children, which are themselves binomial trees of degrees $0 \dots k-1$, back in: $O(\log n)$. The implementation keeps the trees in a list indexed by degree.

```python
class _Tree(Generic[T]):
    __slots__ = ("children", "key")

    def __init__(self, key: T) -> None:
        self.key = key
        self.children: list[_Tree[T]] = []


class BinomialHeap(Generic[T]):
    def __init__(self, items: Iterable[T] = (), *, max_heap: bool = True) -> None:
        self._max_heap = max_heap
        self._trees: list[_Tree[T] | None] = []  # index = degree
        self._size = 0
        for item in items:
            self.insert(item)

    def __len__(self) -> int:
        return self._size

    def _first(self, a: T, b: T) -> bool:
        return a > b if self._max_heap else a < b

    def _link(self, a: _Tree[T], b: _Tree[T]) -> _Tree[T]:
        if self._first(b.key, a.key):
            a, b = b, a
        a.children.append(b)
        return a

    def _union(self, a: list[_Tree[T] | None], b: list[_Tree[T] | None]) -> list[_Tree[T] | None]:
        result: list[_Tree[T] | None] = []
        carry: _Tree[T] | None = None
        for degree in range(max(len(a), len(b)) + 1):
            present = [
                tree
                for tree in (
                    a[degree] if degree < len(a) else None,
                    b[degree] if degree < len(b) else None,
                    carry,
                )
                if tree is not None
            ]
            carry = None
            if len(present) == 1:
                result.append(present[0])
            elif len(present) == 2:
                result.append(None)
                carry = self._link(present[0], present[1])
            elif len(present) == 3:
                result.append(present[0])
                carry = self._link(present[1], present[2])
            else:
                result.append(None)
        while result and result[-1] is None:
            result.pop()
        return result

    def insert(self, key: T) -> None:
        self._trees = self._union(self._trees, [_Tree(key)])
        self._size += 1

    def merge(self, other: BinomialHeap[T]) -> None:
        if other._max_heap != self._max_heap:
            raise ValueError("cannot merge a min-heap with a max-heap")
        self._trees = self._union(self._trees, other._trees)
        self._size += other._size
        other._trees, other._size = [], 0

    def _best_degree(self) -> int:
        best = -1
        for degree, tree in enumerate(self._trees):
            if tree is not None and (best < 0 or self._first(tree.key, self._trees[best].key)):
                best = degree
        return best

    def peek(self) -> T:
        if not self._size:
            raise IndexError("peek at an empty heap")
        return self._trees[self._best_degree()].key

    def pop(self) -> T:
        if not self._size:
            raise IndexError("pop from an empty heap")
        degree = self._best_degree()
        tree = self._trees[degree]
        self._trees[degree] = None
        self._trees = self._union(self._trees, list(tree.children))
        self._size -= 1
        return tree.key
```

---

### 15. k-th Smallest (Naive)

**Problem:** Find the $k$-th smallest element of a min-heap (without modifying it).
**File:** [`p15_kth_smallest.py`](implementation/problems/p15_kth_smallest.py) (also solves Problem 16)

Run `DeleteMin` $k$ times on a copy: $O(k \log n)$. `ValueError` unless $1 \le k \le n$.

```python
def kth_smallest_naive(min_heap: Sequence[T], k: int) -> T:
    _check_rank(k, len(min_heap))
    work = list(min_heap)  # a copy that can be consumed
    value = work[0]
    for _ in range(k):
        value = heapq.heappop(work)
    return value
```

### 16. k-th Smallest (Efficient)

**Problem:** Do it in $O(k \log k)$ time, independent of $n$.

Keep an auxiliary min-heap $H_{aux}$ of `(value, index)` pairs, initially holding only the root of $H_{orig}$. In each of the $k$ rounds, remove the smallest pair from $H_{aux}$ and insert its two children from $H_{orig}$. The $k$-th removed value is the answer. A node's children are never smaller than the node, so the next smallest element is always among the candidates. $H_{aux}$ never holds more than $k + 1$ pairs, so each round is $O(\log k)$.

```python
def kth_smallest_efficient(min_heap: Sequence[T], k: int) -> T:
    _check_rank(k, len(min_heap))
    candidates = [(min_heap[0], 0)]
    value = min_heap[0]
    for _ in range(k):
        value, index = heapq.heappop(candidates)
        for child in (2 * index + 1, 2 * index + 2):
            if child < len(min_heap):
                heapq.heappush(candidates, (min_heap[child], child))
    return value
```

---

### 17. k Largest (Naive)

**Problem:** Find the $k$ largest elements of a max-heap.
**File:** [`p17_k_largest.py`](implementation/problems/p17_k_largest.py) (also solves Problem 18)

Run `DeleteMax` $k$ times (on a copy): $O(k \log n)$.

```python
def _percolate_down_max(heap: list[T], i: int) -> None:
    size = len(heap)
    while True:
        largest = i
        left, right = 2 * i + 1, 2 * i + 2
        if left < size and heap[largest] < heap[left]:
            largest = left
        if right < size and heap[largest] < heap[right]:
            largest = right
        if largest == i:
            return
        heap[i], heap[largest] = heap[largest], heap[i]
        i = largest


def k_largest_naive(max_heap: Sequence[T], k: int) -> list[T]:
    work = list(max_heap)
    result: list[T] = []
    for _ in range(max(0, min(k, len(work)))):
        result.append(work[0])
        last = work.pop()
        if work:
            work[0] = last
            _percolate_down_max(work, 0)
    return result
```

### 18. k Largest (Efficient)

**Problem:** An alternative in $O(k \log k)$?

The mirror image of Problem 16: an auxiliary **max**-heap of candidates, starting with the root, never modifying the original. (`heapq` is a min-heap, so the values are negated.)

```python
def k_largest_efficient(max_heap: Sequence[float], k: int) -> list[float]:
    if k <= 0 or not max_heap:
        return []
    candidates = [(-max_heap[0], 0)]  # negated values turn heapq into a max-heap
    result: list[float] = []
    for _ in range(min(k, len(max_heap))):
        negated, index = heapq.heappop(candidates)
        result.append(-negated)
        for child in (2 * index + 1, 2 * index + 2):
            if child < len(max_heap):
                heapq.heappush(candidates, (-max_heap[child], child))
    return result
```

---

### 19. Stack with a Heap

**Problem:** Implement a stack (LIFO) with a priority queue.
**File:** [`p19_stack_with_heap.py`](implementation/problems/p19_stack_with_heap.py)

Use a min-heap and a counter `c` starting at 0 that **decreases** with every push. `Push` inserts the element with key `c` and decrements `c`; `Pop` is `DeleteMin`. The most recent push has the smallest key and leaves first. Popping an empty stack raises `IndexError`. Both operations are $O(\log n)$ (an array stack does them in $O(1)$; this shows how general a priority queue is).

```python
@dataclass(order=True)
class _Entry(Generic[T]):
    priority: int
    data: T = field(compare=False)


class StackWithHeap(Generic[T]):
    def __init__(self) -> None:
        self._priority = 0
        self._heap: list[_Entry[T]] = []

    def __len__(self) -> int:
        return len(self._heap)

    def push(self, data: T) -> None:
        heapq.heappush(self._heap, _Entry(self._priority, data))
        self._priority -= 1  # later pushes get smaller keys

    def pop(self) -> T:
        if not self._heap:
            raise IndexError("pop from empty stack")
        return heapq.heappop(self._heap).data
```

---

### 20. Queue with a Heap

**Problem:** Implement a queue (FIFO) with a priority queue.
**File:** [`p20_queue_with_heap.py`](implementation/problems/p20_queue_with_heap.py)

The same idea with a counter that **increases**: `EnQueue` inserts the element with key `c` and increments `c`; `DeQueue` is `DeleteMin`. The oldest element has the smallest key.

```python
@dataclass(order=True)
class _Entry(Generic[T]):
    priority: int
    data: T = field(compare=False)


class QueueWithHeap(Generic[T]):
    def __init__(self) -> None:
        self._priority = 0
        self._heap: list[_Entry[T]] = []

    def __len__(self) -> int:
        return len(self._heap)

    def enqueue(self, data: T) -> None:
        heapq.heappush(self._heap, _Entry(self._priority, data))
        self._priority += 1  # later arrivals get larger keys

    def dequeue(self) -> T:
        if not self._heap:
            raise IndexError("dequeue from empty queue")
        return heapq.heappop(self._heap).data
```

---

### 21. Top 10 of Billions

**Problem:** Find the 10 largest numbers in a stream or file with billions of numbers.
**File:** [`p21_top_k_stream.py`](implementation/problems/p21_top_k_stream.py)

Keep a **min**-heap of capacity 10 (the ten largest so far). While it has fewer than 10 elements, insert; afterwards a new number $x$ matters only if $x >$ the root (the smallest of the ten): replace the root with $x$ and heapify down. Each of the $n$ numbers costs $O(\log 10)$, so $O(n \log k) = O(n)$ for constant $k$, with $O(k)$ memory and a **single pass**. The function takes $k$ as a parameter and reads its input once, so the input can be a generator or a file.

```python
def top_k_largest(stream: Iterable[float], k: int = 10) -> list[float]:
    if k < 1:
        raise ValueError("k must be at least 1")
    smallest_of_the_largest: list[float] = []
    for number in stream:
        if len(smallest_of_the_largest) < k:
            heapq.heappush(smallest_of_the_largest, number)
        elif number > smallest_of_the_largest[0]:
            heapq.heapreplace(smallest_of_the_largest, number)
    return sorted(smallest_of_the_largest, reverse=True)
```

---

### 22. Merge k Lists (Naive)

**Problem:** Merge $k$ sorted lists with $n$ elements in total.
**File:** [`p22_merge_k_sorted.py`](implementation/problems/p22_merge_k_sorted.py) (also solves Problems 23 and 24)

Merge the first list with the second, the result with the third, and so on. The growing result is re-read every time: $O(nk)$.

```python
def _merge_two(a: Sequence[T], b: Sequence[T]) -> list[T]:
    result: list[T] = []
    i = j = 0
    while i < len(a) and j < len(b):
        if b[j] < a[i]:
            result.append(b[j])
            j += 1
        else:
            result.append(a[i])
            i += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result


def merge_k_sorted_naive(lists: Sequence[Sequence[T]]) -> list[T]:
    result: list[T] = []
    for current in lists:
        result = _merge_two(result, current)
    return result
```

### 23. Merge k Lists (Divide and Conquer)

**Problem:** Do better than $O(nk)$.

Pair up the lists and merge each pair, then pair up the results, like a tournament: $\log k$ rounds of $O(n)$ work each, so $O(n \log k)$.

```python
def _merge_range(lists: Sequence[Sequence[T]], low: int, high: int) -> list[T]:
    if high - low == 0:
        return []
    if high - low == 1:
        return list(lists[low])
    middle = (low + high) // 2
    return _merge_two(_merge_range(lists, low, middle), _merge_range(lists, middle, high))


def merge_k_sorted_divide_and_conquer(lists: Sequence[Sequence[T]]) -> list[T]:
    return _merge_range(lists, 0, len(lists))
```

### 24. Merge k Lists (Heap)

**Problem:** Solve it with a min-heap.

Keep a min-heap of `(value, list index, element index)` holding the current head of every non-empty list. Repeatedly remove the smallest, append its value to the output and insert the next element of the same list. $O(n \log k)$ time and $O(k)$ extra space (this is what `heapq.merge` does lazily).

```python
def merge_k_sorted_heap(lists: Sequence[Sequence[T]]) -> list[T]:
    heads = [(current[0], index, 0) for index, current in enumerate(lists) if len(current) > 0]
    heapq.heapify(heads)
    result: list[T] = []
    while heads:
        value, list_index, element_index = heapq.heappop(heads)
        result.append(value)
        following = element_index + 1
        if following < len(lists[list_index]):
            heapq.heappush(heads, (lists[list_index][following], list_index, following))
    return result
```

---

### 25. Largest n Pair Sums

**Problem:** Given arrays $A$ and $B$ of $n$ numbers each, find the $n$ largest sums $A[i] + B[j]$.
**File:** [`p25_largest_n_pairs.py`](implementation/problems/p25_largest_n_pairs.py)

Sort both arrays in descending order: the largest sum is $A[0] + B[0]$, and after the pair $(i, j)$ the next candidates are $(i+1, j)$ and $(i, j+1)$. A max-heap of candidate `(sum, i, j)` tuples yields the sums in order; a `seen` set prevents a pair from being queued twice. Sorting is $O(n \log n)$ and the $n$ rounds are $O(n \log n)$, instead of $O(n^2 \log n)$ for sorting all $n^2$ sums. Arrays of different lengths raise `ValueError`.

```python
def largest_n_pairs(a: Sequence[float], b: Sequence[float]) -> list[float]:
    n = len(a)
    if len(b) != n:
        raise ValueError("both arrays must have the same length")
    if n == 0:
        return []
    a_desc = sorted(a, reverse=True)
    b_desc = sorted(b, reverse=True)
    candidates = [(-(a_desc[0] + b_desc[0]), 0, 0)]
    seen = {(0, 0)}
    result: list[float] = []
    for _ in range(n):
        negated_sum, i, j = heapq.heappop(candidates)
        result.append(-negated_sum)
        for next_i, next_j in ((i + 1, j), (i, j + 1)):
            if next_i < n and next_j < n and (next_i, next_j) not in seen:
                seen.add((next_i, next_j))
                heapq.heappush(candidates, (-(a_desc[next_i] + b_desc[next_j]), next_i, next_j))
    return result
```

---

### 26. Min-Max Heap

**Problem:** Design a structure with $O(1)$ `FindMin` and `FindMax` and $O(\log n)$ `Insert`, `DeleteMin` and `DeleteMax`.
**File:** [`p26_min_max_heap.py`](implementation/problems/p26_min_max_heap.py)

**Single-array min-max heap.** A complete binary tree whose levels alternate between _min levels_ (the root, level 2, ...) and _max levels_ (levels 1, 3, ...). A node on a min level is the smallest key of its subtree, a node on a max level the largest. So the minimum is the root and the maximum is the larger of the root's two children. `insert` appends the key and pushes it up: compare it with its parent, then with grandparents on levels of the same kind. A deletion moves the last key into the hole and pushes it down, comparing with children _and grandchildren_. Every update follows one root-to-leaf path: $O(\log n)$, with no extra memory.

```python
class MinMaxHeap:
    def __init__(self, items: Iterable[float] = ()) -> None:
        self._a: list[float] = []
        for item in items:
            self.insert(item)

    def __len__(self) -> int:
        return len(self._a)

    def as_list(self) -> list[float]:
        return list(self._a)

    @staticmethod
    def _is_min_level(i: int) -> bool:
        return (i + 1).bit_length() % 2 == 1  # level 0 (the root) is a min level

    def find_min(self) -> float:
        if not self._a:
            raise IndexError("find_min from an empty heap")
        return self._a[0]

    def find_max(self) -> float:
        if not self._a:
            raise IndexError("find_max from an empty heap")
        return self._a[self._max_index()]

    def _max_index(self) -> int:
        if len(self._a) == 1:
            return 0
        if len(self._a) == 2:
            return 1
        return 1 if self._a[1] >= self._a[2] else 2

    def insert(self, key: float) -> None:
        self._a.append(key)
        self._push_up(len(self._a) - 1)

    def delete_min(self) -> float:
        if not self._a:
            raise IndexError("delete_min from an empty heap")
        return self._remove(0)

    def delete_max(self) -> float:
        if not self._a:
            raise IndexError("delete_max from an empty heap")
        return self._remove(self._max_index())

    def _remove(self, i: int) -> float:
        a = self._a
        removed = a[i]
        last = a.pop()
        if i < len(a):
            a[i] = last
            self._push_down(i)
        return removed

    def _push_up(self, i: int) -> None:
        a = self._a
        if i == 0:
            return
        parent = (i - 1) // 2
        if self._is_min_level(i):
            if a[i] > a[parent]:
                a[i], a[parent] = a[parent], a[i]
                self._push_up_levels(parent, larger=True)
            else:
                self._push_up_levels(i, larger=False)
        else:
            if a[i] < a[parent]:
                a[i], a[parent] = a[parent], a[i]
                self._push_up_levels(parent, larger=False)
            else:
                self._push_up_levels(i, larger=True)

    def _push_up_levels(self, i: int, larger: bool) -> None:
        a = self._a
        while i >= 3:
            grandparent = ((i - 1) // 2 - 1) // 2
            if (a[i] > a[grandparent]) if larger else (a[i] < a[grandparent]):
                a[i], a[grandparent] = a[grandparent], a[i]
                i = grandparent
            else:
                break

    def _push_down(self, i: int) -> None:
        a, n = self._a, len(self._a)
        smallest_wanted = self._is_min_level(i)
        while True:
            first = 2 * i + 1
            nearby = (first, first + 1, 4 * i + 3, 4 * i + 4, 4 * i + 5, 4 * i + 6)
            family = [c for c in nearby if c < n]  # children and grandchildren
            if not family:
                return
            choose = min if smallest_wanted else max
            pick = choose(family, key=lambda c: a[c])
            better = (a[pick] < a[i]) if smallest_wanted else (a[pick] > a[i])
            if pick >= 4 * i + 3:  # a grandchild
                if not better:
                    return
                a[pick], a[i] = a[i], a[pick]
                parent = (pick - 1) // 2
                if (a[pick] > a[parent]) if smallest_wanted else (a[pick] < a[parent]):
                    a[pick], a[parent] = a[parent], a[pick]
                i = pick
            else:  # a child: after the swap the subtree below is already valid
                if better:
                    a[pick], a[i] = a[i], a[pick]
                return
```

**Dual heaps.** The alternative is a min-heap and a max-heap holding the same elements. Instead of pointers between the two copies of an element, every element gets an id, and a set of live ids lets each heap lazily discard entries deleted through the other one: $O(\log n)$ amortised, but twice the memory.

```python
class DualMinMaxHeap:
    def __init__(self) -> None:
        self._min_heap: list[tuple[float, int]] = []  # (value, id)
        self._max_heap: list[tuple[float, int]] = []  # (-value, id)
        self._live: set[int] = set()
        self._ids = itertools.count()

    def __len__(self) -> int:
        return len(self._live)

    def insert(self, value: float) -> None:
        uid = next(self._ids)
        heapq.heappush(self._min_heap, (value, uid))
        heapq.heappush(self._max_heap, (-value, uid))
        self._live.add(uid)

    def _discard_dead(self, heap: list[tuple[float, int]]) -> None:
        while heap and heap[0][1] not in self._live:
            heapq.heappop(heap)

    def find_min(self) -> float:
        self._discard_dead(self._min_heap)
        if not self._min_heap:
            raise IndexError("find_min from empty heap")
        return self._min_heap[0][0]

    def find_max(self) -> float:
        self._discard_dead(self._max_heap)
        if not self._max_heap:
            raise IndexError("find_max from empty heap")
        return -self._max_heap[0][0]

    def delete_min(self) -> float:
        self._discard_dead(self._min_heap)
        if not self._min_heap:
            raise IndexError("delete_min from empty heap")
        value, uid = heapq.heappop(self._min_heap)
        self._live.discard(uid)
        return value

    def delete_max(self) -> float:
        self._discard_dead(self._max_heap)
        if not self._max_heap:
            raise IndexError("delete_max from empty heap")
        negated, uid = heapq.heappop(self._max_heap)
        self._live.discard(uid)
        return -negated
```

---

### 27. Running Median

**Problem:** Numbers arrive one at a time. Report the median of all numbers so far after each arrival.
**File:** [`p27_running_median.py`](implementation/problems/p27_running_median.py) (also solves Problem 33)

Keep the smaller half in a **max**-heap (`lower`) and the larger half in a **min**-heap (`upper`), with sizes equal or `lower` one larger. After each insertion move one root across if the sizes drift. The median is the root of `lower` (odd count) or the average of both roots (even count): $O(1)$ lookup and $O(\log n)$ insertion. `median` raises `IndexError` before any number has arrived.

```python
class _TwoHeaps:
    def __init__(self) -> None:
        self._lower: list[float] = []  # negated values: a max-heap
        self._upper: list[float] = []  # a min-heap

    def __len__(self) -> int:
        return len(self._lower) + len(self._upper)

    def insert(self, value: float) -> None:
        if not self._lower or value <= -self._lower[0]:
            heapq.heappush(self._lower, -value)
        else:
            heapq.heappush(self._upper, value)
        self._rebalance()

    def _rebalance(self) -> None:
        if len(self._lower) > len(self._upper) + 1:
            heapq.heappush(self._upper, -heapq.heappop(self._lower))
        elif len(self._upper) > len(self._lower):
            heapq.heappush(self._lower, -heapq.heappop(self._upper))


class RunningMedian(_TwoHeaps):
    def median(self) -> float:
        if not self._lower:
            raise IndexError("median of an empty stream")
        if len(self._lower) > len(self._upper):
            return float(-self._lower[0])
        return (-self._lower[0] + self._upper[0]) / 2.0
```

---

### 28. Sliding Window Max (Naive)

**Problem:** Report the **maximum** of every window of $w$ consecutive elements of an array of $n$ elements. (The original title said "maximum sum"; the task is the maximum of each window.) A window size outside $1 \dots n$ raises `ValueError`.
**File:** [`p28_sliding_window_max.py`](implementation/problems/p28_sliding_window_max.py) (also solves Problems 29 and 30)

Scan all $w$ elements of each of the $n - w + 1$ windows: $O(nw)$.

```python
def _validate(values: Sequence[float], window: int) -> None:
    if window < 1:
        raise ValueError("window must be at least 1")
    if window > len(values):
        raise ValueError("window cannot be larger than the input")


def sliding_window_max_naive(values: Sequence[float], window: int) -> list[float]:
    _validate(values, window)
    return [max(values[start : start + window]) for start in range(len(values) - window + 1)]
```

### 29. Sliding Window Max (Heap)

**Problem:** Use a heap.

Push `(-value, index)` for every element (negation turns `heapq` into a max-heap). When a window is complete, discard entries from the top whose index has left the window (`index <= i - w`); the top is then the window maximum. Stale entries deeper in the heap are removed lazily when they reach the top. $O(n \log n)$ (the heap may hold up to $n$ entries).

```python
def sliding_window_max_heap(values: Sequence[float], window: int) -> list[float]:
    _validate(values, window)
    heap: list[tuple[float, int]] = []  # (-value, index)
    maxima: list[float] = []
    for index, value in enumerate(values):
        heapq.heappush(heap, (-value, index))
        if index >= window - 1:
            while heap[0][1] <= index - window:  # the top left the window
                heapq.heappop(heap)
            maxima.append(-heap[0][0])
    return maxima
```

### 30. Sliding Window Max (Deque)

**Problem:** Solve it in $O(n)$.

Keep a **double-ended queue** of indices whose values are in decreasing order. Before adding index $i$, pop from the back all indices with a value $\le A[i]$ (they can never be a maximum again) and pop the front if it fell out of the window. The front is then the window maximum. Every index enters and leaves the deque once: $O(n)$ time, $O(w)$ space.

```python
def sliding_window_max_deque(values: Sequence[float], window: int) -> list[float]:
    _validate(values, window)
    candidates: deque[int] = deque()  # indices; their values are in decreasing order
    maxima: list[float] = []
    for index, value in enumerate(values):
        if candidates and candidates[0] <= index - window:  # the front left the window
            candidates.popleft()
        while candidates and values[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(index)
        if index >= window - 1:
            maxima.append(values[candidates[0]])
    return maxima
```

---

### 31. Withdraw Middle Priority

**Problem:** Design a priority queue that withdraws the item of the **middle** priority first (for an even number of items, the lower of the two middle ones).
**File:** [`p31_middle_priority_queue.py`](implementation/problems/p31_middle_priority_queue.py)

Use the two-heap structure of Problem 27: the root of the max-heap `lower` is the lower median. `withdraw_middle` pops that root and rebalances; `insert` is as in Problem 27 (`_TwoHeaps`). Both are $O(\log n)$.

```python
class MiddlePriorityQueue(_TwoHeaps):
    def withdraw_middle(self) -> float:
        if not self._lower:
            raise IndexError("withdraw from empty queue")
        value = -heapq.heappop(self._lower)
        self._rebalance()
        return value
```

---

### 32. Mergeable Heaps

**Problem:** Compare heaps that support an efficient `Union(H1, H2)`.
**File:** [`p12_merge_heaps.py`](implementation/problems/p12_merge_heaps.py) (the union row is `UNION_COMPLEXITY`; `BinomialHeap` implements the middle column)

![binomial_trees show-in-dark](assets/p14_binomial_trees_dark.svg#gh-light-mode-only)
![binomial_trees show-in-light](assets/p14_binomial_trees_light.svg#gh-dark-mode-only)

| Operation    | Binary Heap      | Binomial Heap    | Fibonacci Heap (amortised) |
| :----------- | :--------------- | :--------------- | :------------------------- |
| Create-Heap  | $\Theta(1)$      | $\Theta(1)$      | $\Theta(1)$                |
| Find-Min     | $\Theta(1)$      | $\Theta(\log n)$ | $\Theta(1)$                |
| Delete-Min   | $\Theta(\log n)$ | $\Theta(\log n)$ | $O(\log n)$                |
| Insert       | $\Theta(\log n)$ | $\Theta(\log n)$ | $\Theta(1)$                |
| Decrease-Key | $\Theta(\log n)$ | $\Theta(\log n)$ | $\Theta(1)$                |
| Union        | $\Theta(n)$      | $\Theta(\log n)$ | $\Theta(1)$                |

(Find-Min of a binomial heap can be made $O(1)$ by caching a pointer to the best root.) Fibonacci heaps achieve their bounds by _deferring_ work: they keep an unordered collection of trees and only consolidate during `Delete-Min`, which makes `Union`, `Insert` and `Decrease-Key` cheap, at the price of a much more complicated implementation and large constants. They matter mainly for algorithms with many `Decrease-Key` calls, such as Dijkstra's and Prim's on dense graphs.

```python
UNION_COMPLEXITY: Final = {
    "Binary Heap": "O(m + n)",
    "Binomial Heap": "O(log(m + n))",
    "Fibonacci Heap": "O(1) amortized",
}
```

---

### 33. Median of an Infinite Stream

**Problem:** Maintain the median of an incoming infinite series of integers.

The same problem as Problem 27: two heaps, `MaxHeap` for the smaller half and `MinHeap` for the larger half, kept equal in size. See [`p27_running_median.py`](implementation/problems/p27_running_median.py): `RunningMedian.insert` adds a number and `median` returns the current median in $O(1)$. (Memory grows with the stream: an exact median needs every number; for an unbounded stream, approximate quantile sketches are used instead.)

---

### 34. 3-ary Heap Insertions

**Problem:** In the 3-ary max-heap `[9, 5, 6, 8, 3, 1]`, insert 7, 2, 10 and 4 in this order. What is the resulting array?
**File:** [`p34_d_ary_insert.py`](implementation/problems/p34_d_ary_insert.py)

In a 3-ary heap each node has at most 3 children and the parent of index $i$ is $\lfloor (i-1)/3 \rfloor$. The starting heap is:

![tree_9_5_6_8 show-in-dark](assets/p34_dary_initial_dark.svg#gh-light-mode-only)
![tree_9_5_6_8 show-in-light](assets/p34_dary_initial_light.svg#gh-dark-mode-only)

**After inserting 7:** it goes to index 6 and beats its parent 5, so they swap: `[9, 7, 6, 8, 3, 1, 5]`.

![tree_9_7_6_8 show-in-dark](assets/p34_dary_after_7_dark.svg#gh-light-mode-only)
![tree_9_7_6_8 show-in-light](assets/p34_dary_after_7_light.svg#gh-dark-mode-only)

**After inserting 2:** it is smaller than its parent 6 and stays: `[9, 7, 6, 8, 3, 1, 5, 2]`.

![tree_9_7_6_8_2 show-in-dark](assets/p34_dary_after_2_dark.svg#gh-light-mode-only)
![tree_9_7_6_8_2 show-in-light](assets/p34_dary_after_2_light.svg#gh-dark-mode-only)

**After inserting 10:** it beats its parent 6 and then the root 9: `[10, 7, 9, 8, 3, 1, 5, 2, 6]`.

![tree_10_a show-in-dark](assets/p34_dary_after_10_dark.svg#gh-light-mode-only)
![tree_10_a show-in-light](assets/p34_dary_after_10_light.svg#gh-dark-mode-only)

**After inserting 4:** its parent is now 9, so it stays: `[10, 7, 9, 8, 3, 1, 5, 2, 6, 4]`.

![tree_10_b show-in-dark](assets/p34_dary_after_4_dark.svg#gh-light-mode-only)
![tree_10_b show-in-light](assets/p34_dary_after_4_light.svg#gh-dark-mode-only)

The function inserts in place and takes the arity `d` as a parameter (3 by default). $O(\log_d n)$.

```python
def insert_d_ary_max_heap(heap: list[float], value: float, d: int = 3) -> None:
    _check_arity(d)
    heap.append(value)
    i = len(heap) - 1
    while i > 0:
        parent = (i - 1) // d
        if heap[i] <= heap[parent]:
            break
        heap[i], heap[parent] = heap[parent], heap[i]
        i = parent
```

---

### 35. Max Depth of 9

**Problem:** A complete binary min-heap contains the integers $1 \dots 1023$. What is the largest depth (root = depth 0) at which the integer 9 can occur?
**File:** [`p35_max_depth_in_min_heap.py`](implementation/problems/p35_max_depth_in_min_heap.py)

![skewed_tree_subtrees show-in-dark](assets/p35_depth_of_nine_dark.svg#gh-light-mode-only)
![skewed_tree_subtrees show-in-light](assets/p35_depth_of_nine_light.svg#gh-dark-mode-only)

**Answer: 8.** All ancestors of a node are smaller than it, and only the eight integers $1 \dots 8$ are smaller than 9, so 9 has at most 8 ancestors, i.e. depth $\le 8$. The bound is reached by placing $1, 2, \dots, 8$ on the leftmost path from the root and 9 below them (the triangles in the figure are the remaining, larger elements, which can always be filled in level order). That path exists because a tree with 1023 elements has height 9.

In general, the greatest depth of the integer $k$ in a min-heap of $1 \dots n$ is

$$\min\bigl(k - 1,\ \lfloor \log_2 n \rfloor\bigr)$$

For $n = 1023$ the height is 9, so the limit does not apply to 9. The file checks the formula against an exhaustive search of all heaps for small $n$.

```python
def max_depth_in_min_heap(value: int, n: int) -> int:
    if not 1 <= value <= n:
        raise ValueError("value must be between 1 and n")
    return min(value - 1, heap_height(n))
```

---

### 36. d-ary Heap Indexing

**Problem:** Give the parent and child index formulas of a $d$-ary heap stored in a 0-based array.
**File:** [`p36_d_ary_indexing.py`](implementation/problems/p36_d_ary_indexing.py)

In a $d$-ary heap each node has up to $d$ children. For the element at index $i$ (with $1 \le j \le d$):

$$\text{Parent}(i) = \left\lfloor \frac{i - 1}{d} \right\rfloor, \qquad \text{Child}(i, j) = d \cdot i + j$$

($d = 2$ gives the binary formulas $\lfloor (i-1)/2 \rfloor$, $2i + 1$, $2i + 2$.) A $d$-ary heap of $n$ elements has height $\log_d n$, so **insertion** (percolate up) is cheaper, $O(\log_d n)$, while **removal** costs $O(d \log_d n)$, because a node is compared with up to $d$ children. With $d$ around 4, the shallower tree is often faster in practice because of better cache behaviour; $d$-ary heaps are also used when `Decrease-Key` is much more frequent than `Delete-Min`.

```python
def parent_index(i: int, d: int) -> int:
    _check_arity(d)
    if i <= 0:
        raise ValueError("the root has no parent")
    return (i - 1) // d


def child_index(i: int, j: int, d: int) -> int:
    _check_arity(d)
    if i < 0:
        raise ValueError("index must be non-negative")
    if not 1 <= j <= d:
        raise ValueError(f"j must be between 1 and {d}")
    return d * i + j


class DAryHeap:
    def __init__(self, items: Iterable[float] = (), d: int = 3, *, max_heap: bool = True) -> None:
        _check_arity(d)
        self._d = d
        self._max_heap = max_heap
        self._a: list[float] = []
        for item in items:
            self.insert(item)

    def __len__(self) -> int:
        return len(self._a)

    def as_list(self) -> list[float]:
        return list(self._a)

    def _first(self, a: float, b: float) -> bool:
        return a > b if self._max_heap else a < b

    def peek(self) -> float:
        if not self._a:
            raise IndexError("peek at an empty heap")
        return self._a[0]

    def insert(self, value: float) -> None:
        a = self._a
        a.append(value)
        i = len(a) - 1
        while i > 0 and self._first(a[i], a[parent_index(i, self._d)]):
            p = parent_index(i, self._d)
            a[i], a[p] = a[p], a[i]
            i = p

    def pop(self) -> float:
        a = self._a
        if not a:
            raise IndexError("pop from an empty heap")
        top = a[0]
        last = a.pop()
        if a:
            a[0] = last
            i = 0
            while True:
                children = range(self._d * i + 1, min(self._d * i + self._d, len(a) - 1) + 1)
                best = i
                for c in children:
                    if self._first(a[c], a[best]):
                        best = c
                if best == i:
                    break
                a[i], a[best] = a[best], a[i]
                i = best
        return top
```

---

## 7.9 Chapter Summary

### Operations at a glance

| Operation                     | Binary heap                        | Notes                                                     |
| ----------------------------- | ---------------------------------- | --------------------------------------------------------- |
| find min / max (root)         | $O(1)$                             | `peek`                                                    |
| insert                        | $O(\log n)$                        | append + percolate up; $O(1)$ on average for random input |
| delete min / max              | $O(\log n)$                        | last element to the root + percolate down                 |
| build from `n` items          | $O(n)$                             | percolate down every internal node, last to first         |
| heapsort                      | $O(n \log n)$                      | in place, not stable                                      |
| arbitrary delete / search     | $O(n)$ search                      | `O(log n)` once the index is known (Problem 9)            |
| merge two heaps               | $O(m + n)$                         | binomial heap: $O(\log n)$ (Problem 14)                   |
| $k$ smallest / largest of $n$ | $O(n + k \log n)$ or $O(n \log k)$ | stream with a size-$k$ heap (Problem 21)                  |

### Patterns used by the problems

| Pattern                       | Idea                                                                   | Problems           |
| ----------------------------- | ---------------------------------------------------------------------- | ------------------ |
| Array index arithmetic        | parent $(i-1)//d$, children $d\,i + j$; leaves start at $n//2$         | 7, 11, 34, 36      |
| Percolate up / down           | repair one violation along one root-to-leaf path                       | 8, 9, 19, 20, 34   |
| Candidate heap over a heap    | pop the best, push its children; never touch the original              | 16, 18, 25         |
| Size-$k$ heap over a stream   | a min-heap of the $k$ largest, evict the smallest                      | 21                 |
| One head per source           | heap of `(value, source, position)` to merge sorted inputs             | 22-24              |
| Two heaps around the middle   | max-heap of the smaller half + min-heap of the larger half             | 27, 31, 33         |
| Lazy deletion                 | do not remove from the middle; discard stale entries when they surface | 26, 29             |
| Monotonic deque               | keep only candidates that can still become the maximum                 | 30                 |
| Priority counter              | decreasing keys give a stack, increasing keys give a queue             | 19, 20             |
| Mergeable structure           | binomial trees mirror the binary representation of $n$                 | 14, 32             |
| Counting / extremal arguments | complete-tree sizes, ancestors smaller than a node                     | 1, 4, 5, 6, 10, 35 |

---

[[chapter-6-trees.md|← Previous]] · [[chapter-8-disjoint-sets-adt.md|Next →]]
