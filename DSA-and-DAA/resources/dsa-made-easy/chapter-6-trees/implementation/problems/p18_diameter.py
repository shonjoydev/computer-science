"""Diameter of a binary tree (Problem 18).

Problem
-------
The diameter (sometimes called the width) of a tree is the number of nodes on
the longest path between two nodes. An empty tree has diameter 0.

Solutions
---------
``diameter_of_binary_tree``
    The longest path through a node has ``height(left) + height(right) + 1``
    nodes. One bottom-up pass returns each height while tracking the best sum.
    O(n) time, O(h) stack.
``diameter_of_binary_tree_iterative``
    Records a root-first order with a stack, then walks it backwards so
    children are handled before parents, storing heights in a dictionary.
    O(n) time and space.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "diameter_of_binary_tree",
    "diameter_of_binary_tree_iterative",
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


def diameter_of_binary_tree(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of nodes on the longest path between two nodes.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> diameter_of_binary_tree(tree)
        4
        >>> full = BinaryTreeNode(
        ...     1,
        ...     BinaryTreeNode(2, BinaryTreeNode(4), BinaryTreeNode(5)),
        ...     BinaryTreeNode(3, BinaryTreeNode(6), BinaryTreeNode(7)),
        ... )
        >>> diameter_of_binary_tree(full)
        5
        >>> diameter_of_binary_tree(BinaryTreeNode(1)), diameter_of_binary_tree(None)
        (1, 0)
    """
    best = 0

    def height(node: BinaryTreeNode[T] | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left = height(node.left)
        right = height(node.right)
        best = max(best, left + right + 1)
        return max(left, right) + 1

    height(root)
    return best


def diameter_of_binary_tree_iterative(root: BinaryTreeNode[T] | None) -> int:
    """Return the diameter (in nodes) without recursion.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> diameter_of_binary_tree_iterative(tree)
        4
        >>> diameter_of_binary_tree_iterative(BinaryTreeNode(1))
        1
        >>> diameter_of_binary_tree_iterative(None)
        0
    """
    if root is None:
        return 0
    # Root-first order: every parent appears before its children, so walking
    # the list backwards handles children before parents.
    order: list[BinaryTreeNode[T]] = []
    stack: list[BinaryTreeNode[T]] = [root]
    while stack:
        node = stack.pop()
        order.append(node)
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)

    heights: dict[BinaryTreeNode[T], int] = {}
    best = 0
    for node in reversed(order):
        left = heights[node.left] if node.left is not None else 0
        right = heights[node.right] if node.right is not None else 0
        heights[node] = max(left, right) + 1
        best = max(best, left + right + 1)
    return best


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
