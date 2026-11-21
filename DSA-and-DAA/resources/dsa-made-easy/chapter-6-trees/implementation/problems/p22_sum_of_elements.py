"""Sum of all elements of a binary tree (Problems 22 and 23).

Problem
-------
Return the sum of every value stored in a binary tree of numbers.

Solutions
---------
``sum_of_elements``
    ``value + sum(left) + sum(right)``. O(n) time, O(h) stack.
``sum_of_elements_iterative`` (Problem 23, no recursion)
    Add each node popped from an explicit stack. O(n) time, O(h) extra space on
    a balanced tree (up to O(n) on a degenerate one).
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "sum_of_elements",
    "sum_of_elements_iterative",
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


def sum_of_elements(root: BinaryTreeNode[int] | None) -> int:
    """Return the sum of all values in the tree (0 for an empty tree).

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> sum_of_elements(tree)
        10
        >>> sum_of_elements(None)
        0
    """
    if root is None:
        return 0
    return root.data + sum_of_elements(root.left) + sum_of_elements(root.right)


def sum_of_elements_iterative(root: BinaryTreeNode[int] | None) -> int:
    """Return the sum of all values in the tree without recursion.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> sum_of_elements_iterative(tree)
        10
        >>> sum_of_elements_iterative(None)
        0
    """
    if root is None:
        return 0
    total = 0
    stack: list[BinaryTreeNode[int]] = [root]
    while stack:
        node = stack.pop()
        total += node.data
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return total


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
