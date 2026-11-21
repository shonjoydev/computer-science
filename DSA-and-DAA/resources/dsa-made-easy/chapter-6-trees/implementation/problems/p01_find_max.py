"""Find the maximum element in a binary tree (Problems 1 and 2).

Problem
-------
Return the largest value stored in a binary tree. An empty tree has no
maximum, so ``ValueError`` is raised.

Solutions
---------
``find_max_recursive``
    The answer is the largest of the root, the maximum of the left subtree and
    the maximum of the right subtree. O(n) time, O(h) stack.
``find_max_level_order`` (Problem 2, no recursion)
    Level order traversal with a queue, keeping the best value seen so far.
    O(n) time, O(w) space for a tree of maximum width ``w``.
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "find_max_level_order",
    "find_max_recursive",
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


def find_max_recursive(root: BinaryTreeNode | None) -> int:
    """Return the maximum value in the tree using recursion.

    Raises:
        ValueError: If the tree is empty.

    Examples:
        >>> tree = BinaryTreeNode(3, BinaryTreeNode(9), BinaryTreeNode(5, BinaryTreeNode(7)))
        >>> find_max_recursive(tree)
        9
    """
    if root is None:
        raise ValueError("an empty tree has no maximum")
    best = root.data
    for child in (root.left, root.right):
        if child is not None:
            best = max(best, find_max_recursive(child))
    return best


def find_max_level_order(root: BinaryTreeNode | None) -> int:
    """Return the maximum value in the tree using a level order traversal.

    Raises:
        ValueError: If the tree is empty.

    Examples:
        >>> tree = BinaryTreeNode(3, BinaryTreeNode(9), BinaryTreeNode(5, BinaryTreeNode(7)))
        >>> find_max_level_order(tree)
        9
    """
    if root is None:
        raise ValueError("an empty tree has no maximum")
    best = root.data
    queue: deque[BinaryTreeNode] = deque([root])
    while queue:
        node = queue.popleft()
        best = max(best, node.data)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return best


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
