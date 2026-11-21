"""Lowest common ancestor in a binary search tree (Problem 47).

Problem
-------
Find the lowest common ancestor (LCA) of two keys that are present in a BST.

Solution
--------
``lca_bst``
    Walk down from the root. While both keys are smaller than the current key
    the LCA lies to the left; while both are larger it lies to the right. The
    first node whose key lies between the two (inclusive) is the LCA. The order
    of the two keys does not matter. O(h) time, O(1) space.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "lca_bst",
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


def lca_bst(root: BinaryTreeNode | None, a: int, b: int) -> BinaryTreeNode | None:
    """Return the lowest common ancestor of the values ``a`` and ``b`` in a BST.

    Both values are assumed to be present in the tree; the order of ``a`` and
    ``b`` does not matter.

    Examples:
        >>> tree = BinaryTreeNode(
        ...     6,
        ...     BinaryTreeNode(2, BinaryTreeNode(1), BinaryTreeNode(4)),
        ...     BinaryTreeNode(8),
        ... )
        >>> lca_bst(tree, 1, 4).data, lca_bst(tree, 4, 8).data, lca_bst(tree, 2, 4).data
        (2, 6, 2)
    """
    node = root
    while node is not None:
        if a < node.data and b < node.data:
            node = node.left
        elif a > node.data and b > node.data:
            node = node.right
        else:
            return node
    return None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
