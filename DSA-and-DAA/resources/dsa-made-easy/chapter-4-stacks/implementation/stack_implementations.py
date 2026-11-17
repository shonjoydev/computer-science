"""Stack ADT implementations.

Implementations:
    1. ArrayStack: Fixed-capacity array-based stack.
    2. DynamicArrayStack: Automatically resizing array-based stack.
    3. LinkedListStack: Singly linked list-based stack.

All implementations follow the LIFO (Last-In, First-Out) principle.

Complexity:
    ArrayStack:
        push:       O(1)
        pop:        O(1)
        peek:       O(1)
        space:      O(C)

    DynamicArrayStack:
        push:       O(1) amortized
        pop:        O(1)
        peek:       O(1)
        space:      O(n) amortized capacity

    LinkedListStack:
        push:       O(1)
        pop:        O(1)
        peek:       O(1)
        space:      O(n)
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar, cast

__all__ = [
    "ArrayStack",
    "DynamicArrayStack",
    "LinkedListStack",
    "Stack",
    "StackOverflowError",
    "StackUnderflowError",
]


T = TypeVar("T")

_EMPTY_STACK_MESSAGE = "stack is empty"
_STACK_FULL_MESSAGE = "stack is full"


# ---------------------------------------------------------------------------
# Custom exceptions
# ---------------------------------------------------------------------------


class StackUnderflowError(IndexError):
    """Raised when popping or peeking an empty stack."""


class StackOverflowError(OverflowError):
    """Raised when pushing onto a full fixed-capacity stack."""


# ---------------------------------------------------------------------------
# Abstract Stack ADT
# ---------------------------------------------------------------------------


class Stack(ABC, Generic[T]):
    """Abstract base class defining the Stack ADT."""

    @abstractmethod
    def push(self, item: T) -> None:
        """Place an item on top of the stack."""

    @abstractmethod
    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            StackUnderflowError: If the stack is empty.
        """

    @abstractmethod
    def peek(self) -> T:
        """Return the top item without removing it.

        Raises:
            StackUnderflowError: If the stack is empty.
        """

    @abstractmethod
    def __len__(self) -> int:
        """Return the number of items in the stack."""

    def is_empty(self) -> bool:
        """Return True if the stack holds no items."""
        return len(self) == 0


# ---------------------------------------------------------------------------
# Shared validation
# ---------------------------------------------------------------------------


def _validate_capacity(capacity: int) -> None:
    """Validate a stack's initial or fixed capacity.

    Raises:
        TypeError: If capacity is not an integer.
        ValueError: If capacity is not positive.
    """
    if isinstance(capacity, bool) or not isinstance(capacity, int):
        raise TypeError("capacity must be an integer")

    if capacity <= 0:
        raise ValueError("capacity must be positive")


# ---------------------------------------------------------------------------
# 1. Fixed-capacity Array Stack
# ---------------------------------------------------------------------------


