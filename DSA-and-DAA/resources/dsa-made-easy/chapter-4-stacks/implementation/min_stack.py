"""Stack with O(1) ``get_minimum``.

Problem
-------
Design a stack that supports ``push``, ``pop`` and ``get_minimum`` - which
returns the smallest item currently stored - all in O(1) time.

Solutions
---------
``MinStack``
    Keeps an auxiliary stack parallel to the element stack. Each push stores
    the smaller of the new item and the current minimum on the auxiliary
    stack, so the top of the auxiliary stack is always the current minimum.
    Space: O(n) extra.
``CompactMinStack``
    Space-optimized variant: an item is pushed onto the auxiliary stack only
    when it is less than or equal to the current minimum, and popped from it
    only when the element being removed equals the current minimum. This
    avoids storing redundant copies of the minimum. Worst-case space is still
    O(n) (for a descending sequence) but is often far smaller.
"""

from __future__ import annotations

from typing import Any, Generic, Protocol, TypeVar

__all__ = ["CompactMinStack", "MinStack"]


class _SupportsLessOrEqual(Protocol):
    def __le__(self, other: Any) -> bool: ...


T = TypeVar("T", bound=_SupportsLessOrEqual)


class MinStack(Generic[T]):
    """Stack whose minimum is available in O(1) via an auxiliary stack.

    Examples:
        >>> stack = MinStack()
        >>> stack.push(10)
        >>> stack.push(5)
        >>> stack.push(8)
        >>> stack.get_minimum()
        5
        >>> stack.pop()
        8
        >>> stack.pop()
        5
        >>> stack.get_minimum()
        10
    """

    def __init__(self) -> None:
        self._elements: list[T] = []
        self._minimums: list[T] = []

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        self._elements.append(item)
        if self._minimums and self._minimums[-1] <= item:
            self._minimums.append(self._minimums[-1])
        else:
            self._minimums.append(item)

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._elements:
            raise IndexError("pop from empty stack")
        self._minimums.pop()
        return self._elements.pop()

    def get_minimum(self) -> T:
        """Return the smallest item in the stack.

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._minimums:
            raise IndexError("get_minimum from empty stack")
        return self._minimums[-1]

    def __len__(self) -> int:
        return len(self._elements)


class CompactMinStack(MinStack[T]):
    """``MinStack`` that avoids storing duplicate minimums.

    Examples:
        >>> stack = CompactMinStack()
        >>> for value in (10, 5, 8, 5):
        ...     stack.push(value)
        >>> stack.get_minimum()
        5
        >>> stack.pop()
        5
        >>> stack.get_minimum()  # the earlier 5 is still present
        5
        >>> stack.pop(), stack.pop()
        (8, 5)
        >>> stack.get_minimum()
        10
    """

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        self._elements.append(item)
        if not self._minimums or item <= self._minimums[-1]:
            self._minimums.append(item)

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._elements:
            raise IndexError("pop from empty stack")
        item = self._elements.pop()
        if item == self._minimums[-1]:
            self._minimums.pop()
        return item


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
