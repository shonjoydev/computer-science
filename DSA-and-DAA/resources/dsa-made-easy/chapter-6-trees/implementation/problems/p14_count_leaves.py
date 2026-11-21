"""Count the leaves of a binary tree without recursion (Problem 14).

Problem
-------
Return the number of leaves (nodes without children) of a binary tree, without
using recursion.

Solutions
---------
``count_leaves``
    Visit every node with an explicit stack and count those with no children.
    O(n) time, O(h) extra space on a balanced tree.
``count_leaves_recursive``
    ``leaves(left) + leaves(right)``, with a leaf counting as 1. O(n) time,
    O(h) stack.

In every binary tree the number of leaves equals the number of nodes with two
children plus one (see Problem 15).
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "count_leaves",
    "count_leaves_recursive",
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


def count_leaves(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of leaves using an explicit stack.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3))
        >>> count_leaves(tree)
        3
        >>> count_leaves(N(1)), count_leaves(None)
        (1, 0)
    """
    count = 0
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        if node.left is None and node.right is None:
            count += 1
            continue
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return count


def count_leaves_recursive(root: BinaryTreeNode[T] | None) -> int:
    """Return the number of leaves using recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> count_leaves_recursive(N(1, N(2, N(4), N(5)), N(3)))
        3
        >>> count_leaves_recursive(None)
        0
    """
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return count_leaves_recursive(root.left) + count_leaves_recursive(root.right)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
