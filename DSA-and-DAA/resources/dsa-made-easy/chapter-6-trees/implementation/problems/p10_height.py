"""Height of a binary tree (Problems 10 and 11).

Problem
-------
Return the height of a binary tree, counted in nodes on the longest
root-to-leaf path: an empty tree has height 0 and a single node height 1. (This
is one more than the edge-based height used in the chapter glossary.)

Solutions
---------
``height_of_binary_tree``
    ``1 + max(height(left), height(right))``. O(n) time, O(h) stack.
``height_of_binary_tree_iterative`` (Problem 11, no recursion)
    Level order traversal that processes exactly one level per outer loop
    iteration and counts the levels. O(n) time, O(w) space.
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "height_of_binary_tree",
    "height_of_binary_tree_iterative",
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


def height_of_binary_tree(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of nodes on the longest root-to-leaf path.

    Examples:
        >>> height_of_binary_tree(BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4))))
        3
        >>> height_of_binary_tree(None)
        0
    """
    if root is None:
        return 0
    return max(height_of_binary_tree(root.left), height_of_binary_tree(root.right)) + 1


def height_of_binary_tree_iterative(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of nodes on the longest root-to-leaf path, without recursion.

    Level order traversal: the height equals the number of levels.

    Examples:
        >>> height_of_binary_tree_iterative(
        ...     BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)))
        ... )
        3
        >>> height_of_binary_tree_iterative(None)
        0
    """
    if root is None:
        return 0
    height = 0
    queue: deque[BinaryTreeNode[T]] = deque([root])
    while queue:
        height += 1
        for _ in range(len(queue)):  # process exactly one level
            node = queue.popleft()
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return height


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
