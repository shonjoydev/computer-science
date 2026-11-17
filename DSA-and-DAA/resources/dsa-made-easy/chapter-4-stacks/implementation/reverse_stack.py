"""Reverse a stack using recursion.

Problem
-------
Reverse the items of a stack in place using only stack operations (``push``
and ``pop``) and recursion - no auxiliary data structure.

Solution
--------
``reverse_stack`` pops the top item, recursively reverses the remaining
stack, and then inserts the popped item at the *bottom*. ``_insert_at_bottom``
does that insertion recursively: it pops everything above the bottom, pushes
the new item, and pushes the popped items back in their original order.

The stack is modelled as a ``list`` whose last element is the top.

Complexity: O(n^2) time and O(n) recursion depth. Because of the recursion,
stacks larger than roughly ``sys.getrecursionlimit()`` items raise
``RecursionError``.
"""

from __future__ import annotations

from typing import TypeVar

__all__ = ["reverse_stack"]

T = TypeVar("T")


def _insert_at_bottom(stack: list[T], item: T) -> None:
    """Insert ``item`` at the bottom of ``stack``, preserving the other items."""
    if not stack:
        stack.append(item)
        return
    top = stack.pop()
    _insert_at_bottom(stack, item)
    stack.append(top)


def reverse_stack(stack: list[T]) -> None:
    """Reverse ``stack`` in place using recursion.

    Args:
        stack: A list used as a stack (the last element is the top).

    Examples:
        >>> items = [1, 2, 3]
        >>> reverse_stack(items)
        >>> items
        [3, 2, 1]
        >>> empty: list[int] = []
        >>> reverse_stack(empty)
        >>> empty
        []
    """
    if not stack:
        return
    top = stack.pop()
    reverse_stack(stack)
    _insert_at_bottom(stack, top)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
