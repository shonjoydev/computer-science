"""Several stacks sharing a single array.

Problem
-------
Implement two, three, or ``m`` stacks inside a single fixed-size array.
For two and three stacks, overflow should occur only when the *whole* array is
full; for ``m`` stacks, each stack is given an equal partition of the array.

Solutions
---------
``TwoStacksInOneArray``
    Stack 0 starts at index 0 and grows right; stack 1 starts at the last
    index and grows left. Overflow happens only when the *whole* array is
    full. All operations are O(1).
``ThreeStacksInOneArray``
    Stack 0 grows right from the left edge, stack 2 grows left from the right
    edge, and stack 1 occupies a movable block between them. When a push
    collides with the middle block, the block shifts one slot into free
    space. Overflow happens only when the whole array is full. A push is O(1)
    unless a shift is needed, which costs O(k) for a middle stack of ``k``
    items.
``MultipleStacksInOneArray``
    The array is split into ``m`` equal partitions (the last one also takes
    any remainder). Each stack owns its partition and never moves, so every
    operation is O(1), but a stack overflows when its own partition is full
    even if other partitions have room.

In all classes stacks are numbered from 0.
"""

from __future__ import annotations

from typing import Generic, TypeVar, cast

__all__ = [
    "MultipleStacksInOneArray",
    "StackOverflowError",
    "StackUnderflowError",
    "ThreeStacksInOneArray",
    "TwoStacksInOneArray",
]

T = TypeVar("T")


class StackUnderflowError(IndexError):
    """Raised when popping or peeking an empty stack."""


class StackOverflowError(OverflowError):
    """Raised when pushing onto a stack that has no room left."""


class TwoStacksInOneArray(Generic[T]):
    """Two stacks growing toward each other from opposite ends of an array.

    Args:
        capacity: Total number of slots shared by both stacks.

    Raises:
        ValueError: If ``capacity`` is not a positive integer.

    Examples:
        >>> stacks = TwoStacksInOneArray(3)
        >>> stacks.push(0, "a")
        >>> stacks.push(1, "x")
        >>> stacks.push(1, "y")
        >>> stacks.push(0, "b")  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        StackOverflowError: array is full
        >>> stacks.pop(1), stacks.pop(0)
        ('y', 'a')
    """

    _STEPS = (1, -1)  # direction in which each stack grows

    def __init__(self, capacity: int = 10) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._items: list[T | None] = [None] * capacity
        self._empty_tops = (-1, capacity)  # "top" index of an empty stack
        self._tops = list(self._empty_tops)

    def push(self, stack_id: int, item: T) -> None:
        """Push ``item`` onto stack ``stack_id`` (0 or 1).

        Raises:
            ValueError: If ``stack_id`` is not 0 or 1.
            StackOverflowError: If the array is full.
        """
        self._check_id(stack_id)
        if self._tops[0] + 1 == self._tops[1]:
            raise StackOverflowError("array is full")
        self._tops[stack_id] += self._STEPS[stack_id]
        self._items[self._tops[stack_id]] = item

    def pop(self, stack_id: int) -> T:
        """Remove and return the top item of stack ``stack_id``.

        Raises:
            ValueError: If ``stack_id`` is not 0 or 1.
            StackUnderflowError: If that stack is empty.
        """
        item = self.peek(stack_id)
        self._items[self._tops[stack_id]] = None  # release the reference
        self._tops[stack_id] -= self._STEPS[stack_id]
        return item

    def peek(self, stack_id: int) -> T:
        """Return the top item of stack ``stack_id`` without removing it.

        Raises:
            ValueError: If ``stack_id`` is not 0 or 1.
            StackUnderflowError: If that stack is empty.
        """
        self._check_id(stack_id)
        if self._tops[stack_id] == self._empty_tops[stack_id]:
            raise StackUnderflowError(f"stack {stack_id} is empty")
        return cast(T, self._items[self._tops[stack_id]])

    def size(self, stack_id: int) -> int:
        """Return the number of items in stack ``stack_id``."""
        self._check_id(stack_id)
        return abs(self._tops[stack_id] - self._empty_tops[stack_id])

    @staticmethod
    def _check_id(stack_id: int) -> None:
        if stack_id not in (0, 1):
            raise ValueError("stack_id must be 0 or 1")


