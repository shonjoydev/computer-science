"""Count the full nodes of a binary tree without recursion (Problem 15).

Problem
-------
A *full node* has both a left and a right child. Count the full nodes of a
binary tree without using recursion.

Solutions
---------
``count_full_nodes``
    Level order traversal with a queue; count nodes that have two children.
    O(n) time, O(w) space.
``count_full_nodes_recursive``
    The same count with recursion. O(n) time, O(h) stack.

Useful identity: ``leaves == full_nodes + 1`` in every non-empty binary tree.
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "count_full_nodes",
    "count_full_nodes_recursive",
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


def count_full_nodes(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of nodes that have both children, without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3))
        >>> count_full_nodes(tree)
        2
        >>> count_full_nodes(N(1, N(2))), count_full_nodes(None)
        (0, 0)
    """
    count = 0
    queue: deque[BinaryTreeNode[T]] = deque([root] if root is not None else [])
    while queue:
        node = queue.popleft()
        if node.left is not None and node.right is not None:
            count += 1
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return count


def count_full_nodes_recursive(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of nodes that have both children, using recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> count_full_nodes_recursive(N(1, N(2, N(4), N(5)), N(3)))
        2
    """
    if root is None:
        return 0
    here = 1 if root.left is not None and root.right is not None else 0
    return here + count_full_nodes_recursive(root.left) + count_full_nodes_recursive(root.right)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
