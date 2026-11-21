"""Build a binary tree from its InOrder and PreOrder traversals (Problem 27).

Problem
-------
Given the InOrder and PreOrder sequences of a binary tree with distinct values,
reconstruct the tree. For InOrder ``D B E A F C`` and PreOrder
``A B D E C F`` the tree is ``A(B(D, E), C(F, -))``.

Solution
--------
``build_from_in_pre``
    The first PreOrder element is the root. Its position in the InOrder
    sequence splits the remaining values into the left and the right subtree;
    the same step is repeated recursively. A dictionary from value to InOrder
    index makes each split O(1), so the whole construction is O(n) time and
    O(n) space (the dictionary plus the recursion stack).

``ValueError`` is raised when the sequences differ in length or contents, or
contain duplicates.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "build_from_in_pre",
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
    """Return the tree as nested ``(data, left, right)`` tuples (handy for printing and tests)."""
    if root is None:
        return None
    return (root.data, to_tuple(root.left), to_tuple(root.right))


def build_from_in_pre(inorder: Sequence[T], preorder: Sequence[T]) -> BinaryTreeNode[T] | None:
    """Rebuild the tree whose InOrder and PreOrder traversals are given.

    Raises:
        ValueError: If the sequences are not traversals of the same tree.

    Examples:
        >>> root = build_from_in_pre("DBEAFC", "ABDECF")
        >>> to_tuple(root)
        ('A', ('B', ('D', None, None), ('E', None, None)), ('C', ('F', None, None), None))
        >>> build_from_in_pre([], []) is None
        True
        >>> build_from_in_pre("AB", "AC")
        Traceback (most recent call last):
            ...
        ValueError: the sequences are not traversals of the same tree
    """
    if len(inorder) != len(preorder) or len(set(inorder)) != len(inorder):
        raise ValueError("the sequences are not traversals of the same tree")
    position = {value: index for index, value in enumerate(inorder)}
    if any(value not in position for value in preorder):
        raise ValueError("the sequences are not traversals of the same tree")

    next_root = 0

    def build(low: int, high: int) -> BinaryTreeNode[T] | None:
        """Build the subtree covering ``inorder[low:high + 1]``."""
        nonlocal next_root
        if low > high:
            return None
        value = preorder[next_root]
        next_root += 1
        node = BinaryTreeNode(value)
        split = position[value]
        node.left = build(low, split - 1)
        node.right = build(split + 1, high)
        return node

    return build(0, len(inorder) - 1)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
