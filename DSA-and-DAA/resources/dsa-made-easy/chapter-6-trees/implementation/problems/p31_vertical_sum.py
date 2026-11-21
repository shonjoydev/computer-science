"""Vertical sum of a binary tree (Problem 31).

Problem
-------
Give every node a *column*: the root is in column 0, a left child is one column
to the left of its parent and a right child one column to the right. Return the
sum of the values in each column, from the leftmost to the rightmost column.

For the full tree with keys 1..7 there are five columns::

    column -2: 4          -> 4
    column -1: 2          -> 2
    column  0: 1, 5, 6    -> 12
    column +1: 3          -> 3
    column +2: 7          -> 7

so the output is ``4 2 12 3 7``.

Solutions
---------
``vertical_sums``
    A recursive walk adds each value to a dictionary keyed by column.
    O(n) time, O(n) space for the dictionary plus O(h) stack.
``vertical_sums_iterative``
    The same bookkeeping over a level order queue of ``(node, column)`` pairs.
"""

from __future__ import annotations

from collections import defaultdict, deque
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "vertical_sums",
    "vertical_sums_iterative",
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


def vertical_sums(root: BinaryTreeNode[int] | None) -> list[int]:
    """Return the sum of every vertical column, leftmost column first.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> vertical_sums(tree)
        [4, 2, 12, 3, 7]
        >>> vertical_sums(None)
        []
    """
    totals: dict[int, int] = defaultdict(int)

    def visit(node: BinaryTreeNode[int] | None, column: int) -> None:
        if node is None:
            return
        totals[column] += node.data
        visit(node.left, column - 1)
        visit(node.right, column + 1)

    visit(root, 0)
    return [totals[column] for column in sorted(totals)]


def vertical_sums_iterative(root: BinaryTreeNode[int] | None) -> list[int]:
    """Return the sum of every vertical column without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> vertical_sums_iterative(tree)
        [4, 2, 12, 3, 7]
    """
    totals: dict[int, int] = defaultdict(int)
    queue: deque[tuple[BinaryTreeNode[int], int]] = deque([(root, 0)] if root is not None else [])
    while queue:
        node, column = queue.popleft()
        totals[column] += node.data
        if node.left is not None:
            queue.append((node.left, column - 1))
        if node.right is not None:
            queue.append((node.right, column + 1))
    return [totals[column] for column in sorted(totals)]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
