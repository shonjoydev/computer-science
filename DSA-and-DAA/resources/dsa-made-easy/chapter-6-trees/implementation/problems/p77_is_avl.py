"""Check whether a BST is an AVL tree (Problem 77).

Problem
-------
Decide whether a binary tree is an AVL tree: a binary search tree in which the
heights of the left and right subtrees of every node differ by at most 1.

Solutions
---------
``is_height_balanced``
    Returns every subtree's height from the recursion and gives up as soon as
    some node is unbalanced (height ``-1`` is used as the failure signal).
    Balance only; heights are recomputed, never read from the nodes. O(n) time,
    O(h) stack.
``is_avl_tree``
    Checks the BST ordering *and* the balance in the same single pass by also
    passing an open key interval down. O(n) time, O(h) stack.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "is_avl_tree",
    "is_height_balanced",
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


def _balanced_height(node: BinaryTreeNode[T] | None) -> int:
    """Return the subtree's height in nodes (0 if empty), or -1 if it is unbalanced."""
    if node is None:
        return 0
    left = _balanced_height(node.left)
    if left == -1:
        return -1
    right = _balanced_height(node.right)
    if right == -1 or abs(left - right) > 1:
        return -1
    return max(left, right) + 1


def is_height_balanced(root: BinaryTreeNode[T] | None) -> bool:
    """Return ``True`` if every node's subtree heights differ by at most 1.

    Examples:
        >>> N = BinaryTreeNode
        >>> is_height_balanced(N(2, N(1), N(3))), is_height_balanced(None)
        (True, True)
        >>> is_height_balanced(N(1, None, N(2, None, N(3))))
        False
    """
    return _balanced_height(root) != -1


def is_avl_tree(root: BinaryTreeNode[int] | None) -> bool:
    """Return ``True`` if the tree is a BST (distinct keys) and height balanced.

    Examples:
        >>> N = BinaryTreeNode
        >>> is_avl_tree(N(4, N(2, N(1), N(3)), N(6)))
        True
        >>> is_avl_tree(N(4, N(2, N(1), N(5)), N(6)))  # balanced but 5 is out of order
        False
        >>> is_avl_tree(N(1, None, N(2, None, N(3))))  # ordered but unbalanced
        False
    """

    def check(node: BinaryTreeNode[int] | None, low: int | None, high: int | None) -> int:
        if node is None:
            return 0
        if (low is not None and node.data <= low) or (high is not None and node.data >= high):
            return -1
        left = check(node.left, low, node.data)
        if left == -1:
            return -1
        right = check(node.right, node.data, high)
        if right == -1 or abs(left - right) > 1:
            return -1
        return max(left, right) + 1

    return check(root, None, None) != -1


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
