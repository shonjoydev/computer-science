"""Zigzag traversal of a binary tree (Problem 30).

Problem
-------
Traverse a binary tree level by level, alternating direction: the first level
left to right, the next right to left, and so on. For the full tree with keys
1..7 the output is ``1 3 2 4 5 6 7``.

Solutions
---------
``zigzag_order``
    Two stacks, ``current`` and ``upcoming``. Nodes are popped from
    ``current``; their children are pushed onto ``upcoming`` left-then-right
    on a left-to-right level and right-then-left otherwise. Because a stack
    reverses order, the next level is popped in the opposite direction. The
    stacks are swapped and the direction flipped when ``current`` empties.
    O(n) time, O(w) space.
``zigzag_levels``
    Level order with a queue, reversing every second level. It yields each
    level as a list. O(n) time, O(w) space.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "zigzag_levels",
    "zigzag_order",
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


def zigzag_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield the values in zigzag order using two stacks.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> list(zigzag_order(tree))
        [1, 3, 2, 4, 5, 6, 7]
        >>> list(zigzag_order(None))
        []
    """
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
    """Return the levels in zigzag order, one list per level.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> zigzag_levels(tree)
        [[1], [3, 2], [4, 5, 6, 7]]
        >>> zigzag_levels(None)
        []
    """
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


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
