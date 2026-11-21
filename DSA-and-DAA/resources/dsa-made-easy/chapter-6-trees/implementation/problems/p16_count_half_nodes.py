"""Count the half nodes of a binary tree without recursion (Problem 16).

Problem
-------
A *half node* has exactly one child. Count the half nodes of a binary tree
without using recursion.

Solutions
---------
``count_half_nodes``
    Level order traversal with a queue; a node is a half node when exactly one
    of its two children is present. O(n) time, O(w) space.
``count_half_nodes_recursive``
    The same count with recursion. O(n) time, O(h) stack.
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "count_half_nodes",
    "count_half_nodes_recursive",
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


def count_half_nodes(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of nodes with exactly one child, without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4)), N(3))
        >>> count_half_nodes(tree)
        1
        >>> count_half_nodes(N(1, N(2, N(3)))), count_half_nodes(None)
        (2, 0)
    """
    count = 0
    queue: deque[BinaryTreeNode[T]] = deque([root] if root is not None else [])
    while queue:
        node = queue.popleft()
        if (node.left is None) != (node.right is None):
            count += 1
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return count


def count_half_nodes_recursive(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of nodes with exactly one child, using recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> count_half_nodes_recursive(N(1, N(2, N(4)), N(3)))
        1
    """
    if root is None:
        return 0
    here = 1 if (root.left is None) != (root.right is None) else 0
    return here + count_half_nodes_recursive(root.left) + count_half_nodes_recursive(root.right)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
