"""Isomorphic trees (Problem 42).

Problem
-------
Two binary trees are isomorphic when they have the same structure; the values
of the nodes are irrelevant.

Solutions
---------
``are_isomorphic``
    Both trees are empty, or both are non-empty and their left subtrees and
    their right subtrees are isomorphic. O(min(m, n)) time, O(h) stack.
``are_isomorphic_iterative``
    The same comparison over an explicit stack of node pairs.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "are_isomorphic",
    "are_isomorphic_iterative",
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


def are_isomorphic(root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None) -> bool:
    """Return ``True`` if the two trees have the same shape.

    Examples:
        >>> N = BinaryTreeNode
        >>> a = N(1, N(2, N(4)), N(3))
        >>> are_isomorphic(a, N("x", N("y", N("z")), N("w")))
        True
        >>> are_isomorphic(a, N(1, N(2), N(3, N(4))))
        False
        >>> are_isomorphic(None, None), are_isomorphic(a, None)
        (True, False)
    """
    if root1 is None and root2 is None:
        return True
    if root1 is None or root2 is None:
        return False
    return are_isomorphic(root1.left, root2.left) and are_isomorphic(root1.right, root2.right)


def are_isomorphic_iterative(
    root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None
) -> bool:
    """Return ``True`` if the two trees have the same shape, without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> are_isomorphic_iterative(N(1, N(2)), N(5, N(6)))
        True
        >>> are_isomorphic_iterative(N(1, N(2)), N(5, None, N(6)))
        False
    """
    stack = [(root1, root2)]
    while stack:
        first, second = stack.pop()
        if first is None and second is None:
            continue
        if first is None or second is None:
            return False
        stack.append((first.left, second.left))
        stack.append((first.right, second.right))
    return True


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