class ThreeStacksInOneArray(Generic[T]):
    """Three stacks sharing one array, with a movable middle stack.

    Stack ``LEFT`` (0) and stack ``RIGHT`` (2) grow inward from the array's
    edges; stack ``MIDDLE`` (1) occupies the block ``[_mid_start,
    _mid_start + _mid_size)`` between them and is shifted one slot at a time
    to make room for its neighbours.

    Args:
        capacity: Total number of slots shared by the three stacks.

    Raises:
        ValueError: If ``capacity`` is not a positive integer.

    Examples:
        >>> stacks = ThreeStacksInOneArray(4)
        >>> stacks.push(ThreeStacksInOneArray.MIDDLE, "m")
        >>> stacks.push(ThreeStacksInOneArray.LEFT, "a")
        >>> stacks.push(ThreeStacksInOneArray.LEFT, "b")  # shifts the middle block
        >>> stacks.push(ThreeStacksInOneArray.RIGHT, "r")
        >>> stacks.push(ThreeStacksInOneArray.LEFT, "c")  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        StackOverflowError: array is full
        >>> [stacks.pop(0), stacks.pop(1), stacks.pop(2)]
        ['b', 'm', 'r']
    """

    LEFT = 0
    MIDDLE = 1
    RIGHT = 2

    def __init__(self, capacity: int = 15) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._items: list[T | None] = [None] * capacity
        self._left_top = -1  # index of the left stack's top; -1 when empty
        self._right_top = capacity  # index of the right stack's top; capacity when empty
        self._mid_start = capacity // 3
        self._mid_size = 0

    def push(self, stack_id: int, item: T) -> None:
        """Push ``item`` onto stack ``stack_id`` (0, 1 or 2).

        Raises:
            ValueError: If ``stack_id`` is not 0, 1 or 2.
            StackOverflowError: If the array is full.
        """
        self._check_id(stack_id)
        if self._free_slots() == 0:
            raise StackOverflowError("array is full")
        if stack_id == self.LEFT:
            if self._left_top + 1 == self._mid_start:
                self._shift_middle(1)  # no gap on the left: move the middle right
            self._left_top += 1
            self._items[self._left_top] = item
        elif stack_id == self.RIGHT:
            if self._mid_end == self._right_top:
                self._shift_middle(-1)  # no gap on the right: move the middle left
            self._right_top -= 1
            self._items[self._right_top] = item
        else:
            if self._mid_end == self._right_top:
                self._shift_middle(-1)
            self._items[self._mid_end] = item
            self._mid_size += 1

    def pop(self, stack_id: int) -> T:
        """Remove and return the top item of stack ``stack_id``.

        Raises:
            ValueError: If ``stack_id`` is not 0, 1 or 2.
            StackUnderflowError: If that stack is empty.
        """
        item = self.peek(stack_id)
        self._items[self._top_index(stack_id)] = None  # release the reference
        if stack_id == self.LEFT:
            self._left_top -= 1
        elif stack_id == self.RIGHT:
            self._right_top += 1
        else:
            self._mid_size -= 1
        return item

    def peek(self, stack_id: int) -> T:
        """Return the top item of stack ``stack_id`` without removing it.

        Raises:
            ValueError: If ``stack_id`` is not 0, 1 or 2.
            StackUnderflowError: If that stack is empty.
        """
        self._check_id(stack_id)
        if self.size(stack_id) == 0:
            raise StackUnderflowError(f"stack {stack_id} is empty")
        return cast(T, self._items[self._top_index(stack_id)])

    def size(self, stack_id: int) -> int:
        """Return the number of items in stack ``stack_id``."""
        self._check_id(stack_id)
        if stack_id == self.LEFT:
            return self._left_top + 1
        if stack_id == self.RIGHT:
            return self._capacity - self._right_top
        return self._mid_size

    @property
    def _mid_end(self) -> int:
        """Index one past the last item of the middle stack."""
        return self._mid_start + self._mid_size

    def _free_slots(self) -> int:
        return self._right_top - self._left_top - 1 - self._mid_size

    def _top_index(self, stack_id: int) -> int:
        """Return the array index of a non-empty stack's top item."""
        if stack_id == self.LEFT:
            return self._left_top
        if stack_id == self.RIGHT:
            return self._right_top
        return self._mid_end - 1

    def _shift_middle(self, step: int) -> None:
        """Move the middle block one slot right (``step=1``) or left (``-1``)."""
        start, end = self._mid_start, self._mid_end
        if step == 1:
            for index in range(end - 1, start - 1, -1):
                self._items[index + 1] = self._items[index]
            self._items[start] = None
        else:
            for index in range(start, end):
                self._items[index - 1] = self._items[index]
            self._items[end - 1] = None
        self._mid_start += step

    @staticmethod
    def _check_id(stack_id: int) -> None:
        if stack_id not in (0, 1, 2):
            raise ValueError("stack_id must be 0, 1 or 2")


