"""Prune a BST to a key range (Problems 87 and 68).

Problem
-------
Given a BST and a range ``[low, high]``, remove every node whose key lies
outside the range and return the new root (the result is again a BST).
Problem 68 (trim the tree so that all keys lie between A and B) is the same
problem.

Solutions
---------
``prune_bst``
    PostOrder: both subtrees are pruned first, then the node itself is judged.
    A key inside the range keeps the node. A key below ``low`` discards the
    node *and its left subtree* (all smaller still) and returns the pruned
    right subtree; a key above ``high`` returns the pruned left subtree.
    O(n) time, O(h) stack.
``prune_bst_fast``
    The same decision taken *before* recursing, so discarded subtrees are never
    visited: a key below ``low`` continues with the right child only and a key
    above ``high`` with the left child only. O(h + k) time for ``k`` kept
    nodes, O(h) stack.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "prune_bst",
    "prune_bst_fast",
    "to_tuple",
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


def to_tuple(root: BinaryTreeNode[T] | None) -> tuple | None:
    """Return the tree as nested ``(data, left, right)`` tuples."""
    if root is None:
        return None
    return (root.data, to_tuple(root.left), to_tuple(root.right))


def prune_bst(root: BinaryTreeNode[int] | None, low: int, high: int) -> BinaryTreeNode[int] | None:
    """Remove the keys outside ``[low, high]`` using a PostOrder traversal.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(6, N(2, N(1), N(4, N(3))), N(8, N(7), N(9)))
        >>> to_tuple(prune_bst(tree, 3, 8))
        (6, (4, (3, None, None), None), (8, (7, None, None), None))
        >>> prune_bst(N(5), 6, 9) is None, prune_bst(None, 1, 2) is None
        (True, True)
    """
    if root is None:
        return None
    root.left = prune_bst(root.left, low, high)
    root.right = prune_bst(root.right, low, high)
    if root.data < low:
        return root.right
    if root.data > high:
        return root.left
    return root


def prune_bst_fast(
    root: BinaryTreeNode[int] | None, low: int, high: int
) -> BinaryTreeNode[int] | None:
    """Remove the keys outside ``[low, high]`` without visiting discarded subtrees.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(6, N(2, N(1), N(4, N(3))), N(8, N(7), N(9)))
        >>> to_tuple(prune_bst_fast(tree, 3, 8))
        (6, (4, (3, None, None), None), (8, (7, None, None), None))
    """
    if root is None:
        return None
    if root.data < low:
        return prune_bst_fast(root.right, low, high)
    if root.data > high:
        return prune_bst_fast(root.left, low, high)
    root.left = prune_bst_fast(root.left, low, high)
    root.right = prune_bst_fast(root.right, low, high)
    return root


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
