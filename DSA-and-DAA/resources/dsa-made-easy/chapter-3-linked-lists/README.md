# Chapter 3: Linked Lists

## Contents <!-- omit from toc -->

- [3.1 What is a Linked List?](#31-what-is-a-linked-list)
- [3.2 Linked Lists ADT](#32-linked-lists-adt)
- [3.3 Why Linked Lists?](#33-why-linked-lists)
- [3.4 Arrays Overview](#34-arrays-overview)
- [3.5 Comparison of Linked Lists with Arrays \& Dynamic Arrays](#35-comparison-of-linked-lists-with-arrays--dynamic-arrays)
- [3.6 Singly Linked Lists](#36-singly-linked-lists)
- [3.7 Doubly Linked Lists](#37-doubly-linked-lists)
- [3.8 Circular Linked Lists](#38-circular-linked-lists)
- [3.9 A Memory-efficient Doubly Linked List](#39-a-memory-efficient-doubly-linked-list)
- [3.10 Unrolled Linked Lists](#310-unrolled-linked-lists)
- [3.11 Skip Lists](#311-skip-lists)
- [3.12 Linked Lists: Problems \& Solutions](#312-linked-lists-problems--solutions)

---

## 3.1 What is a Linked List?

A linked list is a data structure used for storing collections of data. In a linked list, successive elements are connected by pointers, and the last element points to NULL to indicate the end of the list.

Unlike arrays, a linked list can grow or shrink in size dynamically during execution. It allocates memory dynamically as the list grows, which ensures it does not waste memory space, although it requires extra storage for pointers.

![Singly-Linked-List show-in-dark](assets/linked_list_light.svg#gh-dark-mode-only)
![Singly-Linked-List show-in-light](assets/linked_list_dark.svg#gh-light-mode-only)

---

## 3.2 Linked Lists ADT

The Linked Lists Abstract Data Type (ADT) defines the logical organization of the data and the set of operations that can be performed on the list. The implementation details are hidden and come into play only during execution.

**Main Linked Lists Operations:**

- $Insert$: inserting elements at various positions
- $Delete$: removes and returns the specified position element

**Auxiliary Linked Lists Operations:**

- $Delete \ List$: removes all elements of the list (disposes the list)
- $Count$: returns the number of elements in the list
- $Find$: finding specific elements (e.g., the $n^{th}$ node from the end)

---

## 3.3 Why Linked Lists?

Both arrays and linked lists are used to store linear collections of data, but they differ significantly in their performance characteristics and memory structures. Understanding when to use each is crucial for optimal system design.

Linked lists are particularly useful when the size of the collection is unknown beforehand and when insertions or deletions need to be completed in $constant$ time without shifting elements.

---

## 3.4 Arrays Overview

One memory block is allocated for the entire array to hold the elements of the array. The array elements can be accessed in constant time by using the index of the particular element as the subscript.

![Array show-in-dark](assets/array_light.svg#gh-dark-mode-only)
![Array show-in-light](assets/array_dark.svg#gh-light-mode-only)

### Why Constant Time for Accessing Array Elements?

To access an array element, the address of an element is computed as an offset from the base address of the array, and one multiplication is needed to compute what is supposed to be added to the base address to get the memory address of the element.

First, the size of an element of that data type is calculated, and then it is multiplied with the index of the element to get the value to be added to the base address. This process takes one multiplication and one addition. Since these two operations take constant time, we can say array access can be performed in constant time.

### Advantages of Arrays

- Simple and easy to use
- Faster access to the elements (constant access)

### Disadvantages of Arrays

- **Preallocates all needed memory up front** and wastes memory space for indices in the array that are empty.
- **Fixed size**: The size of the array is static (specify the array size before using it).
- **One block allocation**: To allocate the array itself at the beginning, sometimes it may not be possible to get the memory for the complete array (if the array size is big).
- **Complex position-based insertion**: To insert an element at a given position, we may need to shift the existing elements to create space for the new element at the desired position. If the position at which we want to add an element is at the beginning, the shifting operation is more expensive.

---

### Dynamic Arrays

A dynamic array (also called a growable array, resizable array, dynamic table, or array list) is a random-access, variable-size list data structure that allows elements to be added or removed.

One simple way of implementing dynamic arrays is to initially start with some fixed-size array. As soon as that array becomes full, create a new array double the size of the original array. Similarly, reduce the array size to half if the elements in the array are less than half.

---

### Advantages of Linked Lists

Linked lists have both advantages and disadvantages. The advantage of linked lists is that they can be expanded in constant time.

To create an array, we must allocate memory for a certain number of elements. To add more elements to the array when it is full, we must create a new array and copy the old array into the new array — this can take a lot of time. We can prevent this by allocating lots of space initially, but then we might allocate more than we need and waste memory.

With a linked list, we can start with space for just one allocated element and add new elements easily, without the need to do any copying and reallocating.

### Issues with Linked Lists (Disadvantages)

There are a number of issues with linked lists:

- **Access time**: The main disadvantage of linked lists is access time to individual elements. An array is random-access, meaning it takes $O(1)$ to access any element. Linked lists take $O(n)$ to access an element in the worst case.
- **Spatial locality**: Another advantage of arrays in access time is spatial locality in memory. Arrays are contiguous blocks of memory, so any array element will be physically near its neighbors — this greatly benefits from modern CPU caching methods.
- **Overhead**: Although dynamic allocation of storage is a great advantage, the overhead of storing and retrieving data can make a big difference.
- **Manipulation difficulty**: Sometimes linked lists are hard to manipulate. If the last item is deleted, the second-to-last item must have its pointer changed to hold a `NULL` reference. This requires traversing the list to find the second-to-last link and setting its pointer to `NULL`.
- **Memory overhead**: Linked lists waste memory in terms of extra reference (pointer) storage.

---

## 3.5 Comparison of Linked Lists with Arrays & Dynamic Arrays

This table highlights the trade-offs between static arrays, dynamic arrays, and linked lists across common operations.

| Parameter                       | Linked List             | Array                  | Dynamic Array        |
| :------------------------------ | :---------------------- | :--------------------- | :------------------- |
| Indexing                        | \(O(n)\)                | \(O(1)\)               | \(O(1)\)             |
| Insertion/deletion at beginning | \(O(1)\)                | \(O(n)\)               | \(O(n)\)             |
| Insertion at ending             | \(O(n)\)                | \(O(1)\) (if not full) | \(O(1)\) (amortized) |
| Deletion at ending              | \(O(n)\)                | \(O(1)\)               | \(O(n)\)             |
| Insertion in middle             | \(O(n)\)                | \(O(n)\)               | \(O(n)\)             |
| Deletion in middle              | \(O(n)\)                | \(O(n)\)               | \(O(n)\)             |
| Wasted space                    | \(O(n)\) (for pointers) | 0                      | \(O(n)\)             |

---

## 3.6 Singly Linked Lists

A singly linked list consist of nodes, where each node has a data field and a next pointer which points to the subsequent node. The final node points to NULL, indicating the termination of the list.

All of the code in this section is in [`singly_linked_list.py`](implementation/singly_linked_list.py). Every module in `implementation/` can be run directly (for example, `python singly_linked_list.py`) to execute the examples embedded in its docstrings. Methods that violate a list's contract, such as deleting from an empty list or using an out-of-range position, raise `IndexError`.

![Singly-Linked-List show-in-dark](assets/linked_list_light.svg#gh-dark-mode-only)
![Singly-Linked-List show-in-light](assets/linked_list_dark.svg#gh-light-mode-only)

```python
T = TypeVar("T")


class Node(Generic[T]):
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: T, next_node: Optional[Node[T]] = None) -> None:
        self.data = data
        self.next = next_node
```

```python
class SinglyLinkedList(Generic[T]):
    """A singly linked list supporting positional, beginning and end operations.

    Positions are 0-based. Every method that takes or returns a position raises
    ``IndexError`` when it is out of range.
    """

    def __init__(self) -> None:
        self.head: Optional[Node[T]] = None
        self.size = 0

    def __len__(self) -> int:
        return self.size

    def __iter__(self) -> Iterator[T]:
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

    def __str__(self) -> str:
        if self.head is None:
            return "None"
        return " -> ".join(map(str, self)) + " -> None"
```

### Basic Operations on a List

- Traversing the list
- Inserting an item in the list
- Deleting an item from the list

#### Traversing the Linked List

Let us assume that the head points to the first node of the list. To traverse the list we do the following

- Start at the head pointer and follow the next pointers
- Display the contents of the nodes (or count) as they are traversed.
- The traversal stops when the next pointer points to NULL.

The $list\_length()$ function takes a linked list as input and counts the number of nodes in the list.

```python
def list_length(head: Optional[Node[Any]]) -> int:
    """Count the nodes of the list starting at ``head``.

    Args:
        head: First node of the list, or ``None`` for an empty list.

    Returns:
        The number of nodes. Time O(n), space O(1).
    """
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count
```

**Time Complexity:** $O(n)$, for scanning the list of size $n$.
**Space Complexity:** $O(1)$, for creating a temporary variable.

### Singly Linked List Insertion

Singly linked list insertion has three cases: inserting at the beginning, at the end, or at a specific position in the middle of the list. Insertion at the beginning can be performed directly, while insertion at the end or at a middle position may require traversing the list to locate the appropriate node.

#### Inserting a Node in Singly Linked List at the Beginning

In this case, a new node is inserted before the current head node. Only one next pointer needs to
be modified (new node’s next pointer) and it can be done in two steps:

- Update the next pointer of new node, to point to the current head.

  ![Singly-Linked-List show-in-dark](assets/singly_linked_list_insert_beginning_01_light.svg#gh-dark-mode-only)
  ![Singly-Linked-List show-in-light](assets/singly_linked_list_insert_beginning_01_dark.svg#gh-light-mode-only)

- Update head pointer to point to the new node.

![Singly-Linked-List show-in-light](assets/singly_linked_list_insert_beginning_02_light.svg#gh-dark-mode-only)
![Singly-Linked-List show-in-dark](assets/singly_linked_list_insert_beginning_02_dark.svg#gh-light-mode-only)

```python
    def insert_at_beginning(self, data: T) -> None:
        """Insert ``data`` at the head. O(1)."""
        self.head = Node(data, self.head)
        self.size += 1
```

**Time Complexity:** $O(1)$
**Space Complexity:** $O(1)$

#### Inserting a Node in Singly Linked List at the Ending

In this case, we need to modify two next pointers (last nodes next pointer and new nodes next
pointer).

- New nodes next pointer points to NULL.

![Singly-Linked-List show-in-dark](assets/singly_linked_list_insert_ending_01_light.svg#gh-dark-mode-only)
![Singly-Linked-List show-in-light](assets/singly_linked_list_insert_ending_01_dark.svg#gh-light-mode-only)

- Last nodes next pointer points to the new node.

![Singly-Linked-List show-in-dark](assets/singly_linked_list_insert_ending_02_light.svg#gh-dark-mode-only)
![Singly-Linked-List show-in-light](assets/singly_linked_list_insert_ending_02_dark.svg#gh-light-mode-only)

```python
    def _node_at(self, index: int) -> Node[T]:
        """Return the node at ``index``; callers guarantee ``0 <= index < size``."""
        node = self.head
        for _ in range(index):
            if node is None:
                break
            node = node.next
        if node is None:
            raise IndexError(f"Position {index} out of range")
        return node

    def insert_at_end(self, data: T) -> None:
        """Insert ``data`` at the tail. O(n): walks to the last node."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            self._node_at(self.size - 1).next = new_node
        self.size += 1
```

**Time Complexity:** $O(n)$ walks to the last node.
**Space Complexity:** $O(1)$

#### Inserting a Node in Singly Linked List at the Middle

To insert a node at a given position, you again change two `next` pointers.

- To insert at position 3, traverse 2 nodes and stop at the node at position 2 (the "position node"). The new node points to the next node of the position where we want to add this node.

![Singly-Linked-List show-in-dark](assets/singly_linked_list_insert_position_01_light.svg#gh-dark-mode-only)
![Singly-Linked-List show-in-light](assets/singly_linked_list_insert_position_01_dark.svg#gh-light-mode-only)

- Position node’s next pointer now points to the new node.

![Singly-Linked-List show-in-dark](assets/singly_linked_list_insert_position_02_light.svg#gh-dark-mode-only)
![Singly-Linked-List show-in-light](assets/singly_linked_list_insert_position_02_dark.svg#gh-light-mode-only)

```python
    def insert_at(self, position: int, data: T) -> None:
        """Insert ``data`` so it lands at index ``position``.

        ``position == size`` appends at the tail.

        Raises:
            IndexError: If ``position`` is negative or greater than ``size``.
        """
        if position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size})")
        if position == 0:
            self.insert_at_beginning(data)
            return
        previous = self._node_at(position - 1)
        previous.next = Node(data, previous.next)
        self.size += 1
```

**Time Complexity:** $O(n)$ worst case (walks to the node before `position`) and $O(1)$ when inserting the head.
**Space Complexity:** $O(1)$.

### Singly Linked List Deletion

Deleting a node from a singly linked list can be divided into three cases: deleting the first node, deleting the last node, and deleting an intermediate node. For intermediate and end deletions, we must keep track of the node's predecessor during traversal.

#### Deleting the First Node in Singly Linked List

First node (current head node) is removed from the list. It can be done in two steps:

- Create a temporary node which will point to the same node as that of head.

![Singly-Linked-List show-in-dark](assets/singly_linked_list_delete_beginning_01_dark.svg#gh-light-mode-only)
![Singly-Linked-List show-in-light](assets/singly_linked_list_delete_beginning_01_light.svg#gh-dark-mode-only)

- Now, move the head nodes pointer to the next node and dispose of the temporary node.

![Singly-Linked-List show-in-dark](assets/singly_linked_list_delete_beginning_02_dark.svg#gh-light-mode-only)
![Singly-Linked-List show-in-light](assets/singly_linked_list_delete_beginning_02_light.svg#gh-dark-mode-only)

```python
    def delete_at_beginning(self) -> T:
        """Remove and return the head value. O(1).

        Raises:
            IndexError: If the list is empty.
        """
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.head
        self.head = removed.next
        removed.next = None
        self.size -= 1
        return removed.data
```

**Time Complexity:** $O(1)$
**Space Complexity:** $O(1)$

#### Deleting the Last Node in Singly Linked List

In this case, the last node is removed from the list. This operation is a bit trickier than removing the first node, because the algorithm should find a node, which is previous to the tail. It can be done in three steps:

- Traverse the list and while traversing maintain the previous node address also. By the time we reach the end of the list, we will have two pointers, one pointing to the tail node and the other pointing to the node before the tail node.

  ![Singly-Linked-List show-in-dark](assets/singly_linked_list_delete_ending_01_dark.svg#gh-light-mode-only)
  ![Singly-Linked-List show-in-light](assets/singly_linked_list_delete_ending_01_light.svg#gh-dark-mode-only)

- Update previous node’s next pointer with NULL.

  ![Singly-Linked-List show-in-dark](assets/singly_linked_list_delete_ending_02_dark.svg#gh-light-mode-only)
  ![Singly-Linked-List show-in-light](assets/singly_linked_list_delete_ending_02_light.svg#gh-dark-mode-only)

- Dispose of the tail node.

  ![Singly-Linked-List show-in-dark](assets/singly_linked_list_delete_ending_03_dark.svg#gh-light-mode-only)
  ![Singly-Linked-List show-in-light](assets/singly_linked_list_delete_ending_03_light.svg#gh-dark-mode-only)

```python
    def delete_at_end(self) -> T:
        """Remove and return the tail value. O(n): needs the second-to-last node.

        Raises:
            IndexError: If the list is empty.
        """
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        if self.head.next is None:  # only one node
            return self.delete_at_beginning()
        previous = self._node_at(self.size - 2)
        removed = previous.next
        if removed is None:
            raise IndexError("List is corrupted: size does not match the nodes")
        previous.next = None
        self.size -= 1
        return removed.data
```

**Time Complexity:** $O(n)$ - must reach the second-to-last node.
**Space Complexity:** $O(1)$

#### Deleting an Intermediate Node in Singly Linked List

In this case, the node to be removed is always located between two nodes. Head and tail links are not updated in this case. Such a removal can be done in two steps:

- Similar to the previous case, maintain the previous node while traversing the list. Once we find the node to be deleted, change the previous node’s next pointer to the
  next pointer of the node to be deleted.

![Singly-Linked-List show-in-dark](assets/singly_linked_list_delete_position_01_dark.svg#gh-light-mode-only)
![Singly-Linked-List show-in-light](assets/singly_linked_list_delete_position_01_light.svg#gh-dark-mode-only)

- Dispose of the current node to be deleted.

![Singly-Linked-List show-in-dark](assets/singly_linked_list_delete_position_02_dark.svg#gh-light-mode-only)
![Singly-Linked-List show-in-light](assets/singly_linked_list_delete_position_02_light.svg#gh-dark-mode-only)

```python
    def delete_at(self, position: int) -> T:
        """Remove and return the value at index ``position``.

        Raises:
            IndexError: If the list is empty, or ``position`` is negative or
                greater than or equal to ``size``.
        """
        if self.size == 0:
            raise IndexError(f"Position {position} out of range (list is empty)")
        if position < 0 or position >= self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size - 1})")
        if position == 0:
            return self.delete_at_beginning()
        previous = self._node_at(position - 1)
        removed = previous.next
        if removed is None:
            raise IndexError("List is corrupted: size does not match the nodes")
        previous.next = removed.next
        removed.next = None
        self.size -= 1
        return removed.data
```

**Time Complexity:** $O(n)$ worst case (walks to the node before `position`) and $O(1)$ when deleting the head.
**Space Complexity:** $O(1)$.

### Deleting Singly Linked List

This works by storing the current node in some temporary variable and freeing the current node. After freeing the current node, go to the next node with a temporary variable and repeat this process for all nodes.

```python
    def delete_list(self) -> int:
        """Remove every node and return how many were removed. O(n) time, O(1) space.

        The list is reset to empty *first*, so it is never left half-deleted.
        Each node is then unlinked one at a time: this frees nodes immediately
        and avoids a deep recursive deallocation chain on very long lists.
        """
        current = self.head
        removed_count = self.size
        self.head = None
        self.size = 0
        while current is not None:
            next_node = current.next
            current.next = None  # break the link so the node can be freed now
            current = next_node
        return removed_count

    clear = delete_list  # familiar alias, like list.clear()
```

**Time Complexity**: $O(n)$ - every node is visited exactly once.
**Space Complexity**: $O(1)$ - no recursion and no extra data structures.

---

## 3.7 Doubly Linked Lists

The advantage of a doubly linked list is that given a node in the list, we can navigate in both directions. We can delete a node even if we don't have its predecessor's address since each node has a prev pointer pointing backward.

All of the code in this section is in [`doubly_linked_list.py`](implementation/doubly_linked_list.py).

```python
T = TypeVar("T")


class DLLNode(Generic[T]):
    """A doubly linked list node."""

    __slots__ = ("data", "next", "prev")

    def __init__(
        self,
        data: T,
        prev: Optional[DLLNode[T]] = None,
        next_node: Optional[DLLNode[T]] = None,
    ) -> None:
        self.data = data
        self.prev = prev
        self.next = next_node
```

```python
class DoublyLinkedList(Generic[T]):
    """A doubly linked list with O(1) operations at both ends.

    Positions are 0-based. Methods raise ``IndexError`` for invalid positions or
    when deleting from an empty list.
    """

    def __init__(self) -> None:
        self.head: Optional[DLLNode[T]] = None
        self.tail: Optional[DLLNode[T]] = None
        self.size = 0

    def _get_node(self, position: int) -> DLLNode[T]:
        """Return the node at ``position``, walking from the nearer end.

        Callers guarantee ``0 <= position < size``.
        Time O(min(position, size - position)), space O(1).
        """
        forward = position <= self.size // 2
        node = self.head if forward else self.tail
        steps = position if forward else self.size - 1 - position
        for _ in range(steps):
            if node is None:
                break
            node = node.next if forward else node.prev
        if node is None:
            raise IndexError(f"Position {position} out of range")
        return node

    def __len__(self) -> int:
        return self.size

    def __iter__(self) -> Iterator[T]:
        """Yield values from head to tail."""
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

    def __reversed__(self) -> Iterator[T]:
        """Yield values from tail to head."""
        current = self.tail
        while current is not None:
            yield current.data
            current = current.prev

    def __str__(self) -> str:
        if self.head is None:
            return "None"
        return "None <-> " + " <-> ".join(map(str, self)) + " <-> None"
```

### Doubly Linked List Insertion

Insertion into a doubly linked list involves modifying both the next and prev pointers. The three insertion scenarios are: inserting at the beginning, at the end, and in the middle of the list.

#### Inserting a Node in Doubly Linked List at the Beginning

In this case, new node is inserted before the head node. Previous and next pointers need to be modified and it can be done in two steps:

- Update the right pointer of the new node to point to the current head node (dotted link in below figure) and also make left pointer of new node as NULL.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_insert_beginning_01_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_insert_beginning_01_light.svg#gh-dark-mode-only)

- Update head node’s left pointer to point to the new node and make new node as head. Head

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_insert_beginning_02_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_insert_beginning_02_light.svg#gh-dark-mode-only)

```python
    def insert_at_beginning(self, data: T) -> None:
        """Insert ``data`` at the head. O(1)."""
        new_node = DLLNode(data, next_node=self.head)
        if self.head is None:
            self.tail = new_node
        else:
            self.head.prev = new_node
        self.head = new_node
        self.size += 1
```

#### Inserting a Node in Doubly Linked List at the Ending

In this case, traverse the list till the end and insert the new node.

- New node right pointer points to NULL and left pointer points to the end of the list.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_insert_ending_01_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_insert_ending_01_light.svg#gh-dark-mode-only)

- Update right pointer of last node to point to new node.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_insert_ending_02_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_insert_ending_02_light.svg#gh-dark-mode-only)

```python
    def insert_at_end(self, data: T) -> None:
        """Insert ``data`` at the tail. O(1): the tail pointer avoids any traversal."""
        new_node = DLLNode(data, prev=self.tail)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node
        self.size += 1
```

#### Inserting a Node in Doubly Linked List at the Middle

As discussed in singly linked lists, traverse the list to the position node and insert the new node.

- New node right pointer points to the next node of the position node where we want to insert the new node. Also, new node left pointer points to the position node.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_insert_position_01_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_insert_position_01_light.svg#gh-dark-mode-only)

- Position node right pointer points to the new node and the next node of position node left pointer points to new node.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_insert_position_02_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_insert_position_02_light.svg#gh-dark-mode-only)

```python
    def insert_at(self, position: int, data: T) -> None:
        """Insert ``data`` so it lands at index ``position``.

        ``position == size`` appends at the tail.

        Raises:
            IndexError: If ``position`` is negative or greater than ``size``.
        """
        if position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size})")
        if position == self.size:  # append (also covers the empty list)
            self.insert_at_end(data)
        elif position == 0:
            self.insert_at_beginning(data)
        else:  # middle: place the new node before the current occupant
            after = self._get_node(position)
            before = after.prev
            new_node = DLLNode(data, prev=before, next_node=after)
            if before is not None:
                before.next = new_node
            after.prev = new_node
            self.size += 1
```

### Doubly Linked List Deletion

Deleting a node in a doubly linked list involves updating the `prev` and `next` pointers of adjacent nodes to maintain the list structure. There are three main cases:

1. Deleting the first node (Head): Update the head to the second node and set its `prev` pointer to `None`.
2. Deleting the last node (Tail): Update the second-to-last node's `next` pointer to `None`.
3. Deleting an intermediate node: Update the previous node's `next` pointer and the next node's `prev` pointer to bypass the node being deleted.

Key Point: Always handle empty lists and single-node lists to avoid invalid pointer references.

#### Deleting the First Node in Doubly Linked List

In this case, the first node (current head node) is removed from the list. It can be done in two steps:

- Create a temporary node which will point to the same node as that of head.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_delete_beginning_01_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_delete_beginning_01_light.svg#gh-dark-mode-only)

- Now, move the head nodes pointer to the next node and change the heads left pointer to NULL. Then, dispose of the temporary node.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_delete_beginning_02_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_delete_beginning_02_light.svg#gh-dark-mode-only)

```python
    def delete_at_beginning(self) -> T:
        """Remove and return the head value. O(1).

        Raises:
            IndexError: If the list is empty.
        """
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.head
        self.head = removed.next
        if self.head is None:  # list became empty
            self.tail = None
        else:
            self.head.prev = None
        removed.next = None
        self.size -= 1
        return removed.data
```

#### Deleting the Last Node in Doubly Linked List

This operation is a bit trickier than removing the first node, because the algorithm should find a node, which is previous to the tail first. This can be done in three steps:

- Traverse the list and while traversing maintain the previous node address also. By the time we reach the end of the list, we will have two pointers, one pointing to the tail and the other pointing to the node before the tail.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_delete_ending_01_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_delete_ending_01_light.svg#gh-dark-mode-only)

- Update the next pointer of previous node to the tail node with NULL.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_delete_ending_02_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_delete_ending_02_light.svg#gh-dark-mode-only)

- Dispose the tail node.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_delete_ending_03_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_delete_ending_03_light.svg#gh-dark-mode-only)

```python
    def delete_at_end(self) -> T:
        """Remove and return the tail value. O(1): ``tail.prev`` is the new last node.

        Raises:
            IndexError: If the list is empty.
        """
        if self.tail is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.tail
        self.tail = removed.prev
        if self.tail is None:  # list became empty
            self.head = None
        else:
            self.tail.next = None
        removed.prev = None
        self.size -= 1
        return removed.data
```

#### Deleting an Intermediate Node in Doubly Linked List

In this case, the node to be removed is always located between two nodes, and the head and tail links are not updated. The removal can be done in two steps:

- Similar to the previous case, maintain the previous node while also traversing the list. Upon locating the node to be deleted, change the previous node’s next pointer to the next node of the node to be deleted.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_delete_position_01_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_delete_position_01_light.svg#gh-dark-mode-only)

- Dispose of the current node to be deleted.

  ![Doubly-Linked-List show-in-dark](assets/doubly_linked_list_delete_position_02_dark.svg#gh-light-mode-only)
  ![Doubly-Linked-List show-in-light](assets/doubly_linked_list_delete_position_02_light.svg#gh-dark-mode-only)

```python
    def delete_at(self, position: int) -> T:
        """Remove and return the value at index ``position``.

        Raises:
            IndexError: If the list is empty, or ``position`` is negative or
                greater than or equal to ``size``.
        """
        if self.size == 0:
            raise IndexError(f"Position {position} out of range (list is empty)")
        if position < 0 or position >= self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size - 1})")
        if position == 0:
            return self.delete_at_beginning()
        if position == self.size - 1:
            return self.delete_at_end()
        node = self._get_node(position)  # interior node: both neighbours exist
        before, after = node.prev, node.next
        if before is None or after is None:
            raise IndexError("List is corrupted: interior node lacks a neighbour")
        before.next = after
        after.prev = before
        node.prev = node.next = None  # detach the removed node completely
        self.size -= 1
        return node.data
```

---

## 3.8 Circular Linked Lists

A circular linked list does not have an ending node pointing to NULL; instead, the final node's next pointer links back to the head. Traversal must be handled carefully to avoid infinite loops.

All of the code in this section is in [`circular_linked_list.py`](implementation/circular_linked_list.py). `CircularLinkedList` keeps a reference to the **tail**; the head is always `tail.next`, which makes insertion at both ends $O(1)$.

```python
T = TypeVar("T")


class CLLNode(Generic[T]):
    """A circular linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: T, next_node: Optional[CLLNode[T]] = None) -> None:
        self.data = data
        self.next = next_node
```

```python
class CircularLinkedList(Generic[T]):
    """A circular linked list that keeps a reference to its tail."""

    def __init__(self) -> None:
        self.tail: Optional[CLLNode[T]] = None
        self.size = 0

    @property
    def head(self) -> Optional[CLLNode[T]]:
        """The first node (``tail.next``), or ``None`` if the list is empty."""
        return None if self.tail is None else self.tail.next

    def __len__(self) -> int:
        return self.size

    def __iter__(self) -> Iterator[T]:
        """Yield values from the head once around; ``size`` bounds the loop."""
        node = self.head
        for _ in range(self.size):
            if node is None:
                return
            yield node.data
            node = node.next

    def __str__(self) -> str:
        head = self.head
        if head is None:
            return "None"
        return " -> ".join(map(str, self)) + f" -> (back to {head.data})"
```

### Counting Nodes in a Circular Linked List

![Circular-Linked-List show-in-dark](assets/circular_linked_list_01_dark.svg#gh-light-mode-only)
![Circular-Linked-List show-in-light](assets/circular_linked_list_01_light.svg#gh-dark-mode-only)

To count nodes in a circular linked list, we traverse the list starting from the head using a dummy pointer and count elements until the pointer wraps around back to the head.

```python
def circular_list_length(head: Optional[CLLNode[Any]]) -> int:
    """Count the nodes of the circular list that contains ``head``.

    Args:
        head: Any node of the circle, or ``None`` for an empty list.

    Returns:
        The number of nodes. Time O(n), space O(1).
    """
    if head is None:
        return 0
    count = 1
    current = head.next
    while current is not None and current is not head:
        count += 1
        current = current.next
    return count
```

### Printing the Contents of a Circular Linked List

We visit the contents of each node starting with the head, then move to the next node, and continue until we arrive back at the head node. The function yields the values rather than printing them, so the caller decides how to display them, for example `print(*circular_list_values(head))`.

```python
def circular_list_values(head: Optional[CLLNode[T]]) -> Iterator[T]:
    """Yield each value once, starting at ``head`` and stopping after one lap.

    Args:
        head: Any node of the circle, or ``None`` for an empty list.
    """
    if head is None:
        return
    current: Optional[CLLNode[T]] = head
    while current is not None:
        yield current.data
        current = current.next
        if current is head:
            return
```

### Inserting a Node at the Front of a Circular Linked List

Inserting at the front is identical to inserting at the end, except that the head pointer is updated to point to the newly inserted node. In the tail-based implementation the new node is linked between the tail and the old head, and the tail is left unchanged, so the new node becomes the head.

- Create a new node and initially keep its next pointer pointing to itself.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_insert_beginning_01_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_insert_beginning_01_light.svg#gh-dark-mode-only)

- Update the next pointer of the new node with the head node and also traverse the list until the tail. That means in a circular list we should stop at the node which is its previous node in the list.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_insert_beginning_02_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_insert_beginning_02_light.svg#gh-dark-mode-only)

- Update the previous head node in the list to point to the new node.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_insert_beginning_03_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_insert_beginning_03_light.svg#gh-dark-mode-only)

- Make the new node as the head.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_insert_beginning_04_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_insert_beginning_04_light.svg#gh-dark-mode-only)

```python
    def _link_after_tail(self, data: T) -> CLLNode[T]:
        """Link a new node between the tail and the head; return it."""
        new_node: CLLNode[T] = CLLNode(data)
        if self.tail is None:
            new_node.next = new_node
            self.tail = new_node
        else:
            new_node.next = self.tail.next
            self.tail.next = new_node
        self.size += 1
        return new_node

    def insert_at_beginning(self, data: T) -> None:
        """Insert ``data`` at the head. O(1)."""
        self._link_after_tail(data)  # the tail is unchanged: the new node is the head
```

### Inserting a Node at the End of a Circular Linked List

The new node is placed immediately after the tail node, which is the node whose next pointer points back to the head.

- Create a new node and initially keep its next pointer pointing to itself.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_insert_ending_01_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_insert_ending_01_light.svg#gh-dark-mode-only)

- Update the next pointer of the new node with the head node and also traverse the list to the tail. That means in a circular list we should stop at the node whose next node is head.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_insert_ending_02_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_insert_ending_02_light.svg#gh-dark-mode-only)

- Update the next pointer of the previous node to point to the new node and we get the list as shown below.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_insert_ending_03_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_insert_ending_03_light.svg#gh-dark-mode-only)

```python
    def insert_at_end(self, data: T) -> None:
        """Insert ``data`` at the tail. O(1): the tail pointer avoids any traversal."""
        self.tail = self._link_after_tail(data)  # same link-in step; it becomes the tail
```

### Deleting the First Node in a Circular List

The first node can be deleted by replacing the next field of the tail node with the next field of the first node.

- Find the tail node of the linked list by traversing the list. Tail node is the previous node to the head node which we want to delete.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_delete_beginning_01_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_delete_beginning_01_light.svg#gh-dark-mode-only)

- Create a temporary node which will point to the head. Also, update the tail nodes next pointer to point to next node of head (as shown below).

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_delete_beginning_02_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_delete_beginning_02_light.svg#gh-dark-mode-only)

- Now, move the head pointer to next node. Create a temporary node which will point to head. Also, update the tail nodes next pointer to point to next node of head (as shown below).

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_delete_beginning_03_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_delete_beginning_03_light.svg#gh-dark-mode-only)

```python
    def delete_at_beginning(self) -> T:
        """Remove and return the head value. O(1).

        Raises:
            IndexError: If the list is empty.
        """
        if self.tail is None or self.tail.next is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.tail.next
        if removed is self.tail:  # only one node
            self.tail = None
        else:
            self.tail.next = removed.next
        removed.next = None
        self.size -= 1
        return removed.data
```

### Deleting the Last Node in a Circular Linked List

To delete the last node, the list must be traversed to reach the second-to-last node, which is then made to point back to the head.

- Traverse the list and find the tail node and its previous node.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_delete_ending_01_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_delete_ending_01_light.svg#gh-dark-mode-only)

- Update the next pointer of tail node’s previous node to point to head.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_delete_ending_02_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_delete_ending_02_light.svg#gh-dark-mode-only)

- Dispose of the tail node.

  ![Circular-Linked-List show-in-dark](assets/circular_linked_list_delete_ending_03_dark.svg#gh-light-mode-only)
  ![Circular-Linked-List show-in-light](assets/circular_linked_list_delete_ending_03_light.svg#gh-dark-mode-only)

```python
    def delete_at_end(self) -> T:
        """Remove and return the tail value. O(n): must reach the node before the tail.

        Raises:
            IndexError: If the list is empty.
        """
        if self.tail is None:
            raise IndexError("Cannot delete from an empty list")
        if self.tail.next is self.tail:  # only one node
            return self.delete_at_beginning()
        previous = self.tail.next  # start at the head
        while previous is not None and previous.next is not self.tail:
            previous = previous.next
        if previous is None:
            raise IndexError("List is corrupted: the tail is unreachable")
        removed = self.tail
        previous.next = removed.next  # previous now points back to the head
        self.tail = previous
        removed.next = None
        self.size -= 1
        return removed.data
```

---

## 3.9 A Memory-efficient Doubly Linked List

- A conventional doubly linked list node stores **data + prev + next** (two pointers).
- A memory-efficient (**XOR**) doubly linked list stores only **data + ptrdiff** (one pointer field), cutting pointer overhead in half.
- `ptrdiff = address(prev) ⊕ address(next)`. For the head, prev is `NULL` (0); for the tail, next is `NULL` (0).
- You can move in either direction by XOR-ing a node's `ptrdiff` with the address of the node you came from.
- Cost: slightly slower traversal (one XOR per step), you must always carry the previous node while walking, and you can never start from "just a node".

### Conventional vs. XOR Node

![Node comparison show-in-dark](assets/xor_node_comparison_light.svg#gh-dark-mode-only)
![Node comparison show-in-light](assets/xor_node_comparison_dark.svg#gh-light-mode-only)

| Property                    | Conventional doubly linked | XOR linked list                  |
| --------------------------- | -------------------------- | -------------------------------- |
| Pointer fields per node     | 2 (`prev`, `next`)         | 1 (`ptrdiff`)                    |
| Pointer bytes (64-bit)      | 16 B                       | 8 B                              |
| Traverse forward / backward | O(n) / O(n)                | O(n) / O(n), one XOR per step    |
| Reverse the whole list      | O(n)                       | **O(1)**, swap `head` and `tail` |
| Delete a node given only it | O(1)                       | Not possible, needs a neighbor   |
| Safe with garbage collector | Yes                        | **No**, hidden references        |
| Easy to debug               | Yes                        | No, pointers are scrambled       |

### Pointer Differences in a List

For the list `A ⇄ B ⇄ C ⇄ D`:

| Node | ptrdiff    |
| ---- | ---------- |
| A    | `NULL ⊕ B` |
| B    | `A ⊕ C`    |
| C    | `B ⊕ D`    |
| D    | `C ⊕ NULL` |

![XOR Linked List show-in-dark](assets/xor_linked_list_light.svg#gh-dark-mode-only)
![XOR Linked List show-in-light](assets/xor_linked_list_dark.svg#gh-light-mode-only)

The diagram uses these illustrative addresses, so you can check every value by hand:

| Node | Address | prev    | next    | ptrdiff stored          |
| ---- | ------- | ------- | ------- | ----------------------- |
| A    | `0x100` | `0x000` | `0x240` | `0x000 ⊕ 0x240 = 0x240` |
| B    | `0x240` | `0x100` | `0x3A0` | `0x100 ⊕ 0x3A0 = 0x2A0` |
| C    | `0x3A0` | `0x240` | `0x4F0` | `0x240 ⊕ 0x4F0 = 0x6B0` |
| D    | `0x4F0` | `0x3A0` | `0x000` | `0x3A0 ⊕ 0x000 = 0x3A0` |

### Why Does It Work?

It relies on these XOR properties:

- `X ⊕ X = 0`
- `X ⊕ 0 = X`
- `X ⊕ Y = Y ⊕ X` (commutative)
- `(X ⊕ Y) ⊕ Z = X ⊕ (Y ⊕ Z)` (associative)

Suppose we are at node **C** (`ptrdiff = B ⊕ D`):

- Move back to B: `(B ⊕ D) ⊕ D = B`, since `D ⊕ D = 0`.
- Move forward to D: `(B ⊕ D) ⊕ B = D`, since `B ⊕ B = 0`.

General rule, for any node `cur`:

```text
next = cur.ptrdiff ⊕ prev      (walking forward)
prev = cur.ptrdiff ⊕ next      (walking backward)
```

So a single pointer field is enough to move back and forth, with minimal loss of timing efficiency.

### Traversal Walk-through

**Forward from the head** (`prev` starts as `0`):

| Step | cur (addr) | prev    | `cur.ptrdiff ⊕ prev`    | next =     |
| ---- | ---------- | ------- | ----------------------- | ---------- |
| 1    | A `0x100`  | `0x000` | `0x240 ⊕ 0x000 = 0x240` | B          |
| 2    | B `0x240`  | `0x100` | `0x2A0 ⊕ 0x100 = 0x3A0` | C          |
| 3    | C `0x3A0`  | `0x240` | `0x6B0 ⊕ 0x240 = 0x4F0` | D          |
| 4    | D `0x4F0`  | `0x3A0` | `0x3A0 ⊕ 0x3A0 = 0x000` | NULL, stop |

**Backward from the tail** uses the exact same loop, starting at D with `prev = 0`:
D → C → B → A. Nothing else changes, because `ptrdiff` is symmetric in prev and next.
This is also why **reversing the whole list is O(1)**: just swap `head` and `tail`.

### Core Operations

Let `P` and `Q` be the neighbors of the node `N` we work on (use `0` for `NULL`).

| Operation                      | Pointer updates                                                 |
| ------------------------------ | --------------------------------------------------------------- |
| Insert `N` between `P` and `Q` | `N.ptrdiff = P ⊕ Q`, `P.ptrdiff ^= Q ⊕ N`, `Q.ptrdiff ^= P ⊕ N` |
| Delete `N` between `P` and `Q` | `P.ptrdiff ^= N ⊕ Q`, `Q.ptrdiff ^= N ⊕ P`, then free `N`       |
| Push at head                   | Insert with `P = NULL`, `Q = old head`                          |
| Push at tail                   | Insert with `P = old tail`, `Q = NULL`                          |
| Reverse                        | Swap `head` and `tail`                                          |

Why the delete formula works: `P.ptrdiff = (prev of P) ⊕ N`. XOR-ing with `N ⊕ Q` cancels `N`
and leaves `(prev of P) ⊕ Q`, which is exactly what `P` needs once `Q` becomes its next.

| Operation (given the needed neighbors) | Time                         | Extra space |
| -------------------------------------- | ---------------------------- | ----------- |
| Access / search by value               | O(n)                         | O(1)        |
| Insert / delete at either end          | O(1)                         | O(1)        |
| Insert / delete in the middle          | O(n) to find, O(1) to change | O(1)        |
| Reverse                                | O(1)                         | O(1)        |

### Node Definition

Since Python does not support direct memory pointers or XOR on object references, this concept is conventionally implemented in C/C++. We can logically model the node as follows (source: [`xor_linked_list.py`](implementation/xor_linked_list.py)):

```python
class XORNode:
    """A node of a memory-efficient doubly linked list.

    Attributes:
        data: The stored value.
        ptrdiff: ``address(prev) ^ address(next)``; ``0`` stands for no neighbour.
    """

    __slots__ = ("data", "ptrdiff")

    def __init__(self, data: int = 0) -> None:
        self.data = data
        self.ptrdiff = 0
```

### Pitfalls and Limits

- **Garbage-collected languages** (Java, Python, Go, C#) can move or free objects they cannot "see" through a XOR-ed value, so the technique is unsafe there.
- **Pointer provenance and alignment:** converting pointers to integers and back is only well-defined with `uintptr_t`, and optimizing compilers or static analyzers may complain.
- **No standalone node access:** a single node is useless without one neighbor's address, so you cannot delete or insert "at a node" directly.
- **Harder debugging:** debuggers and memory tools cannot follow `ptrdiff`, and a single corrupted value breaks both directions.
- **Not thread-friendly:** every update touches the node and both neighbors, which makes lock-free versions hard.
- **Small benefit on modern hardware:** you save one pointer per node, but the extra XOR work and poorer tooling rarely pay off outside memory-starved systems.

**Use it when** memory is extremely tight (embedded systems, huge lists of tiny nodes) and you control the language runtime.
**Avoid it when** you need safety, debuggability, concurrency, or a managed runtime.

---

## 3.10 Unrolled Linked Lists

Unrolled linked lists store multiple elements in each node (often called blocks) to improve memory locality and reduce pointer overhead. Within each block, a circular linked list connects the nodes.

The code in this section is in [`unrolled_linked_list.py`](implementation/unrolled_linked_list.py).

```python
class UnrolledNode:
    """One element inside a block's circular list."""

    __slots__ = ("next", "value")

    def __init__(self, value: int = 0) -> None:
        self.value = value
        self.next: Optional[UnrolledNode] = None


class UnrolledBlock:
    """A block holding several elements connected by a circular list."""

    __slots__ = ("head", "next", "node_count")

    def __init__(self) -> None:
        self.next: Optional[UnrolledBlock] = None
        self.head: Optional[UnrolledNode] = None
        self.node_count = 0
```

![Unrolled-Linked-List show-in-dark](assets/unrolled_linked_list_dark.svg#gh-light-mode-only)
![Unrolled-Linked-List show-in-light](assets/unrolled_linked_list_light.svg#gh-dark-mode-only)

In an unrolled linked list of at most n elements, every block except the last holds exactly √n elements, so there are at most √n blocks.

### Searching for an element in Unrolled Linked Lists

We can search for the kth element in \(O(\sqrt{n})\) time. First, we traverse the list of blocks to find the block containing the target element, and then locate the element in that block's circular list. Within a block, `head` points at the first element and the circular links run from the first element toward the last, so the element at position `r` of a block with `m` elements is `m + 1 - r` steps after `head`. The helper `build_unrolled_list` creates blocks in this layout.

![Unrolled-Linked-List show-in-dark](assets/unrolled_linked_list_searching_dark.svg#gh-light-mode-only)
![Unrolled-Linked-List show-in-light](assets/unrolled_linked_list_searching_light.svg#gh-dark-mode-only)

```python
def search_unrolled_element(
    first_block: Optional[UnrolledBlock], k: int, block_size: int
) -> Optional[UnrolledNode]:
    """Find the k-th element (1-based) of an unrolled linked list.

    Args:
        first_block: The first block of the list.
        k: 1-based position of the element to find.
        block_size: The number of elements in every block except the last.

    Returns:
        The node holding the k-th element, or ``None`` if ``k`` is out of range.
    """
    if k < 1 or block_size < 1:
        return None
    block = first_block
    for _ in range((k + block_size - 1) // block_size - 1):  # hop to block ceil(k / B)
        if block is None:
            return None
        block = block.next
    if block is None:
        return None
    position = k % block_size or block_size  # 1-based position inside the block
    if position > block.node_count:
        return None
    node = block.head
    for _ in range(block.node_count + 1 - position):
        if node is None:
            return None
        node = node.next
    return node
```

```python
def _make_block(values: Sequence[int]) -> UnrolledBlock:
    """Create a block whose circular list holds ``values`` in the layout above."""
    nodes = [UnrolledNode(value) for value in values]
    for index in range(1, len(nodes)):
        nodes[index].next = nodes[index - 1]  # element r points at element r - 1
    nodes[0].next = nodes[-1]  # the first element points at the last, closing the circle
    block = UnrolledBlock()
    block.head = nodes[0]
    block.node_count = len(nodes)
    return block


def build_unrolled_list(values: Iterable[int], block_size: int) -> Optional[UnrolledBlock]:
    """Build an unrolled list from ``values`` and return its first block.

    Args:
        values: The elements, in order.
        block_size: Maximum elements per block; must be positive.

    Raises:
        ValueError: If ``block_size`` is not positive.
    """
    if block_size <= 0:
        raise ValueError("block_size must be positive")
    items = list(values)
    first: Optional[UnrolledBlock] = None
    previous: Optional[UnrolledBlock] = None
    for start in range(0, len(items), block_size):
        block = _make_block(items[start : start + block_size])
        if previous is None:
            first = block
        else:
            previous.next = block
        previous = block
    return first
```

### Inserting an element in Unrolled Linked Lists

When inserting a node, we have to re-arrange nodes in the blocks to maintain the invariant that each block (except the last one) contains exactly \(\lceil\sqrt{n}\rceil\) elements. Shifting elements between blocks takes only \(O(1)\) time.

![Unrolled-Linked-List show-in-dark](assets/unrolled_linked_list_inserting_dark.svg#gh-light-mode-only)
![Unrolled-Linked-List show-in-light](assets/unrolled_linked_list_inserting_light.svg#gh-dark-mode-only)

### Performing Shift Operation

Each shift (remove a node from one block's tail, insert it at the next block's head) takes $O(1)$, and there are at most $O(\sqrt{n})$ blocks and so at most $O(\sqrt{n})$ shifts, so insertion in an unrolled linked list takes $O(\sqrt{n})$ time overall.

1. Save a temporary pointer `temp` to the tail node of $A$, which is the node being shifted.
   ![Unrolled-Linked-List show-in-dark](assets/unrolled_linked_list_shift_operation_01_dark.svg#gh-light-mode-only)
   ![Unrolled-Linked-List show-in-light](assets/unrolled_linked_list_shift_operation_01_light.svg#gh-dark-mode-only)
2. In block $A$, update the `next` pointer of the head node so that it points to the second-to-last node. This detaches the tail node from $A$ while keeping $A$ circular.
   ![Unrolled-Linked-List show-in-dark](assets/unrolled_linked_list_shift_operation_02_dark.svg#gh-light-mode-only)
   ![Unrolled-Linked-List show-in-light](assets/unrolled_linked_list_shift_operation_02_light.svg#gh-dark-mode-only)
3. Set the `next` pointer of the detached node (`temp`) to the tail node of $B$, so that it will sit inside $B$'s circular structure.
   ![Unrolled-Linked-List show-in-dark](assets/unrolled_linked_list_shift_operation_03_dark.svg#gh-light-mode-only)
   ![Unrolled-Linked-List show-in-light](assets/unrolled_linked_list_shift_operation_03_light.svg#gh-dark-mode-only)
4. Update the `next` pointer of $B$'s head node to point to `temp`, linking the detached node into $B$ directly after the head.
   ![Unrolled-Linked-List show-in-dark](assets/unrolled_linked_list_shift_operation_04_dark.svg#gh-light-mode-only)
   ![Unrolled-Linked-List show-in-light](assets/unrolled_linked_list_shift_operation_04_light.svg#gh-dark-mode-only)
5. Set the head pointer of $B$ to `temp`, so that it becomes the new head node of $B$.
   ![Unrolled-Linked-List show-in-dark](assets/unrolled_linked_list_shift_operation_05_dark.svg#gh-light-mode-only)
   ![Unrolled-Linked-List show-in-light](assets/unrolled_linked_list_shift_operation_05_light.svg#gh-dark-mode-only)
6. Discard `temp`. The shift is complete: the original tail node of $A$ is now the head node of $B$.
   ![Unrolled-Linked-List show-in-dark](assets/unrolled_linked_list_shift_operation_06_dark.svg#gh-light-mode-only)
   ![Unrolled-Linked-List show-in-light](assets/unrolled_linked_list_shift_operation_06_light.svg#gh-dark-mode-only)

**Performance.**

Unrolled linked lists improve both speed and space over ordinary linked lists. By packing a small number of elements (ideally fitting a cache line) into each contiguous block, they achieve better spatial locality and fewer cache misses. At the same time, the number of pointers drops from \(\Theta(n)\) to \(\Theta(n/m)\), yielding noticeable memory savings when elements are small.

---

## 3.11 Skip Lists

Binary search trees work well for ordered dictionaries when insertions are random, but ordered sequences produce degenerate linear-height trees. Offline randomization is usually impossible because queries must be answered online, so classical balanced trees enforce structural invariants via rotations after every update.

Skip lists offer a probabilistic alternative. Each node is assigned a random height from a geometric distribution, creating a hierarchy of forward pointers that allow searches to skip large portions of the list. The resulting structure supports search, insertion, and deletion in expected \(O(\log n)\) time with high probability, while remaining far simpler to implement and analyze than deterministic balanced trees.

The node is defined in [`skip_list.py`](implementation/skip_list.py).

```python
class SkipNode:
    """A skip list node with one forward reference per level.

    Args:
        data: The stored value.
        level: Highest level index of the node (``0`` for a one-level node).

    Raises:
        ValueError: If ``level`` is negative.
    """

    __slots__ = ("data", "next")

    def __init__(self, data: Any = 0, level: int = 0) -> None:
        if level < 0:
            raise ValueError("level must be non-negative")
        self.data = data
        self.next: list[Optional[SkipNode]] = [None] * (level + 1)
```

### Skip Lists with One Level

![Skip-List show-in-dark](assets/skiplist_1_level_dark.svg#gh-light-mode-only)
![Skip-List show-in-light](assets/skiplist_1_level_light.svg#gh-dark-mode-only)

### Skip Lists with Two Levels

![Skip-List show-in-dark](assets/skiplist_2_levels_dark.svg#gh-light-mode-only)
![Skip-List show-in-light](assets/skiplist_2_levels_light.svg#gh-dark-mode-only)

### Skip Lists with Three Levels

![Skip-List show-in-dark](assets/skiplist_3_levels_dark.svg#gh-light-mode-only)
![Skip-List show-in-light](assets/skiplist_3_levels_light.svg#gh-dark-mode-only)

**Performance.**

In a conventional singly-linked list of \(n\) elements, a linear scan is required, resulting in \(\Theta(n)\) comparisons in the worst case. Augmenting every node with a second forward pointer that skips one intermediate node immediately halves the search cost to \(\lceil n/2\rceil + 1\). Extending the idea by attaching an additional pointer to every fourth node (pointing four nodes ahead) further reduces the worst-case number of comparisons to \(\lceil n/4\rceil + 2\).

Generalizing this construction yields the classic skip-list tower: a node that possesses \(i\) forward pointers is given a pointer that advances \(2^{i-1}\) positions. Under this geometric progression the expected search path length becomes \(O(\log n)\). Remarkably, the total number of extra pointers remains linear:
\[
n + \frac{n}{2} + \frac{n}{4} + \frac{n}{8} + \cdots = 2n.
\]
Thus the asymptotic space overhead is only a constant factor.

While ordinary binary search trees achieve \(O(\log n)\) expected time for search, insertion and deletion when the input is random, they degrade to \(\Theta(n)\) under ordered or nearly-ordered sequences. Skip lists, by contrast, deliver \(O(\log n)\) expected performance for the same operations on _every_ input distribution, matching the behaviour of a randomly built binary search tree without requiring the data to be presented in random order.

### Comparing Skip Lists and Unrolled Linked Lists

In simple terms, Skip Lists are sorted linked lists with two differences:

- The nodes in an ordinary list have one next reference. The nodes in a Skip List have many next references (also called forward references).
- The number of forward references for a given node is determined probabilistically.

We speak of a Skip List node having levels, one level per forward reference. The number of levels in a node is called the size of the node. In an ordinary sorted list, insert, remove, and find operations require sequential traversal of the list. This results in $O(n)$ performance per operation. Skip Lists allow intermediate nodes in the list to be skipped during a traversal - resulting in an expected performance of $O(logn)$ per operation.

---

## 3.12 Linked Lists: Problems & Solutions

The code for each problem lives in `implementation/`. Problems that are variants of the same task share a single module, which contains the problem statement, every solution, and runnable examples. Each module is self-contained and defines the node class it needs; in the problem modules a node is a small class with `data` and `next` fields:

```python
class Node:
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Optional[Node] = None) -> None:
        self.data = data
        self.next = next_node
```

| Problems               | Module                                                                        |
| ---------------------- | ----------------------------------------------------------------------------- |
| 2, 3, 4, 5             | [`nth_node_from_end.py`](implementation/nth_node_from_end.py)                 |
| 6, 7, 9, 11, 14        | [`cycle_detection.py`](implementation/cycle_detection.py)                     |
| 15                     | [`sorted_list_insert.py`](implementation/sorted_list_insert.py)               |
| 16, 32, 38             | [`reverse_linked_list.py`](implementation/reverse_linked_list.py)             |
| 17, 19, 20, 21, 22, 23 | [`intersection_of_lists.py`](implementation/intersection_of_lists.py)         |
| 24, 25, 26, 27         | [`middle_of_list.py`](implementation/middle_of_list.py)                       |
| 28                     | [`reverse_traversal.py`](implementation/reverse_traversal.py)                 |
| 29                     | [`list_length_parity.py`](implementation/list_length_parity.py)               |
| 31, 50, 56             | [`merging_lists.py`](implementation/merging_lists.py)                         |
| 35, 40                 | [`circular_list_problems.py`](implementation/circular_list_problems.py)       |
| 37                     | [`palindrome_list.py`](implementation/palindrome_list.py)                     |
| 39                     | [`indexed_linked_list.py`](implementation/indexed_linked_list.py)             |
| 41, 42                 | [`random_pointer_clone.py`](implementation/random_pointer_clone.py)           |
| 43                     | [`delete_node_given_pointer.py`](implementation/delete_node_given_pointer.py) |
| 44, 52                 | [`segregate_even_odd.py`](implementation/segregate_even_odd.py)               |
| 46, 47, 48, 49         | [`positional_nodes.py`](implementation/positional_nodes.py)                   |
| 53                     | [`add_numbers.py`](implementation/add_numbers.py)                             |

Problem 8 is conceptual and has no code.

### 2. Find $n^{th}$ node from the end of a Linked List

Start with the first node and count the number of nodes present after that node. If the number of nodes is less than $n-1$, then return $NULL$. Here $n = 1$ is the last node, and `None` is returned when `n` is not positive or exceeds the length of the list.

Source: [`nth_node_from_end.py`](implementation/nth_node_from_end.py)

```python
def nth_from_end_brute_force(head: Optional[Node], n: int) -> Optional[Node]:
    """Find the n-th node from the end by counting the nodes after each node."""
    if n <= 0:
        return None
    candidate = head
    while candidate is not None:
        count = 0
        current = candidate.next
        while current is not None and count < n:  # stop early once count cannot match
            count += 1
            current = current.next
        if count == n - 1 and current is None:  # exactly n - 1 nodes follow
            return candidate
        candidate = candidate.next
    return None
```

### 3. Can we improve the complexity of Problem-2?

Yes, we can use a hash table to store associations of \(\langle\text{position, node address}\rangle\) as keys and values. Once we know the length of the list M, we can locate the node at index \(M - n + 1\) directly.

Source: [`nth_node_from_end.py`](implementation/nth_node_from_end.py)

```python
def nth_from_end_hash(head: Optional[Node], n: int) -> Optional[Node]:
    """Find the n-th node from the end using a ``position -> node`` hash table."""
    if n <= 0:
        return None
    node_at: dict[int, Node] = {}
    position = 0
    current = head
    while current is not None:
        position += 1
        node_at[position] = current
        current = current.next
    if n > position:
        return None
    return node_at[position - n + 1]
```

### 4. Can we use the Problem-3 approach for solving Problem-2 without creating the hash table?

Yes. We can find the length of the list first by doing a single scan from head to tail. Then, we subtract n from the length and do a second scan to locate the target node.

Source: [`nth_node_from_end.py`](implementation/nth_node_from_end.py)

```python
def _list_length(head: Optional[Node]) -> int:
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next
    return length


def _advance(node: Optional[Node], steps: int) -> Optional[Node]:
    for _ in range(steps):
        if node is None:
            return None
        node = node.next
    return node


def nth_from_end_two_scans(head: Optional[Node], n: int) -> Optional[Node]:
    """Find the n-th node from the end with one scan for the length and one to the node."""
    if n <= 0:
        return None
    length = _list_length(head)
    if n > length:
        return None
    return _advance(head, length - n)
```

### 5. Can we solve Problem-2 in one scan?

Yes. We can use two pointers `trail` and `lead`, where both initially point to head. First, `lead` moves n - 1 nodes ahead. Then both pointers advance one node at a time until `lead` reaches the last node, so `trail` ends at the n-th node from the end.

Source: [`nth_node_from_end.py`](implementation/nth_node_from_end.py)

```python
def nth_from_end_two_pointers(head: Optional[Node], n: int) -> Optional[Node]:
    """Find the n-th node from the end in a single pass with two pointers."""
    if n <= 0:
        return None
    lead = _advance(head, n - 1)  # lead is n - 1 nodes ahead of trail
    if lead is None:
        return None
    trail = head
    while lead.next is not None and trail is not None:
        trail = trail.next
        lead = lead.next
    return trail
```

### 6. Check whether the given linked list is either NULL-terminated or ends in a cycle (cyclic)

A brute-force approach starts with the first node and checks, for every node, whether its next pointer matches the address of any node seen so far (from the head up to the node itself). Comparing only against the nodes seen so far keeps the scan finite even when the list is cyclic.

![linked_list_loop show-in-dark](assets/linked_list_loop_dark.svg#gh-light-mode-only)
![linked_list_loop show-in-light](assets/linked_list_loop_light.svg#gh-dark-mode-only)

Source: [`cycle_detection.py`](implementation/cycle_detection.py)

```python
def has_loop_brute_force(head: Optional[Node]) -> bool:
    """Check for a cycle by comparing every ``next`` with the nodes before it."""
    node = head
    position = 0  # index of ``node`` in the list
    while node is not None:
        probe = head
        for _ in range(position + 1):  # compare with head ... node only
            if probe is None:
                break
            if probe is node.next:
                return True
            probe = probe.next
        node = node.next
        position += 1
    return False
```

### 7. Can we use the hashing technique for solving Problem-6?

Yes. We can traverse the linked list and store each visited node's address in a hash table. If we encounter a node that already exists in the table, it indicates the presence of a loop.

Source: [`cycle_detection.py`](implementation/cycle_detection.py)

```python
def has_loop_hash(head: Optional[Node]) -> bool:
    """Check for a cycle by remembering visited nodes."""
    visited: set[int] = set()
    node = head
    while node is not None:
        if id(node) in visited:
            return True
        visited.add(id(node))
        node = node.next
    return False
```

### 8. Can we solve Problem-6 using the sorting technique?

No. A sorting-based approach requires us to take all the next pointer values, insert them into an array, and then sort them to find adjacent identical elements. However, if the list is cyclic, we will end up in an infinite loop trying to extract elements unless the length of the list is already known.

### 9. Can we solve the Problem-6 in O(n)?

Yes. Floyd's cycle-finding algorithm uses two pointers moving at different speeds (slow and fast). If a cycle exists, they will eventually meet.

Source: [`cycle_detection.py`](implementation/cycle_detection.py)

```python
def _meeting_node(head: Optional[Node]) -> Optional[Node]:
    """Return the node where Floyd's slow and fast pointers meet, or ``None``."""
    slow = fast = head
    while fast is not None and fast.next is not None and slow is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return slow
    return None


def has_loop_floyd(head: Optional[Node]) -> bool:
    """Check for a cycle with Floyd's cycle-finding algorithm."""
    return _meeting_node(head) is not None
```

### 11. Check whether the given linked list is NULL-terminated or not. If there is a cycle find the start node of the loop

After detecting a cycle, we reinitialize slow to the head. Both pointers then advance one node at a time; the point where they meet is the start of the loop.

Source: [`cycle_detection.py`](implementation/cycle_detection.py)

```python
def find_loop_start(head: Optional[Node]) -> Optional[Node]:
    """Return the first node of the cycle, or ``None`` if the list has no cycle."""
    meeting = _meeting_node(head)
    if meeting is None:
        return None
    slow: Optional[Node] = head
    while slow is not meeting and slow is not None and meeting is not None:
        slow = slow.next
        meeting = meeting.next
    return slow
```

### 14. Check whether the given linked list is NULL-terminated. If there is a cycle, find the length of the loop

After finding the loop, keep one pointer fixed and advance the other one node at a time until it reaches the fixed pointer again, incrementing a counter at each step. The function returns 0 for a list without a loop.

Source: [`cycle_detection.py`](implementation/cycle_detection.py)

```python
def find_loop_length(head: Optional[Node]) -> int:
    """Return the number of nodes in the cycle, or 0 if the list has no cycle."""
    meeting = _meeting_node(head)
    if meeting is None:
        return 0
    length = 1
    current = meeting.next
    while current is not None and current is not meeting:
        current = current.next
        length += 1
    return length
```

### 15. Insert a node in a sorted linked list

Traverse the list until you find a node whose value is greater than the new node's value, then insert the new node before that node.

Source: [`sorted_list_insert.py`](implementation/sorted_list_insert.py)

```python
def insert_in_sorted_list(head: Optional[Node], new_node: Node) -> Node:
    """Insert ``new_node`` into the sorted list starting at ``head``.

    Args:
        head: First node of a list sorted in non-decreasing order, or ``None``.
        new_node: The node to insert; its ``next`` is overwritten.

    Returns:
        The head of the list after insertion.
    """
    if head is None:
        new_node.next = None
        return new_node
    previous: Optional[Node] = None
    current: Optional[Node] = head
    while current is not None and current.data <= new_node.data:
        previous = current
        current = current.next
    new_node.next = current
    if previous is None:
        return new_node  # the new node becomes the head
    previous.next = new_node
    return head
```

### 16. Reverse a singly linked list

To reverse iteratively, we maintain a previous pointer, flip each node's next pointer to it, and advance until the end is reached. The recursive version reverses the rest of the list and then appends the head to its end.

Source: [`reverse_linked_list.py`](implementation/reverse_linked_list.py)

```python
def reverse_iterative(head: Optional[Node]) -> Optional[Node]:
    """Reverse the list iteratively by flipping each ``next`` pointer."""
    previous: Optional[Node] = None
    while head is not None:
        following = head.next
        head.next = previous
        previous = head
        head = following
    return previous


def reverse_recursive(head: Optional[Node]) -> Optional[Node]:
    """Reverse the list recursively (recursion depth equals the length)."""
    if head is None or head.next is None:
        return head
    second = head.next
    head.next = None
    reversed_rest = reverse_recursive(second)
    second.next = head
    return reversed_rest
```

### 17. Find the merging point of two intersecting singly linked lists

A brute-force approach compares each node pointer in the first list with every node pointer in the second list, which has a time complexity of \(O(mn)\). The functions return the merging node itself, or `None` if the lists do not intersect.

![merging_linked_lists show-in-dark](assets/merging_linked_lists_dark.svg#gh-light-mode-only)
![merging_linked_lists show-in-light](assets/merging_linked_lists_light.svg#gh-dark-mode-only)

Source: [`intersection_of_lists.py`](implementation/intersection_of_lists.py)

```python
def intersection_brute_force(list1: Optional[Node], list2: Optional[Node]) -> Optional[Node]:
    """Return the merge node by comparing every pair of nodes."""
    first = list1
    while first is not None:
        second = list2
        while second is not None:
            if first is second:
                return first
            second = second.next
        first = first.next
    return None
```

### 19. Can we solve Problem-17 using hash tables?

Yes. We can traverse the first list and store all node addresses in a hash table, then traverse the second list to find the first node that already exists in the hash table.

Source: [`intersection_of_lists.py`](implementation/intersection_of_lists.py)

```python
def intersection_hash(list1: Optional[Node], list2: Optional[Node]) -> Optional[Node]:
    """Return the merge node using a set of the first list's nodes."""
    seen: set[int] = set()
    node = list1
    while node is not None:
        seen.add(id(node))
        node = node.next
    node = list2
    while node is not None:
        if id(node) in seen:
            return node
        node = node.next
    return None
```

### 20. Can we use stacks for solving the Problem-17?

Yes. We can traverse both lists and push their node addresses onto two separate stacks, then compare the popped top elements from both stacks until they diverge.

Source: [`intersection_of_lists.py`](implementation/intersection_of_lists.py)

```python
def intersection_stack(list1: Optional[Node], list2: Optional[Node]) -> Optional[Node]:
    """Return the merge node by popping both lists' nodes from stacks."""
    stack1: list[Node] = []
    stack2: list[Node] = []
    node = list1
    while node is not None:
        stack1.append(node)
        node = node.next
    node = list2
    while node is not None:
        stack2.append(node)
        node = node.next
    merge: Optional[Node] = None
    while stack1 and stack2:
        top1, top2 = stack1.pop(), stack2.pop()
        if top1 is not top2:
            break
        merge = top1  # the last identical pair is the first shared node
    return merge
```

### 21. Is there any other way of solving Problem-17?

Yes. We can create an array and store all the next pointers from both lists in it, then find the first repeating element in the array.

Source: [`intersection_of_lists.py`](implementation/intersection_of_lists.py)

```python
def intersection_array(list1: Optional[Node], list2: Optional[Node]) -> Optional[Node]:
    """Return the merge node by finding the first repeated node in an array."""
    nodes: list[Node] = []
    for head in (list1, list2):
        node = head
        while node is not None:
            nodes.append(node)
            node = node.next
    seen: list[Node] = []
    for node in nodes:
        if any(node is other for other in seen):
            return node
        seen.append(node)
    return None
```

### 22. Can we combine sorting and search techniques to reduce the complexity for Problem-17?

Yes. We can insert all node addresses of the first list into an array and sort them, then perform a binary search on this sorted array for each node address in the second list.

Source: [`intersection_of_lists.py`](implementation/intersection_of_lists.py)

```python
def intersection_sort_search(list1: Optional[Node], list2: Optional[Node]) -> Optional[Node]:
    """Return the merge node by binary searching sorted node identities."""
    addresses: list[int] = []
    node = list1
    while node is not None:
        addresses.append(id(node))
        node = node.next
    addresses.sort()
    node = list2
    while node is not None:
        index = bisect_left(addresses, id(node))
        if index < len(addresses) and addresses[index] == id(node):
            return node
        node = node.next
    return None
```

### 23. Can we improve the complexity for Problem-17?

Yes. We calculate the lengths `length1` and `length2` of both lists, take their difference d, advance the pointer of the longer list by d steps, and then step through both lists in parallel until their nodes match.

Source: [`intersection_of_lists.py`](implementation/intersection_of_lists.py)

```python
def _length(head: Optional[Node]) -> int:
    length = 0
    while head is not None:
        length += 1
        head = head.next
    return length


def intersection_length_difference(list1: Optional[Node], list2: Optional[Node]) -> Optional[Node]:
    """Return the merge node by aligning the lists using their length difference."""
    length1, length2 = _length(list1), _length(list2)
    longer, shorter = (list1, list2) if length1 >= length2 else (list2, list1)
    for _ in range(abs(length1 - length2)):
        if longer is None:
            return None
        longer = longer.next
    while longer is not None and shorter is not None:
        if longer is shorter:
            return longer
        longer = longer.next
        shorter = shorter.next
    return None
```

### 24. How will you find the middle of the linked list?

The brute-force approach counts the number of nodes present after each node in the list and identifies the node that represents the middle point: the node where the number of nodes before it is equal to (or one less than) the number of nodes after it.

Source: [`middle_of_list.py`](implementation/middle_of_list.py)

```python
def middle_brute_force(head: Optional[Node]) -> Optional[Node]:
    """Find the middle node by counting the nodes after each node."""
    node = head
    before = 0  # nodes before ``node``
    while node is not None:
        after = 0
        probe = node.next
        while probe is not None:
            after += 1
            probe = probe.next
        if after in (before, before + 1):
            return node
        before += 1
        node = node.next
    return None
```

### 25. Can we improve the complexity of Problem-24?

Yes. We can traverse the list to find the total length M, then traverse the list a second time to locate the node at index \((M - 1) / 2\).

Source: [`middle_of_list.py`](implementation/middle_of_list.py)

```python
def middle_two_scans(head: Optional[Node]) -> Optional[Node]:
    """Find the middle node by measuring the length and walking to the middle."""
    length = 0
    node = head
    while node is not None:
        length += 1
        node = node.next
    node = head
    for _ in range((length - 1) // 2):
        if node is None:
            return None
        node = node.next
    return node
```

### 26. Can we use the hash table for solving Problem-24?

Yes. We can store the associations of positions and node addresses in a hash table while traversing, then retrieve the middle element using the computed length.

Source: [`middle_of_list.py`](implementation/middle_of_list.py)

```python
def middle_hash(head: Optional[Node]) -> Optional[Node]:
    """Find the middle node with a ``position -> node`` hash table."""
    node_at: dict[int, Node] = {}
    position = 0
    node = head
    while node is not None:
        position += 1
        node_at[position] = node
        node = node.next
    if position == 0:
        return None
    return node_at[(position - 1) // 2 + 1]
```

### 27. Can we solve Problem-24 just in one scan?

Yes. We can use two pointers: a fast pointer moving at twice the speed of the slow pointer. When the fast pointer reaches the end of the list, the slow pointer will point to the middle node.

Source: [`middle_of_list.py`](implementation/middle_of_list.py)

```python
def middle_fast_slow(head: Optional[Node]) -> Optional[Node]:
    """Find the middle node in one pass with a fast and a slow pointer."""
    if head is None:
        return None
    slow = fast = head
    while fast.next is not None and fast.next.next is not None:
        fast = fast.next.next
        slow_next = slow.next
        if slow_next is None:
            break
        slow = slow_next
    return slow
```

### 28. How will you display a Linked List from the end?

We traverse recursively until we reach the end of the list, and record the nodes' contents as the recursion unwinds. The function returns the values in reverse order instead of printing them, so the caller decides how to display them.

Source: [`reverse_traversal.py`](implementation/reverse_traversal.py)

```python
def _collect_from_end(node: Optional[Node], out: list[int]) -> None:
    if node is None:
        return
    _collect_from_end(node.next, out)
    out.append(node.data)


def values_from_end(head: Optional[Node]) -> list[int]:
    """Return the list's values in reverse order using recursion."""
    out: list[int] = []
    _collect_from_end(head, out)
    return out
```

### 29. Check whether the given Linked List length is even or odd?

We use a fast pointer moving two nodes at a time. If the list has an even number of nodes, the pointer will end at NULL; if the length is odd, it will point to the tail node.

Source: [`list_length_parity.py`](implementation/list_length_parity.py)

```python
def is_length_even(head: Optional[Node]) -> bool:
    """Return ``True`` if the list starting at ``head`` has an even length."""
    pointer = head
    while pointer is not None and pointer.next is not None:
        pointer = pointer.next.next
    return pointer is None
```

### 31. Given two sorted Linked Lists, how to merge them into the third list in sorted order?

We can merge the two lists recursively or iteratively by comparing their head elements and updating next pointers.

Source: [`merging_lists.py`](implementation/merging_lists.py)

```python
def merge_sorted_recursive(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
    """Merge two sorted lists recursively."""
    if a is None:
        return b
    if b is None:
        return a
    if a.data <= b.data:
        a.next = merge_sorted_recursive(a.next, b)
        return a
    b.next = merge_sorted_recursive(a, b.next)
    return b


def merge_sorted_iterative(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
    """Merge two sorted lists iteratively."""
    dummy = Node(0)
    tail = dummy
    while a is not None and b is not None:
        if a.data <= b.data:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a if a is not None else b
    return dummy.next
```

### 32. Reverse the linked list in pairs

We can reverse adjacent nodes recursively or iteratively.

Source: [`reverse_linked_list.py`](implementation/reverse_linked_list.py)

```python
def reverse_pairs_recursive(head: Optional[Node]) -> Optional[Node]:
    """Swap every two adjacent nodes recursively."""
    if head is None or head.next is None:
        return head
    second = head.next
    head.next = reverse_pairs_recursive(second.next)
    second.next = head
    return second


def reverse_pairs_iterative(head: Optional[Node]) -> Optional[Node]:
    """Swap every two adjacent nodes iteratively."""
    dummy = Node(0, head)
    previous = dummy
    while True:
        first = previous.next
        if first is None or first.next is None:
            break
        second = first.next
        first.next = second.next
        second.next = first
        previous.next = second
        previous = first
    return dummy.next
```

### 35. Split a Circular Linked List into two equal parts

We use Floyd's cycle-finding technique to locate the middle and end nodes, update the next pointer of the second half to make it circular, and make the first half circular. For an odd length the first half gets the extra node.

![split_circular_linked_list show-in-dark](assets/split_circular_linked_list_1_dark.svg#gh-light-mode-only)
![split_circular_linked_list show-in-light](assets/split_circular_linked_list_1_light.svg#gh-dark-mode-only)

![split_circular_linked_list show-in-dark](assets/split_circular_linked_list_2_dark.svg#gh-light-mode-only)
![split_circular_linked_list show-in-light](assets/split_circular_linked_list_2_light.svg#gh-dark-mode-only)

Source: [`circular_list_problems.py`](implementation/circular_list_problems.py)

```python
class CLLNode:
    """A circular linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: int = 0, next_node: Optional[CLLNode] = None) -> None:
        self.data = data
        self.next = next_node


def split_circular_list(
    head: Optional[CLLNode],
) -> tuple[Optional[CLLNode], Optional[CLLNode]]:
    """Split a circular list into two circular halves.

    Args:
        head: Any node of a circular list, or ``None``.

    Returns:
        ``(first_half_head, second_half_head)``. The second half is ``None``
        when the list has fewer than two nodes.
    """
    if head is None or head.next is None:
        return head, None
    slow = fast = head
    while fast.next is not head and fast.next is not None and fast.next.next is not head:
        assert slow.next is not None and fast.next.next is not None  # circular: never None
        fast = fast.next.next
        slow = slow.next
    if fast.next is not None and fast.next.next is head:
        fast = fast.next  # even length: the fast pointer finishes on the last node
    second_head = slow.next
    if second_head is head:  # single node
        return head, None
    fast.next = second_head  # close the second half
    slow.next = head  # close the first half
    return head, second_head
```

### 37. Check whether the given Linked List is palindrome or not

First, locate the middle of the list, reverse the second half, and compare it with the first half. Finally, restore the original list by reversing the second half again.

Source: [`palindrome_list.py`](implementation/palindrome_list.py)

```python
def _reverse(head: Optional[Node]) -> Optional[Node]:
    previous: Optional[Node] = None
    while head is not None:
        following = head.next
        head.next = previous
        previous = head
        head = following
    return previous


def is_palindrome(head: Optional[Node]) -> bool:
    """Return ``True`` if the list is a palindrome; the list is restored afterwards."""
    if head is None or head.next is None:
        return True
    slow = fast = head
    while fast.next is not None and fast.next.next is not None:
        fast = fast.next.next
        assert slow.next is not None  # the slow pointer trails the fast one
        slow = slow.next
    second_half = _reverse(slow.next)
    slow.next = None
    result = True
    first: Optional[Node] = head
    second = second_half
    while first is not None and second is not None:
        if first.data != second.data:
            result = False
            break
        first, second = first.next, second.next
    slow.next = _reverse(second_half)  # restore the original list
    return result
```

### 38. For a given K value reverse blocks of K nodes in a list

We check if there are K nodes left, reverse those K nodes, link the tail of this reversed block to the next block, and continue with the next block. The implementation is iterative, so it does not depend on the recursion limit, and a final block with fewer than K nodes stays as it is.

Source: [`reverse_linked_list.py`](implementation/reverse_linked_list.py)

```python
def reverse_in_k_groups(head: Optional[Node], k: int) -> Optional[Node]:
    """Reverse each consecutive block of ``k`` nodes.

    A trailing block shorter than ``k`` is left unchanged, and ``k <= 1``
    returns the list as it is.
    """
    if k <= 1:
        return head
    dummy = Node(0, head)
    group_previous = dummy
    while True:
        # Make sure k nodes remain; ``after`` is the node following the block.
        block_head = group_previous.next
        after = block_head
        for _ in range(k):
            if after is None:
                return dummy.next
            after = after.next
        # Reverse the block, pointing its first node at ``after``.
        previous = after
        current = block_head
        for _ in range(k):
            assert current is not None  # k nodes were verified above
            following = current.next
            current.next = previous
            previous = current
            current = following
        group_previous.next = previous
        assert block_head is not None
        group_previous = block_head  # the old first node is now the block's tail
```

### 39. Is it possible to get O(1) access time for Linked Lists?

Yes, by using amortized analysis and combining a linked list with a hash table. The hash table stores pointers to the list's nodes, enabling constant-time \(O(1)\) indexing. `get` raises `IndexError` for an index that is out of range.

Source: [`indexed_linked_list.py`](implementation/indexed_linked_list.py)

```python
class IndexedLinkedList:
    """A singly linked list with an ``index -> node`` hash table."""

    def __init__(self) -> None:
        self.head: Optional[Node] = None
        self.tail: Optional[Node] = None
        self._node_at: dict[int, Node] = {}

    def __len__(self) -> int:
        return len(self._node_at)

    def append(self, data: int) -> None:
        """Add ``data`` at the end. Amortized O(1)."""
        node = Node(data)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._node_at[len(self._node_at)] = node

    def get(self, index: int) -> int:
        """Return the value at ``index`` in O(1).

        Raises:
            IndexError: If ``index`` is outside ``0 <= index < len(self)``.
        """
        node = self._node_at.get(index)
        if node is None:
            raise IndexError(f"index {index} out of range")
        return node.data
```

### 40. Josephus Circle

N people are arranged in a circle and every Mth person is eliminated until only one remains. This is solved by simulating the process with a circular linked list.

Source: [`circular_list_problems.py`](implementation/circular_list_problems.py)

```python
def josephus_survivor(n: int, m: int) -> int:
    """Return the survivor's position in a Josephus circle of ``n`` people.

    Args:
        n: Number of people; must be positive.
        m: Every ``m``-th person is eliminated; must be positive.

    Raises:
        ValueError: If ``n`` or ``m`` is not positive.
    """
    if n <= 0 or m <= 0:
        raise ValueError("n and m must be positive")
    head = CLLNode(1)  # build the circle 1 -> 2 -> ... -> n -> 1
    tail = head
    for person in range(2, n + 1):
        tail.next = CLLNode(person)
        tail = tail.next
    tail.next = head
    before: CLLNode = tail  # the node just before the person where counting starts
    while before.next is not before:
        for _ in range(m - 1):
            assert before.next is not None
            before = before.next
        victim = before.next
        assert victim is not None
        before.next = victim.next  # eliminate the m-th person
    return before.data
```

### 41. Given a linked list with a random pointer, clone the list

We can use a hash table to map each original node address to its corresponding newly created copy node.

Source: [`random_pointer_clone.py`](implementation/random_pointer_clone.py)

```python
class RandomNode:
    """A list node with an extra ``random`` pointer."""

    __slots__ = ("data", "next", "random")

    def __init__(self, data: int = 0) -> None:
        self.data = data
        self.next: Optional[RandomNode] = None
        self.random: Optional[RandomNode] = None


def clone_with_hash(head: Optional[RandomNode]) -> Optional[RandomNode]:
    """Deep-copy the list using a hash table from originals to copies."""
    if head is None:
        return None
    copies: dict[int, RandomNode] = {}
    node: Optional[RandomNode] = head
    while node is not None:
        copies[id(node)] = RandomNode(node.data)
        node = node.next
    node = head
    while node is not None:
        copy = copies[id(node)]
        copy.next = copies[id(node.next)] if node.next is not None else None
        copy.random = copies[id(node.random)] if node.random is not None else None
        node = node.next
    return copies[id(head)]
```

### 42. Can we solve Problem-41 without any extra space?

Yes. We can modify the original list temporarily by inserting duplicate copies of each node next to the original ones. After setting the random pointers of these copies, we separate the copy list from the original list.

Source: [`random_pointer_clone.py`](implementation/random_pointer_clone.py)

```python
def clone_in_place(head: Optional[RandomNode]) -> Optional[RandomNode]:
    """Deep-copy the list without extra data structures by interleaving copies."""
    if head is None:
        return None
    # Step 1: insert a copy after every original node.
    node: Optional[RandomNode] = head
    while node is not None:
        inserted = RandomNode(node.data)
        inserted.next = node.next
        node.next = inserted
        node = inserted.next
    # Step 2: a copy's random pointer is the copy that follows its original's target.
    node = head
    while node is not None:
        twin = node.next
        assert twin is not None
        if node.random is not None:
            twin.random = node.random.next
        node = twin.next
    # Step 3: separate the two lists.
    node = head
    copy_head = head.next
    while node is not None:
        twin = node.next
        assert twin is not None
        node.next = twin.next
        twin.next = twin.next.next if twin.next is not None else None
        node = node.next
    return copy_head
```

### 43. Given a pointer to a node in a singly linked list, delete that node

We copy the data from the next node into the current node, then delete the next node. This does not work for the tail node, for which the function returns `False`.

Source: [`delete_node_given_pointer.py`](implementation/delete_node_given_pointer.py)

```python
def delete_node(node: Optional[Node]) -> bool:
    """Delete ``node`` from its list by overwriting it with its successor.

    Returns:
        ``True`` if the node was deleted; ``False`` if ``node`` is ``None`` or
        the tail node, which cannot be deleted this way.
    """
    if node is None or node.next is None:
        return False
    node.data = node.next.data
    node.next = node.next.next
    return True
```

### 44. Segregate even and odd numbers in a linked list

We split the list into two parts: one containing even numbers and the other containing odd numbers, then append the odd list at the end of the even list.

Source: [`segregate_even_odd.py`](implementation/segregate_even_odd.py)

```python
def exchange_even_odd(head: Optional[Node]) -> Optional[Node]:
    """Move even values before odd values, preserving order within each group."""
    even_dummy, odd_dummy = Node(0), Node(0)
    even_tail, odd_tail = even_dummy, odd_dummy
    current = head
    while current is not None:
        if current.data % 2 == 0:
            even_tail.next = current
            even_tail = current
        else:
            odd_tail.next = current
            odd_tail = current
        current = current.next
    odd_tail.next = None
    even_tail.next = odd_dummy.next
    return even_dummy.next
```

### 46. Find modular node from the beginning

Find the last element from the beginning whose position index satisfies the condition \(i \% k == 0\).

Source: [`positional_nodes.py`](implementation/positional_nodes.py)

```python
def modular_node_from_begin(head: Optional[Node], k: int) -> Optional[Node]:
    """Return the last node whose 1-based position is a multiple of ``k``."""
    if k <= 0:
        return None
    result: Optional[Node] = None
    position = 0
    while head is not None:
        position += 1
        if position % k == 0:
            result = head
        head = head.next
    return result
```

### 47. Find modular node from the end

Find the first node from the end whose position index satisfies the condition \(i \% k == 0\).

Source: [`positional_nodes.py`](implementation/positional_nodes.py)

```python
def modular_node_from_end(head: Optional[Node], k: int) -> Optional[Node]:
    """Return the ``k``-th node from the end."""
    if k <= 0:
        return None
    lead = head
    for _ in range(k):  # afterwards the lead is k nodes ahead of the trail
        if lead is None:
            return None
        lead = lead.next
    trail = head
    while lead is not None and trail is not None:
        lead = lead.next
        trail = trail.next
    return trail
```

### 48. Find fractional node

Find the \(n/k\)-th element, where n is the number of elements in the list.

Source: [`positional_nodes.py`](implementation/positional_nodes.py)

```python
def fractional_node(head: Optional[Node], k: int) -> Optional[Node]:
    """Return the ``ceil(n / k)``-th node."""
    if k <= 0:
        return None
    result: Optional[Node] = None
    index = 0
    while head is not None:
        if index % k == 0:
            result = head if result is None else result.next
        index += 1
        head = head.next
    return result
```

### 49. Find sqrt(n)-th node

Find the \(\lceil\sqrt{n}\rceil\)-th element, where n is the number of elements in the list.

Source: [`positional_nodes.py`](implementation/positional_nodes.py)

```python
def sqrt_node(head: Optional[Node]) -> Optional[Node]:
    """Return the ``ceil(sqrt(n))``-th node."""
    result: Optional[Node] = None
    position = 0
    steps = 0  # the result advances at positions steps**2 + 1
    while head is not None:
        position += 1
        if position == steps * steps + 1:
            result = head if result is None else result.next
            steps += 1
        head = head.next
    return result
```

### 50. Alternate merge of two sorted lists

Merge two sorted lists alternately to construct a new list (one node from each list in turn; the result is not necessarily sorted).

Source: [`merging_lists.py`](implementation/merging_lists.py)

```python
def alternate_merge(list1: Optional[Node], list2: Optional[Node]) -> Optional[Node]:
    """Merge two lists by alternating nodes; the result is not necessarily sorted."""
    dummy = Node(0)
    tail = dummy
    while list1 is not None and list2 is not None:
        tail.next, list1 = list1, list1.next
        tail = tail.next
        tail.next, list2 = list2, list2.next
        tail = tail.next
    tail.next = list1 if list1 is not None else list2
    return dummy.next
```

### 52. Modify linked list such that even numbers appear before odd numbers

This is solved in the same manner as Problem-44, which segregates even and odd elements using temporary lists.

Source: [`segregate_even_odd.py`](implementation/segregate_even_odd.py)

```python
even_before_odd = exchange_even_odd  # problem 52 is the same task
```

### 53. Add two numbers represented by linked lists

Since addition begins from the least significant digit, we use recursion to reach the end of both lists and add them up, keeping track of the carry.

Source: [`add_numbers.py`](implementation/add_numbers.py)

```python
def _length(head: Optional[Node]) -> int:
    length = 0
    while head is not None:
        length += 1
        head = head.next
    return length


def _pad_with_zeros(head: Optional[Node], count: int) -> Optional[Node]:
    """Return a list with ``count`` leading zeros in front of ``head``."""
    for _ in range(count):
        head = Node(0, head)
    return head


def _add_same_length(a: Optional[Node], b: Optional[Node]) -> tuple[int, Optional[Node]]:
    """Add two equal-length digit lists; return ``(carry, result_head)``."""
    if a is None or b is None:
        return 0, None
    carry, rest = _add_same_length(a.next, b.next)
    total = a.data + b.data + carry
    return total // 10, Node(total % 10, rest)


def add_numbers(list1: Optional[Node], list2: Optional[Node]) -> Optional[Node]:
    """Add two digit lists (most significant digit first)."""
    len1, len2 = _length(list1), _length(list2)
    if len1 < len2:
        list1 = _pad_with_zeros(list1, len2 - len1)
    else:
        list2 = _pad_with_zeros(list2, len1 - len2)
    carry, result = _add_same_length(list1, list2)
    if carry:
        result = Node(carry, result)
    return result
```

### 56. Find common elements in two sorted linked lists

Compare elements of both lists iteratively, add matching elements to a result list, and advance pointers based on comparisons.

Source: [`merging_lists.py`](implementation/merging_lists.py)

```python
def common_elements(list1: Optional[Node], list2: Optional[Node]) -> Optional[Node]:
    """Return a new list of the elements common to two sorted lists."""
    dummy = Node(0)
    tail = dummy
    while list1 is not None and list2 is not None:
        if list1.data == list2.data:
            tail.next = Node(list1.data)
            tail = tail.next
            list1, list2 = list1.next, list2.next
        elif list1.data > list2.data:
            list2 = list2.next
        else:
            list1 = list1.next
    return dummy.next
```

---

[[chapter-2-recursion-and-backtracking.md|← Previous]] · [[chapter-4-stacks.md|Next →]]