class ArrayStack(Stack[T]):
    """Fixed-capacity stack backed by a pre-allocated array.

    Args:
        capacity: Maximum number of items the stack can hold.

    Raises:
        TypeError: If capacity is not an integer.
        ValueError: If capacity is not positive.
        StackOverflowError: If push() is called on a full stack.

    Examples:
        >>> stack = ArrayStack[int](2)
        >>> stack.push(10)
        >>> stack.push(20)
        >>> stack.peek()
        20
        >>> stack.pop()
        20
        >>> len(stack)
        1
        >>> stack.is_empty()
        False
    """

    def __init__(self, capacity: int = 10) -> None:
        """Initialize an empty stack with a fixed capacity."""
        _validate_capacity(capacity)

        self._capacity = capacity
        self._items: list[T | None] = [None] * capacity
        self._top = -1

    @property
    def capacity(self) -> int:
        """Return the maximum stack capacity."""
        return self._capacity

    def is_full(self) -> bool:
        """Return True if the stack has reached its capacity."""
        return self._top == self._capacity - 1

    def push(self, item: T) -> None:
        """Place an item on top of the stack.

        Raises:
            StackOverflowError: If the stack is full.
        """
        if self.is_full():
            raise StackOverflowError(_STACK_FULL_MESSAGE)

        self._top += 1
        self._items[self._top] = item

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            StackUnderflowError: If the stack is empty.
        """
        if self.is_empty():
            raise StackUnderflowError(_EMPTY_STACK_MESSAGE)

        item = cast(T, self._items[self._top])

        # Release the reference to the removed item.
        self._items[self._top] = None
        self._top -= 1

        return item

    def peek(self) -> T:
        """Return the top item without removing it.

        Raises:
            StackUnderflowError: If the stack is empty.
        """
        if self.is_empty():
            raise StackUnderflowError(_EMPTY_STACK_MESSAGE)

        return cast(T, self._items[self._top])

    def __len__(self) -> int:
        """Return the number of items in the stack."""
        return self._top + 1


# ---------------------------------------------------------------------------
# 2. Dynamic Array Stack
# ---------------------------------------------------------------------------


class DynamicArrayStack(ArrayStack[T]):
    """Array-backed stack that doubles its capacity when full.

    Push operations have O(1) amortized time complexity.

    Args:
        initial_capacity: Starting capacity.

    Examples:
        >>> stack = DynamicArrayStack[int]()
        >>> for value in range(5):
        ...     stack.push(value)
        >>> stack.capacity
        8
        >>> len(stack)
        5
        >>> stack.pop()
        4
    """

    def __init__(self, initial_capacity: int = 1) -> None:
        """Initialize an empty dynamically resizing stack."""
        super().__init__(initial_capacity)

    def push(self, item: T) -> None:
        """Push an item, growing the array if necessary."""
        if self.is_full():
            self._double_capacity()

        super().push(item)

    def _double_capacity(self) -> None:
        """Double the capacity and copy existing elements."""
        new_capacity = self._capacity * 2
        new_items: list[T | None] = [None] * new_capacity

        # Copy only occupied positions.
        for index in range(self._top + 1):
            new_items[index] = self._items[index]

        self._items = new_items
        self._capacity = new_capacity


# ---------------------------------------------------------------------------
# 3. Singly Linked List Node
# ---------------------------------------------------------------------------


class _Node(Generic[T]):
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(
        self,
        data: T,
        next_node: _Node[T] | None = None,
    ) -> None:
        self.data = data
        self.next = next_node


# ---------------------------------------------------------------------------
# 4. Linked List Stack
# ---------------------------------------------------------------------------


class LinkedListStack(Stack[T]):
    """Unbounded stack backed by a singly linked list.

    The head of the linked list represents the top of the stack.

    Both push() and pop() operate at the head in O(1) time.

    Examples:
        >>> stack = LinkedListStack[int]()
        >>> stack.push(42)
        >>> stack.push(7)
        >>> stack.peek()
        7
        >>> stack.pop()
        7
        >>> stack.pop()
        42
        >>> stack.is_empty()
        True
    """

    def __init__(self) -> None:
        """Initialize an empty linked-list-based stack."""
        self._head: _Node[T] | None = None
        self._size = 0

    def push(self, item: T) -> None:
        """Place an item on top of the stack."""
        self._head = _Node(item, self._head)
        self._size += 1

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            StackUnderflowError: If the stack is empty.
        """
        if self._head is None:
            raise StackUnderflowError(_EMPTY_STACK_MESSAGE)

        node = self._head
        self._head = node.next
        self._size -= 1

        return node.data

    def peek(self) -> T:
        """Return the top item without removing it.

        Raises:
            StackUnderflowError: If the stack is empty.
        """
        if self._head is None:
            raise StackUnderflowError(_EMPTY_STACK_MESSAGE)

        return self._head.data

    def __len__(self) -> int:
        """Return the number of items in the stack."""
        return self._size


# ---------------------------------------------------------------------------
# 5. Demonstration and doctest execution
# ---------------------------------------------------------------------------


def main() -> None:
    """Run basic demonstrations and doctests."""
    import doctest

    failed, _ = doctest.testmod()

    if failed:
        raise SystemExit(1)

    # ArrayStack demonstration.
    print("ArrayStack")
    array_stack = ArrayStack[int](3)

    for value in (10, 20, 30):
        array_stack.push(value)

    print("Top:", array_stack.peek())
    print("Popped:", array_stack.pop())
    print("Length:", len(array_stack))

    # DynamicArrayStack demonstration.
    print("\nDynamicArrayStack")
    dynamic_stack = DynamicArrayStack[int]()

    for value in range(10):
        dynamic_stack.push(value)

    print("Capacity:", dynamic_stack.capacity)
    print("Length:", len(dynamic_stack))
    print("Top:", dynamic_stack.peek())

    # LinkedListStack demonstration.
    print("\nLinkedListStack")
    linked_stack = LinkedListStack[str]()

    for value in ("Python", "Stack", "ADT"):
        linked_stack.push(value)

    print("Top:", linked_stack.peek())
    print("Popped:", linked_stack.pop())
    print("Length:", len(linked_stack))


if __name__ == "__main__":
    main()
