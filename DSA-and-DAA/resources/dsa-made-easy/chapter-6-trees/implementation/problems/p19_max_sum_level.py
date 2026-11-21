"""Level with the maximum sum (Problem 19).

Problem
-------
Return the level of a binary tree whose node values add up to the largest sum.
Levels are numbered from 1 (the root); on a tie the shallowest level wins and
an empty tree returns 0.

Solutions
---------
``max_sum_level``
    A depth-tagged walk adds every value to its level's running total.
    O(n) time, O(h) stack plus O(h) totals.
``max_sum_level_iterative``
    Level order traversal with a queue, summing one level per outer iteration.
    O(n) time, O(w) space.
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "max_sum_level",
    "max_sum_level_iterative",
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


def _level_with_max_sum(level_sums: list[int]) -> int:
    """Return the 1-based level with the largest sum (shallowest on ties), 0 if none."""
    if not level_sums:
        return 0
    return max(range(len(level_sums)), key=level_sums.__getitem__) + 1


def max_sum_level(root: BinaryTreeNode[int] | None) -> int:
    """Return the level (root = 1) whose values add up to the largest sum.

    On a tie the shallowest level wins. An empty tree returns 0.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> max_sum_level(tree)  # level sums: 1, 5, 4
        2
        >>> max_sum_level(BinaryTreeNode(1, BinaryTreeNode(-5), BinaryTreeNode(3)))
        1
        >>> max_sum_level(None)
        0
    """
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
    """Return the level (root = 1) with the largest sum, without recursion.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> max_sum_level_iterative(tree)
        2
        >>> max_sum_level_iterative(BinaryTreeNode(1, BinaryTreeNode(-5), BinaryTreeNode(3)))
        1
        >>> max_sum_level_iterative(None)
        0
    """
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


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
