"""Check whether a binary tree is a BST (Problems 50, 51, 52 and 53).

Problem
-------
Decide whether a binary tree with distinct keys is a binary search tree: for
every node all keys of the left subtree are smaller and all keys of the right
subtree are larger.

Solutions
---------
``is_bst_local_check`` (Problem 50, **incorrect**)
    Compares each node only with its direct children. It accepts trees in which
    a deeper node violates an ancestor, so it is kept only to show why checking
    the current node is not enough.
``is_bst_min_max`` (Problem 51)
    For every node, the maximum of the left subtree must be smaller and the
    minimum of the right subtree larger. Correct, but each node re-scans its
    subtrees: O(n^2) time in the worst case, O(h) stack.
``is_bst_bounds`` (Problem 52)
    Passes an open interval ``(low, high)`` down the tree and narrows it at
    every step. O(n) time, O(h) stack.
``is_bst_inorder`` (Problem 53)
    The InOrder traversal of a BST is strictly increasing, so keep the
    previously visited key and compare. Iterative, O(n) time, O(h) stack.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "is_bst_bounds",
    "is_bst_inorder",
    "is_bst_local_check",
    "is_bst_min_max",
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


def is_bst_local_check(root: BinaryTreeNode[int] | None) -> bool:
    """Compare every node only with its children (WRONG: kept as a counter-example).

    Examples:
        >>> N = BinaryTreeNode
        >>> bad = N(5, N(3, N(1), N(6)), N(8))  # 6 sits in the left subtree of 5
        >>> is_bst_local_check(bad)
        True
        >>> is_bst_bounds(bad)
        False
    """
    if root is None:
        return True
    if root.left is not None and root.left.data >= root.data:
        return False
    if root.right is not None and root.right.data <= root.data:
        return False
    return is_bst_local_check(root.left) and is_bst_local_check(root.right)


def _minimum(node: BinaryTreeNode[int]) -> int:
    return min(
        [node.data]
        + ([_minimum(node.left)] if node.left else [])
        + ([_minimum(node.right)] if node.right else [])
    )


def _maximum(node: BinaryTreeNode[int]) -> int:
    return max(
        [node.data]
        + ([_maximum(node.left)] if node.left else [])
        + ([_maximum(node.right)] if node.right else [])
    )


def is_bst_min_max(root: BinaryTreeNode[int] | None) -> bool:
    """Check the BST property with subtree minima and maxima (O(n^2)).

    Examples:
        >>> N = BinaryTreeNode
        >>> is_bst_min_max(N(5, N(3, N(1), N(4)), N(8)))
        True
        >>> is_bst_min_max(N(5, N(3, N(1), N(6)), N(8)))
        False
        >>> is_bst_min_max(None)
        True
    """
    if root is None:
        return True
    if root.left is not None and _maximum(root.left) >= root.data:
        return False
    if root.right is not None and _minimum(root.right) <= root.data:
        return False
    return is_bst_min_max(root.left) and is_bst_min_max(root.right)


def is_bst_bounds(root: BinaryTreeNode[int] | None) -> bool:
    """Check the BST property by narrowing an open interval (O(n)).

    Examples:
        >>> N = BinaryTreeNode
        >>> is_bst_bounds(N(5, N(3, N(1), N(4)), N(8)))
        True
        >>> is_bst_bounds(N(5, N(3), N(5)))  # duplicates are not allowed
        False
    """

    def check(node: BinaryTreeNode[int] | None, low: int | None, high: int | None) -> bool:
        if node is None:
            return True
        if (low is not None and node.data <= low) or (high is not None and node.data >= high):
            return False
        return check(node.left, low, node.data) and check(node.right, node.data, high)

    return check(root, None, None)


def is_bst_inorder(root: BinaryTreeNode[int] | None) -> bool:
    """Check the BST property by verifying the InOrder sequence increases (O(n)).

    Examples:
        >>> N = BinaryTreeNode
        >>> is_bst_inorder(N(5, N(3, N(1), N(4)), N(8)))
        True
        >>> is_bst_inorder(N(5, N(3, N(1), N(6)), N(8)))
        False
        >>> is_bst_inorder(None)
        True
    """
    stack: list[BinaryTreeNode[int]] = []
    previous: int | None = None
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if previous is not None and node.data <= previous:
            return False
        previous = node.data
        node = node.right
    return True


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
