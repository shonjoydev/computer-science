"""Are two trees mirrors of each other? (Problem 25).

Problem
-------
Two binary trees are mirrors when one becomes the other after interchanging the
left and right children of every node. Decide whether two trees are.

Solutions
---------
``are_mirrors``
    Compare the roots, then compare the left subtree of the first tree with the
    *right* subtree of the second, and vice versa. With
    ``compare_data=False`` only the shapes are compared. O(min(m, n)) time,
    O(h) stack.
``are_mirrors_iterative``
    The same check over an explicit stack of node pairs.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "are_mirrors",
    "are_mirrors_iterative",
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


def are_mirrors(
    root1: BinaryTreeNode[T] | None,
    root2: BinaryTreeNode[T] | None,
    compare_data: bool = True,
) -> bool:
    """Return ``True`` if the trees are mirror images of each other.

    Args:
        root1: Root of the first tree.
        root2: Root of the second tree.
        compare_data: When ``False``, only the shapes must be mirrored.

    Examples:
        >>> N = BinaryTreeNode
        >>> a = N(1, N(2, N(4)), N(3))
        >>> b = N(1, N(3), N(2, None, N(4)))
        >>> are_mirrors(a, b)
        True
        >>> are_mirrors(a, N(1, N(3), N(2, N(4))))
        False
        >>> are_mirrors(a, N(9, N(7), N(8, None, N(6))), compare_data=False)
        True
        >>> are_mirrors(None, None), are_mirrors(a, None)
        (True, False)
    """
    if root1 is None and root2 is None:
        return True
    if root1 is None or root2 is None:
        return False
    if compare_data and root1.data != root2.data:
        return False
    return are_mirrors(root1.left, root2.right, compare_data) and are_mirrors(
        root1.right, root2.left, compare_data
    )


def are_mirrors_iterative(
    root1: BinaryTreeNode[T] | None,
    root2: BinaryTreeNode[T] | None,
    compare_data: bool = True,
) -> bool:
    """Return ``True`` if the trees are mirror images, without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> a = N(1, N(2, N(4)), N(3))
        >>> are_mirrors_iterative(a, N(1, N(3), N(2, None, N(4))))
        True
        >>> are_mirrors_iterative(a, a)
        False
    """
    stack = [(root1, root2)]
    while stack:
        first, second = stack.pop()
        if first is None and second is None:
            continue
        if first is None or second is None:
            return False
        if compare_data and first.data != second.data:
            return False
        stack.append((first.left, second.right))
        stack.append((first.right, second.left))
    return True


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
