"""Reverse level order traversal (Problem 8).

Problem
-------
Print the nodes level by level starting from the deepest level, each level
from left to right. For the full tree with keys 1..7 the output is
``4 5 6 7 2 3 1``.

Solutions
---------
``level_order_reverse``
    A normal level order traversal that enqueues the *right* child before the
    left one produces each level right to left; reversing the whole sequence
    gives deepest-first, left-to-right. O(n) time and space.
``level_order_reverse_by_levels``
    Collects the levels as separate lists, then yields them bottom-up. It keeps
    the level boundaries, which is handy when each level is needed as a unit.
    O(n) time and space.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "level_order_reverse",
    "level_order_reverse_by_levels",
]


T = TypeVar("T")


class BinaryTreeNode(Generic[T]):
    """A binary tree node with ``data`` and optional ``left`` and ``right`` children."""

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


def level_order_reverse(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield values level by level from the deepest level up, left to right.

    Runs a queue-based traversal that enqueues the right child before the left,
    then yields the collected values in reverse.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(level_order_reverse(tree))
        [4, 2, 3, 1]
        >>> full = BinaryTreeNode(
        ...     1,
        ...     BinaryTreeNode(2, BinaryTreeNode(4), BinaryTreeNode(5)),
        ...     BinaryTreeNode(3, BinaryTreeNode(6), BinaryTreeNode(7)),
        ... )
        >>> list(level_order_reverse(full))
        [4, 5, 6, 7, 2, 3, 1]
        >>> list(level_order_reverse(None))
        []
    """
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
    """Yield values from the deepest level up, collecting one list per level.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> list(level_order_reverse_by_levels(tree))
        [4, 5, 6, 7, 2, 3, 1]
        >>> list(level_order_reverse_by_levels(None))
        []
    """
    levels: list[list[T]] = []
    current = [root] if root is not None else []
    while current:
        levels.append([node.data for node in current])
        current = [
            child for node in current for child in (node.left, node.right) if child is not None
        ]
    for level in reversed(levels):
        yield from level


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
