"""Size of a binary tree (Problems 6 and 7).

Problem
-------
Return the number of nodes in a binary tree.

Solutions
---------
``size_of_binary_tree``
    ``size(left) + 1 + size(right)``. O(n) time, O(h) stack.
``size_of_binary_tree_iterative`` (Problem 7, no recursion)
    Pop nodes from an explicit stack and count them. O(n) time, O(h) extra
    space on a balanced tree.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "size_of_binary_tree",
    "size_of_binary_tree_iterative",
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


def size_of_binary_tree(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of nodes in the tree.

    Examples:
        >>> size_of_binary_tree(BinaryTreeNode(1, BinaryTreeNode(2), BinaryTreeNode(3)))
        3
        >>> size_of_binary_tree(None)
        0
    """
    if root is None:
        return 0
    return size_of_binary_tree(root.left) + 1 + size_of_binary_tree(root.right)


def size_of_binary_tree_iterative(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of nodes in the tree without recursion.

    Uses an explicit stack, so deep trees cannot raise ``RecursionError``.

    Examples:
        >>> size_of_binary_tree_iterative(
        ...     BinaryTreeNode(1, BinaryTreeNode(2), BinaryTreeNode(3))
        ... )
        3
        >>> size_of_binary_tree_iterative(None)
        0
    """
    if root is None:
        return 0
    count = 0
    stack: list[BinaryTreeNode[T]] = [root]
    while stack:
        node = stack.pop()
        count += 1
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return count


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