class MultipleStacksInOneArray(Generic[T]):
    """``m`` stacks, each confined to its own partition of a shared array.

    Args:
        num_stacks: Number of stacks, ``m``.
        capacity: Total number of slots; must be at least ``num_stacks``.

    Raises:
        ValueError: If ``num_stacks`` is not positive or ``capacity`` is
            smaller than ``num_stacks``.

    Examples:
        >>> stacks = MultipleStacksInOneArray(num_stacks=3, capacity=12)
        >>> stacks.push(1, 100)
        >>> stacks.peek(1)
        100
        >>> stacks.pop(1)
        100
        >>> stacks.pop(1)  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        StackUnderflowError: stack 1 is empty
    """

    def __init__(self, num_stacks: int, capacity: int) -> None:
        if num_stacks <= 0:
            raise ValueError("num_stacks must be a positive integer")
        if capacity < num_stacks:
            raise ValueError("capacity must be at least num_stacks")
        self._num_stacks = num_stacks
        self._items: list[T | None] = [None] * capacity
        partition = capacity // num_stacks
        # Stack i owns the slots [_bounds[i], _bounds[i + 1]).
        self._bounds = [i * partition for i in range(num_stacks)] + [capacity]
        self._tops = self._bounds[:-1]  # next free slot of each stack

    def push(self, stack_id: int, item: T) -> None:
        """Push ``item`` onto stack ``stack_id``.

        Raises:
            ValueError: If ``stack_id`` is out of range.
            StackOverflowError: If that stack's partition is full.
        """
        self._check_id(stack_id)
        if self._tops[stack_id] == self._bounds[stack_id + 1]:
            raise StackOverflowError(f"stack {stack_id} is full")
        self._items[self._tops[stack_id]] = item
        self._tops[stack_id] += 1

    def pop(self, stack_id: int) -> T:
        """Remove and return the top item of stack ``stack_id``.

        Raises:
            ValueError: If ``stack_id`` is out of range.
            StackUnderflowError: If that stack is empty.
        """
        item = self.peek(stack_id)
        self._tops[stack_id] -= 1
        self._items[self._tops[stack_id]] = None  # release the reference
        return item

    def peek(self, stack_id: int) -> T:
        """Return the top item of stack ``stack_id`` without removing it.

        Raises:
            ValueError: If ``stack_id`` is out of range.
            StackUnderflowError: If that stack is empty.
        """
        self._check_id(stack_id)
        if self._tops[stack_id] == self._bounds[stack_id]:
            raise StackUnderflowError(f"stack {stack_id} is empty")
        return cast(T, self._items[self._tops[stack_id] - 1])

    def size(self, stack_id: int) -> int:
        """Return the number of items in stack ``stack_id``."""
        self._check_id(stack_id)
        return self._tops[stack_id] - self._bounds[stack_id]

    def _check_id(self, stack_id: int) -> None:
        if not 0 <= stack_id < self._num_stacks:
            raise ValueError(f"stack_id must be between 0 and {self._num_stacks - 1}")


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
