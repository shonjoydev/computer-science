"""Kth smallest element of a BST (Problem 60).

Problem
-------
Return the k-th smallest key (``k = 1`` is the minimum) of a BST.

Solutions
---------
``kth_smallest``
    The InOrder traversal of a BST yields the keys in sorted order, so run an
    iterative InOrder traversal and stop at the k-th visited node. O(h + k)
    time, O(h) stack.
``kth_smallest_recursive``
    The same idea with recursion and a counter shared through a closure.

(If each node also stored its subtree size, the answer could be found in
O(h); see ``concepts/augmented_tree.py``.)

``ValueError`` is raised when ``k`` is outside ``1..n``.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "kth_smallest",
    "kth_smallest_recursive",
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


def kth_smallest(root: BinaryTreeNode[int] | None, k: int) -> int:
    """Return the k-th smallest key using an iterative InOrder traversal.

    Raises:
        ValueError: If ``k`` is not between 1 and the number of nodes.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(5, N(3, N(2), N(4)), N(8, N(7), N(9)))
        >>> [kth_smallest(tree, k) for k in range(1, 8)]
        [2, 3, 4, 5, 7, 8, 9]
        >>> kth_smallest(tree, 8)
        Traceback (most recent call last):
            ...
        ValueError: k is out of range
    """
    stack: list[BinaryTreeNode[int]] = []
    node = root
    remaining = k
    while (stack or node is not None) and remaining > 0:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        remaining -= 1
        if remaining == 0:
            return node.data
        node = node.right
    raise ValueError("k is out of range")


def kth_smallest_recursive(root: BinaryTreeNode[int] | None, k: int) -> int:
    """Return the k-th smallest key using a recursive InOrder traversal.

    Examples:
        >>> N = BinaryTreeNode
        >>> kth_smallest_recursive(N(5, N(3), N(8)), 2)
        5
        >>> kth_smallest_recursive(None, 1)
        Traceback (most recent call last):
            ...
        ValueError: k is out of range
    """
    remaining = k

    def visit(node: BinaryTreeNode[int] | None) -> int | None:
        nonlocal remaining
        if node is None:
            return None
        found = visit(node.left)
        if found is not None:
            return found
        remaining -= 1
        if remaining == 0:
            return node.data
        return visit(node.right)

    result = visit(root)
    if result is None:
        raise ValueError("k is out of range")
    return result


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
