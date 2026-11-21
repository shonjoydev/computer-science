"""Deepest node of a binary tree (Problem 12).

Problem
-------
Return the deepest node. When several nodes share the maximum depth, the
rightmost one is returned (the last node of a level order traversal).

Solutions
---------
``deepest_node``
    Level order traversal; the last node dequeued is the deepest. O(n) time,
    O(w) space.
``deepest_node_recursive``
    Every call returns ``(depth, node)`` for its subtree; the deeper side wins,
    and ties go to the right. O(n) time, O(h) stack.
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "deepest_node",
    "deepest_node_recursive",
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


def deepest_node(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    """Return the last node in level order, or ``None`` for an empty tree.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> deepest_node(tree).data
        7
        >>> deepest_node(N(1, N(2, N(4)))).data
        4
        >>> deepest_node(None) is None
        True
    """
    if root is None:
        return None
    queue: deque[BinaryTreeNode[T]] = deque([root])
    node = root
    while queue:
        node = queue.popleft()
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return node


def deepest_node_recursive(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    """Return the deepest (rightmost on ties) node using recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> deepest_node_recursive(tree).data
        7
        >>> deepest_node_recursive(None) is None
        True
    """

    def visit(node: BinaryTreeNode[T] | None, depth: int) -> tuple[int, BinaryTreeNode[T] | None]:
        if node is None:
            return -1, None
        left = visit(node.left, depth + 1)
        right = visit(node.right, depth + 1)
        best = right if right[0] >= left[0] else left
        return best if best[0] > depth else (depth, node)

    return visit(root, 0)[1]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
