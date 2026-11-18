# Chapter 5: Queues

## Contents <!-- omit from toc -->

- [5.1 What is a Queue?](#51-what-is-a-queue)
- [5.2 How are Queues Used?](#52-how-are-queues-used)
- [5.3 Queue ADT](#53-queue-adt)
- [5.4 Exceptions](#54-exceptions)
- [5.5 Applications](#55-applications)
- [5.6 Implementation](#56-implementation)
- [5.7 Queues: Problems \& Solutions](#57-queues-problems--solutions)

---

## 5.1 What is a Queue?

A **queue** is an ordered linear data structure in which insertions are restricted to one end, known as the **rear**, and deletions are restricted to the other end, known as the **front**. The first element to be inserted into the queue is the first one to be removed, defining the **First-In-First-Out (FIFO)** or **Last-In-Last-Out (LILO)** behavior. This structure is analogous to a line of people waiting to be served at a reservation counter.

![queue_array_enqueue_dequeue show-in-dark](assets/queue_array_enqueue_dequeue_dark.svg#gh-light-mode-only)
![queue_array_enqueue_dequeue show-in-light](assets/queue_array_enqueue_dequeue_light.svg#gh-dark-mode-only)

---

## 5.2 How are Queues Used?

The concept of a queue can be explained by observing a line at a reservation counter. When we enter the line we stand at the end of the line (rear), and the person who is at the front of the line is the one who will be served next. Once served, they exit the queue from the front. As this happens, the next person moves to the head of the line, and the process repeats. This behavior is incredibly useful in systems where we need to maintain the exact arrival order of incoming requests or tasks.

---

## 5.3 Queue ADT

The **Queue Abstract Data Type (ADT)** defines a collection of data elements paired with a set of operations that manipulate the queue in a FIFO manner. The primary operations are **EnQueue** (inserting an element at the rear) and **DeQueue** (removing and returning the element at the front). Secondary operations include **Front** (peeking at the front-most element without removing it), **QueueSize** (obtaining the number of elements), and **IsEmptyQueue** (verifying if the queue is empty).

---

## 5.4 Exceptions

Similar to other ADTs, executing operations on an empty or full queue can trigger error conditions. DeQueueing or peeking at the front of an empty queue throws an **underflow** exception (or "Empty Queue Exception"). Conversely, EnQueueing an element into a fixed-capacity queue that has reached its limit throws an **overflow** exception (or "Full Queue Exception").

---

## 5.5 Applications

Queues play a central role in both operating systems and application-level software:

- **Operating System Job Scheduling**: Scheduling jobs of equal priority in their order of arrival (e.g., a print queue).
- **Simulation of Real-world Lines**: Simulating lines at ticket counters, supermarkets, or telephone call centers to determine optimal customer waiting times and cashier requirements.
- **Asynchronous Data Transfer**: Buffering data transferred asynchronously between two processes or devices (e.g., IO buffers, pipes, sockets).
- **Auxiliary Data Structure**: Serving as an underlying structure for algorithms like Breadth-First Search (BFS) or level-order tree traversals.

---

## 5.6 Implementation

Queues can be implemented using three primary strategies: Simple Circular Array, Dynamic Circular Array, and Linked Lists. All three are implemented in [`queue_implementations.py`](implementation/queue_implementations.py) behind a common `Queue` interface. As section 5.4 requires, dequeuing or peeking at the front of an empty queue raises `QueueUnderflowError`, and enqueuing onto a full fixed-capacity queue raises `QueueOverflowError`.

### Why Circular Arrays?

In a simple array-based queue, repeated insertions and deletions cause unused spaces to accumulate at the beginning of the array. This wastes available memory because the rear pointer cannot reuse those spaces efficiently.

**Solution:** Use a circular array, where the last position is logically connected to the first position. When the rear pointer reaches the end, it wraps around to the beginning and reuses available empty slots.

![queue_array_enqueue show-in-dark](assets/queue_array_enqueue_dark.svg#gh-light-mode-only)
![queue_array_enqueue_dequeue show-in-light](assets/queue_array_enqueue_light.svg#gh-dark-mode-only)

Every module in `implementation/` can be run directly (for example, `python queue_implementations.py`) to execute the examples embedded in its docstrings.

### Simple Circular Array Implementation

![circular_queue_front show-in-dark](assets/circular_queue_front_dark.svg#gh-light-mode-only)
![circular_queue_front show-in-light](assets/circular_queue_front_light.svg#gh-dark-mode-only)

Using a regular linear array to implement a queue leads to a waste of space because once elements are dequeued from the front, those initial index slots cannot be reused. To prevent this inefficiency, we treat the array as a circular loop where the last element and first element are considered contiguous. We maintain a `front` variable to track the index of the start element, a `size` variable counting the stored elements, and a `capacity` variable representing the total size of the array. The index of the rear element is always `(front + size - 1) % capacity`. Tracking `size` explicitly means a full queue and an empty queue are never confused, so `len(queue)` is correct even when every slot is in use.

```python
T = TypeVar("T")


class QueueUnderflowError(IndexError):
    """Raised when dequeuing from, or reading the front of, an empty queue."""


class QueueOverflowError(OverflowError):
    """Raised when enqueuing onto a full fixed-capacity queue."""


class Queue(ABC, Generic[T]):
    """Abstract base class defining the Queue ADT."""

    @abstractmethod
    def enqueue(self, item: T) -> None:
        """Insert ``item`` at the rear of the queue."""

    @abstractmethod
    def dequeue(self) -> T:
        """Remove and return the front item.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """

    @abstractmethod
    def front(self) -> T:
        """Return the front item without removing it.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """

    @abstractmethod
    def __len__(self) -> int:
        """Return the number of items in the queue."""

    def is_empty(self) -> bool:
        """Return ``True`` if the queue holds no items."""
        return len(self) == 0


class ArrayQueue(Queue[T]):
    """Fixed-capacity queue backed by a circular array.

    Args:
        capacity: Maximum number of items the queue can hold.

    Raises:
        ValueError: If ``capacity`` is not a positive integer.
    """

    def __init__(self, capacity: int = 10) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._items: list[Optional[T]] = [None] * capacity
        self._front = 0  # index of the front item
        self._size = 0

    @property
    def capacity(self) -> int:
        """Maximum number of items the queue can currently hold."""
        return self._capacity

    def is_full(self) -> bool:
        """Return ``True`` if the queue has reached its capacity."""
        return self._size == self._capacity

    def enqueue(self, item: T) -> None:
        """Insert ``item`` at the rear, wrapping around the end of the array.

        Raises:
            QueueOverflowError: If the queue is full.
        """
        if self.is_full():
            raise QueueOverflowError("queue is full")
        rear = (self._front + self._size) % self._capacity
        self._items[rear] = item
        self._size += 1

    def dequeue(self) -> T:
        """Remove and return the front item.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """
        item = self.front()
        self._items[self._front] = None  # release the reference
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        return item

    def front(self) -> T:
        """Return the front item without removing it.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """
        if self._size == 0:
            raise QueueUnderflowError("queue is empty")
        return cast(T, self._items[self._front])

    def __len__(self) -> int:
        return self._size
```

### Dynamic Circular Array Implementation

To overcome the size limitation of a fixed array, we can implement dynamic array resizing. When the circular queue becomes full, we double the capacity of the array. Upon resizing, the elements in the circular array must be rearranged to preserve their logical FIFO order: they are copied into the new array in queue order, which also removes any wrap-around, so the front returns to index 0. `DynamicArrayQueue` extends `ArrayQueue` and overrides only `enqueue`, which grows the array before delegating to the base implementation.

```python
class DynamicArrayQueue(ArrayQueue[T]):
    """Circular-array queue that doubles its capacity whenever it fills up.

    Args:
        initial_capacity: Starting capacity; must be a positive integer.
    """

    def __init__(self, initial_capacity: int = 1) -> None:
        super().__init__(initial_capacity)

    def enqueue(self, item: T) -> None:
        """Insert ``item`` at the rear, growing the array first if it is full."""
        if self.is_full():
            self._double_capacity()
        super().enqueue(item)

    def _double_capacity(self) -> None:
        """Copy the items, in queue order, into an array twice as large."""
        new_capacity = self._capacity * 2
        new_items: list[Optional[T]] = [None] * new_capacity
        for offset in range(self._size):
            new_items[offset] = self._items[(self._front + offset) % self._capacity]
        self._items = new_items
        self._capacity = new_capacity
        self._front = 0
```

### Linked List Implementation

Linked list implementations of queues dynamically grow and shrink gracefully. EnQueue operations are performed at the tail of the list (re-linking the `rear` pointer), while DeQueue operations are executed at the head of the list (updating the `front` pointer). This strategy ensures that all operations consistently execute in constant $O(1)$ time with zero memory pre-allocation overhead.

![queue_linked_list show-in-dark](assets/queue_linked_list_dark.svg#gh-light-mode-only)
![queue_linked_list show-in-light](assets/queue_linked_list_light.svg#gh-dark-mode-only)

```python
class _Node(Generic[T]):
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: T) -> None:
        self.data = data
        self.next: Optional[_Node[T]] = None


class LinkedListQueue(Queue[T]):
    """Unbounded queue backed by a singly linked list.

    Items are enqueued at the tail and dequeued at the head, so both
    operations run in O(1) time.
    """

    def __init__(self) -> None:
        self._head: Optional[_Node[T]] = None  # the front of the queue
        self._tail: Optional[_Node[T]] = None  # the rear of the queue
        self._size = 0

    def enqueue(self, item: T) -> None:
        """Insert ``item`` at the rear."""
        node = _Node(item)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def dequeue(self) -> T:
        """Remove and return the front item.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """
        if self._head is None:
            raise QueueUnderflowError("queue is empty")
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        node.next = None
        self._size -= 1
        return node.data

    def front(self) -> T:
        """Return the front item without removing it.

        Raises:
            QueueUnderflowError: If the queue is empty.
        """
        if self._head is None:
            raise QueueUnderflowError("queue is empty")
        return self._head.data

    def __len__(self) -> int:
        return self._size
```

---

## 5.7 Queues: Problems & Solutions

The code for each problem lives in `implementation/`. Problems that are variants of the same task share a single module, which contains the problem statement, every solution, and runnable examples. In these modules a queue is a `collections.deque` (`append` is EnQueue, `popleft` is DeQueue) and a stack is a `list` (`append` pushes, `pop` pops).

| Problems    | Module                                                                  |
| ----------- | ----------------------------------------------------------------------- |
| 1, 5, 7, 11 | [`queue_reversal.py`](implementation/queue_reversal.py)                 |
| 2, 3        | [`queue_stack_conversion.py`](implementation/queue_stack_conversion.py) |
| 4           | [`sliding_window_maximum.py`](implementation/sliding_window_maximum.py) |
| 6           | [`circular_queue_size.py`](implementation/circular_queue_size.py)       |
| 8           | [`double_ended_queue.py`](implementation/double_ended_queue.py)         |
| 9           | [`pairwise_consecutive.py`](implementation/pairwise_consecutive.py)     |
| 10          | [`interleave_queue.py`](implementation/interleave_queue.py)             |

### 1. Reversing a Queue

Reversing a queue can be achieved cleanly by using an auxiliary stack ADT. By dequeuing all items from the queue and pushing them onto the stack, we reverse their order due to the LIFO behavior. Popping all items from the stack and enqueuing them back into the queue yields a fully reversed queue.

Source: [`queue_reversal.py`](implementation/queue_reversal.py)

```python
T = TypeVar("T")


def reverse_queue(queue: deque[T]) -> None:
    """Reverse ``queue`` in place using an auxiliary stack."""
    stack: list[T] = []
    while queue:
        stack.append(queue.popleft())
    while stack:
        queue.append(stack.pop())
```

### 2. Implement Queue with Two Stacks

A queue ADT can be simulated using two stacks, an inbox stack `S1` and an outbox stack `S2` (`_inbox` and `_outbox` in the code). EnQueue operations are performed by simply pushing items onto `S1`. DeQueue operations pop elements from `S2`; if `S2` is empty, all elements from `S1` are transferred (popped and pushed) to `S2` before popping. Dequeuing from an empty queue raises `IndexError`.

Source: [`queue_stack_conversion.py`](implementation/queue_stack_conversion.py)

```python
T = TypeVar("T")


class QueueUsingTwoStacks(Generic[T]):
    """FIFO queue built from two LIFO stacks."""

    def __init__(self) -> None:
        self._inbox: list[T] = []
        self._outbox: list[T] = []

    def enqueue(self, item: T) -> None:
        """Add ``item`` to the back of the queue."""
        self._inbox.append(item)

    def dequeue(self) -> T:
        """Remove and return the item at the front of the queue.

        Raises:
            IndexError: If the queue is empty.
        """
        if not self._outbox:
            while self._inbox:
                self._outbox.append(self._inbox.pop())
        if not self._outbox:
            raise IndexError("dequeue from empty queue")
        return self._outbox.pop()

    def __len__(self) -> int:
        return len(self._inbox) + len(self._outbox)
```

### 3. Implement Stack with Two Queues

A stack ADT can be simulated using two queues, `Q1` and `Q2`. The implementation keeps one _active_ queue that receives every push. Pop operations transfer $n-1$ elements from the active queue to the spare queue, then dequeue and return the remaining last element, after which the two queues swap roles.

Source: [`queue_stack_conversion.py`](implementation/queue_stack_conversion.py)

```python
class StackUsingTwoQueues(Generic[T]):
    """LIFO stack built from two FIFO queues."""

    def __init__(self) -> None:
        self._active: deque[T] = deque()
        self._spare: deque[T] = deque()

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        self._active.append(item)

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._active:
            raise IndexError("pop from empty stack")
        while len(self._active) > 1:
            self._spare.append(self._active.popleft())
        item = self._active.popleft()
        self._active, self._spare = self._spare, self._active
        return item

    def __len__(self) -> int:
        return len(self._active)
```

### 4. Maximum Sum in Sliding Window

Finding the maximum element in each sliding window of size `w` moving across an array `A` can be solved optimally in $O(n)$ time. We maintain a double-ended queue (deque) storing indices of elements. We ensure the elements corresponding to these indices are in descending order by popping smaller elements from the back before inserting the current index.

Source: [`sliding_window_maximum.py`](implementation/sliding_window_maximum.py)

```python
def max_sliding_window(values: Sequence[int], window: int) -> list[int]:
    """Return the maximum of every window of ``window`` consecutive elements.

    Args:
        values: The input sequence.
        window: The window size; must satisfy ``1 <= window <= len(values)``.

    Returns:
        A list of ``len(values) - window + 1`` maxima, one per window position.

    Raises:
        ValueError: If ``window`` is smaller than 1 or larger than ``values``.
    """
    if window < 1:
        raise ValueError("window must be at least 1")
    if window > len(values):
        raise ValueError("window cannot be larger than the input")
    candidates: deque[int] = deque()  # indices; their values are in decreasing order
    maxima: list[int] = []
    for index, value in enumerate(values):
        while candidates and values[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(index)
        if candidates[0] <= index - window:  # the front index left the window
            candidates.popleft()
        if index >= window - 1:
            maxima.append(values[candidates[0]])
    return maxima
```

### 5. Transfer Queue to Stack preserving Order

Transferring items from a queue `Q` to a stack `S` such that the front of the queue is at the top of the stack can be accomplished in three phases using only $O(n)$ time. We dequeue all items to `S` (resulting in a reversed order), pop all items from `S` back to `Q` (restoring relative positions in circular space), and finally dequeue everything back to `S`. The queue is emptied by the transfer.

Source: [`queue_reversal.py`](implementation/queue_reversal.py)

```python
def transfer_queue_to_stack(queue: deque[T]) -> list[T]:
    """Move ``queue`` into a new stack so the queue's front is on top.

    The queue is emptied.

    Returns:
        A list used as a stack (the last element is the top).
    """
    stack: list[T] = []
    while queue:  # phase 1: the stack holds the queue reversed
        stack.append(queue.popleft())
    while stack:  # phase 2: the queue now holds the original order reversed
        queue.append(stack.pop())
    while queue:  # phase 3: the front of the original queue is on top
        stack.append(queue.popleft())
    return stack
```

### 6. Number of Elements in a Circular Array Queue

Computing the number of elements in a fixed-size circular array queue of capacity `n` is achieved in constant $O(1)$ time by subtracting `front` from `rear` and adding `n`. We then take the modulo with `n` to correctly handle wrap-around indices. Because a full queue (`n` elements) and an empty one would both produce 0, the empty queue is recognised separately by `front == -1`, and a result of 0 for a non-empty queue means it is full.

![circular_queue_front_rear show-in-dark](assets/circular_queue_front_rear_dark.svg#gh-light-mode-only)
![circular_queue_front_rear show-in-light](assets/circular_queue_front_rear_light.svg#gh-dark-mode-only)

Source: [`circular_queue_size.py`](implementation/circular_queue_size.py)

```python
def circular_queue_size(front: int, rear: int, capacity: int) -> int:
    """Return the number of elements in a circular array queue.

    Args:
        front: Index of the first element, or ``-1`` if the queue is empty.
        rear: Index of the last element.
        capacity: Size of the underlying array; must be positive.

    Raises:
        ValueError: If ``capacity`` is not positive, or an index is outside the
            array for a non-empty queue.
    """
    if capacity <= 0:
        raise ValueError("capacity must be positive")
    if front == -1:
        return 0
    if not (0 <= front < capacity and 0 <= rear < capacity):
        raise ValueError("front and rear must be valid array indices")
    return (capacity - front + rear + 1) % capacity or capacity
```

### 7. Data Structure to Print Queue in Reverse

The most appropriate data structure to print the elements of a queue in reverse order is a stack. By moving all elements of the queue onto a stack and then popping each element, the original FIFO sequence is produced in exact reverse order (LIFO). The function returns the values instead of printing them, and rotates the queue once while filling the stack so the queue is left unchanged.

Source: [`queue_reversal.py`](implementation/queue_reversal.py)

```python
def values_in_reverse(queue: deque[T]) -> list[T]:
    """Return the queue's items from rear to front; the queue is left unchanged."""
    stack: list[T] = []
    for _ in range(len(queue)):  # rotate once so the queue ends up as it began
        item = queue.popleft()
        stack.append(item)
        queue.append(item)
    reversed_items: list[T] = []
    while stack:
        reversed_items.append(stack.pop())
    return reversed_items
```

### 8. Implement Doubly Ended Queues

A **Double-Ended Queue (DEQ)** supports insertion and deletion at both the front and the back in $O(1)$ time. This can be implemented efficiently using a circular doubly linked list where each node has `prev` and `next` pointers, allowing bidirectional manipulation.

Source: [`double_ended_queue.py`](implementation/double_ended_queue.py)

```python
T = TypeVar("T")


class _Node(Generic[T]):
    """A doubly linked list node."""

    __slots__ = ("data", "next", "prev")

    def __init__(self, data: T) -> None:
        self.data = data
        self.next: _Node[T] = self  # a lone node is its own neighbour
        self.prev: _Node[T] = self


class DoubleEndedQueue(Generic[T]):
    """A double-ended queue with O(1) operations at both ends."""

    def __init__(self) -> None:
        self._head: Optional[_Node[T]] = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        """Yield the items from the front to the back."""
        node = self._head
        for _ in range(self._size):
            if node is None:
                return
            yield node.data
            node = node.next

    def push_back(self, data: T) -> None:
        """Insert ``data`` at the back."""
        new_node = _Node(data)
        if self._head is None:
            self._head = new_node
        else:
            tail = self._head.prev
            new_node.prev = tail
            new_node.next = self._head
            tail.next = new_node
            self._head.prev = new_node
        self._size += 1

    def push_front(self, data: T) -> None:
        """Insert ``data`` at the front."""
        self.push_back(data)
        if self._head is not None:
            self._head = self._head.prev  # the new back node becomes the front

    def pop_back(self) -> T:
        """Remove and return the back item.

        Raises:
            IndexError: If the deque is empty.
        """
        if self._head is None:
            raise IndexError("pop from empty deque")
        return self._unlink(self._head.prev)

    def pop_front(self) -> T:
        """Remove and return the front item.

        Raises:
            IndexError: If the deque is empty.
        """
        if self._head is None:
            raise IndexError("pop from empty deque")
        return self._unlink(self._head)

    def peek_front(self) -> T:
        """Return the front item without removing it.

        Raises:
            IndexError: If the deque is empty.
        """
        if self._head is None:
            raise IndexError("peek from empty deque")
        return self._head.data

    def peek_back(self) -> T:
        """Return the back item without removing it.

        Raises:
            IndexError: If the deque is empty.
        """
        if self._head is None:
            raise IndexError("peek from empty deque")
        return self._head.prev.data

    def _unlink(self, node: _Node[T]) -> T:
        """Remove ``node`` (the head or the tail) from the circle and return its data."""
        if node.next is node:  # the only node
            self._head = None
        else:
            node.prev.next = node.next
            node.next.prev = node.prev
            if node is self._head:
                self._head = node.next
        node.next = node.prev = node  # detach the removed node completely
        self._size -= 1
        return node.data
```

### 9. Pairwise Consecutive Stack Elements

To check if successive pairs of numbers on a stack are consecutive, we can use an auxiliary queue. By moving elements back and forth between the stack and the queue, we can safely inspect elements pairwise in FIFO order without destroying the original stack LIFO sequence. Pairs are formed starting from the bottom of the stack, and if the stack has an odd number of elements the top element is left unpaired.

Source: [`pairwise_consecutive.py`](implementation/pairwise_consecutive.py)

```python
def are_pairs_consecutive(stack: list[int]) -> bool:
    """Check that successive pairs from the bottom of ``stack`` are consecutive.

    The stack is restored to its original state before returning.

    Args:
        stack: A list used as a stack (the last element is the top).

    Returns:
        ``True`` if every pair of elements differs by exactly 1. An empty or
        single-element stack has no pairs and so returns ``True``.
    """
    queue: deque[int] = deque()
    all_consecutive = True

    # Reverse the stack through the queue so the bottom element is on top.
    while stack:
        queue.append(stack.pop())
    while queue:
        stack.append(queue.popleft())

    # Examine pairs from the (original) bottom, recording them in the queue.
    while stack:
        first = stack.pop()
        queue.append(first)
        if stack:
            second = stack.pop()
            queue.append(second)
            if abs(first - second) != 1:
                all_consecutive = False

    # The queue holds the original bottom-to-top order: restore the stack.
    while queue:
        stack.append(queue.popleft())
    return all_consecutive
```

### 10. Interleave Queue Halves

Interleaving the first half of a queue with its second half can be achieved in $O(n)$ time using an auxiliary stack. We perform a sequence of push, pop, enqueue, and dequeue operations to reorganize the queue elements in an alternating (interleaved) pattern. A queue with an odd number of elements raises `ValueError`.

Source: [`interleave_queue.py`](implementation/interleave_queue.py)

```python
def interleave_halves(queue: deque[T]) -> None:
    """Interleave the first and second halves of ``queue`` in place.

    Raises:
        ValueError: If the queue has an odd number of elements.
    """
    if len(queue) % 2 != 0:
        raise ValueError("queue length must be even")
    half = len(queue) // 2
    stack: list[T] = []
    for _ in range(half):  # 1. first half -> stack
        stack.append(queue.popleft())
    while stack:  # 2. stack -> queue (first half now reversed, behind the second half)
        queue.append(stack.pop())
    for _ in range(half):  # 3. rotate the second half behind the reversed first half
        queue.append(queue.popleft())
    for _ in range(half):  # 4. reversed first half -> stack
        stack.append(queue.popleft())
    while stack:  # 5. interleave first-half items with second-half items
        queue.append(stack.pop())
        queue.append(queue.popleft())
```

### 11. Reverse First K Elements of a Queue

Reversing the first `k` elements of a queue while leaving the remaining elements in their original relative positions can be solved efficiently using an auxiliary stack. We dequeue `k` elements onto the stack, pop them back onto the queue, and then rotate the remaining $n-k$ elements to the back. A `k` outside `0..n` raises `ValueError`.

Source: [`queue_reversal.py`](implementation/queue_reversal.py)

```python
def reverse_first_k_elements(queue: deque[T], k: int) -> None:
    """Reverse the first ``k`` elements of ``queue`` in place.

    Raises:
        ValueError: If ``k`` is negative or larger than the queue.
    """
    size = len(queue)
    if not 0 <= k <= size:
        raise ValueError(f"k must be between 0 and {size}")
    stack: list[T] = []
    for _ in range(k):
        stack.append(queue.popleft())
    while stack:
        queue.append(stack.pop())
    for _ in range(size - k):  # rotate the untouched items behind the reversed ones
        queue.append(queue.popleft())
```

---

[[chapter-4-stacks.md|← Previous]] · [[chapter-6-trees.md|Next →]]
