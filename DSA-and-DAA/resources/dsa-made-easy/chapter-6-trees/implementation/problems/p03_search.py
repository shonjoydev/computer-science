"""Search for an element in a binary tree (Problem 3).

Problem
-------
Given a binary tree (not a search tree) and a value, report whether the value
occurs anywhere in the tree.

Solutions
---------
``contains``
    Check the root, then search the left subtree and, if needed, the right
    subtree. O(n) time, O(h) stack.
``contains_iterative``
    The same search with an explicit stack, so deep trees cannot exhaust the
    recursion limit. O(n) time, O(h) extra space on a balanced tree.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "contains",
    "contains_iterative",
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


def contains(root: BinaryTreeNode[T] | None, data: T) -> bool:
    """Return ``True`` if ``data`` occurs anywhere in the tree.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2), BinaryTreeNode(3))
        >>> contains(tree, 3), contains(tree, 9), contains(None, 1)
        (True, False, False)
    """
    if root is None:
        return False
    if root.data == data:
        return True
    return contains(root.left, data) or contains(root.right, data)


def contains_iterative(root: BinaryTreeNode[T] | None, data: T) -> bool:
    """Return ``True`` if ``data`` occurs anywhere in the tree, without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4)), N(3))
        >>> contains_iterative(tree, 4), contains_iterative(tree, 9)
        (True, False)
        >>> contains_iterative(None, 1)
        False
    """
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        if node.data == data:
            return True
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return False


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
