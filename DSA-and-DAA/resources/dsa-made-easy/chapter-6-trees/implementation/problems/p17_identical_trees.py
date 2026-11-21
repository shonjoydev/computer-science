"""Structurally identical binary trees (Problem 17).

Problem
-------
Two binary trees are structurally identical when they have the same shape and
equal values at every position. Decide whether two given trees are.

Solutions
---------
``are_structurally_identical``
    Compare the roots, then recurse into the left pair and the right pair.
    O(min(m, n)) time, O(h) stack.
``are_structurally_identical_iterative``
    The same comparison over an explicit stack of node pairs. O(min(m, n))
    time, O(h) extra space on a balanced tree.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "are_structurally_identical",
    "are_structurally_identical_iterative",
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


def are_structurally_identical(
    root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None
) -> bool:
    """Return ``True`` if both trees have the same shape and values.

    Examples:
        >>> a = BinaryTreeNode(1, BinaryTreeNode(2), BinaryTreeNode(3))
        >>> b = BinaryTreeNode(1, BinaryTreeNode(2), BinaryTreeNode(3))
        >>> c = BinaryTreeNode(1, BinaryTreeNode(2))
        >>> are_structurally_identical(a, b), are_structurally_identical(a, c)
        (True, False)
        >>> are_structurally_identical(None, None)
        True
    """
    if root1 is None and root2 is None:
        return True
    if root1 is None or root2 is None:
        return False
    return (
        root1.data == root2.data
        and are_structurally_identical(root1.left, root2.left)
        and are_structurally_identical(root1.right, root2.right)
    )


def are_structurally_identical_iterative(
    root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None
) -> bool:
    """Return ``True`` if both trees have the same shape and values, without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> a = N(1, N(2), N(3))
        >>> are_structurally_identical_iterative(a, N(1, N(2), N(3)))
        True
        >>> are_structurally_identical_iterative(a, N(1, N(2), N(4)))
        False
        >>> are_structurally_identical_iterative(a, N(1, N(2)))
        False
        >>> are_structurally_identical_iterative(None, None)
        True
    """
    stack = [(root1, root2)]
    while stack:
        first, second = stack.pop()
        if first is None and second is None:
            continue
        if first is None or second is None or first.data != second.data:
            return False
        stack.append((first.left, second.left))
        stack.append((first.right, second.right))
    return True


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
