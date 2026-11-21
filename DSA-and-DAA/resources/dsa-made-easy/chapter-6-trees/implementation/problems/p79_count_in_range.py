"""Count the nodes of a BST in a range (Problem 79).

Problem
-------
Given a BST (for example an AVL tree) and integers ``a <= b``, count the keys
``k`` with ``a <= k <= b``.

Solutions
---------
``count_in_range``
    Three cases per node: its key is inside ``[a, b]`` (count it and look at both
    subtrees), below ``a`` (everything on the left is smaller too, so only the
    right subtree can contain answers) or above ``b`` (only the left subtree).
    O(n) in the worst case, when the range covers the whole tree; O(h) =
    O(log n) when the range is small, because only one path is followed.
``count_in_range_iterative``
    The same pruning with an explicit stack.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "count_in_range",
    "count_in_range_iterative",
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


def count_in_range(root: BinaryTreeNode[int] | None, a: int, b: int) -> int:
    """Return the number of keys ``k`` with ``a <= k <= b``.

    Raises:
        ValueError: If ``a > b``.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(8, N(4, N(2), N(6)), N(12, N(10), N(14)))
        >>> count_in_range(tree, 5, 11), count_in_range(tree, 0, 100), count_in_range(tree, 15, 20)
        (3, 7, 0)
        >>> count_in_range(None, 1, 2)
        0
    """
    if a > b:
        raise ValueError("a must not exceed b")
    if root is None:
        return 0
    if root.data < a:
        return count_in_range(root.right, a, b)
    if root.data > b:
        return count_in_range(root.left, a, b)
    return 1 + count_in_range(root.left, a, b) + count_in_range(root.right, a, b)


def count_in_range_iterative(root: BinaryTreeNode[int] | None, a: int, b: int) -> int:
    """Return the same count without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(8, N(4, N(2), N(6)), N(12, N(10), N(14)))
        >>> count_in_range_iterative(tree, 5, 11)
        3
    """
    if a > b:
        raise ValueError("a must not exceed b")
    count = 0
    stack: list[BinaryTreeNode[int] | None] = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        if node.data < a:
            stack.append(node.right)
        elif node.data > b:
            stack.append(node.left)
        else:
            count += 1
            stack.append(node.left)
            stack.append(node.right)
    return count


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
