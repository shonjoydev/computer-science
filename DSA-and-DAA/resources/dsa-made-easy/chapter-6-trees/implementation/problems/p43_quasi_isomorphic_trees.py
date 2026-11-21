"""Quasi-isomorphic trees (Problem 43).

Problem
-------
Two trees are quasi-isomorphic when one can be turned into the other by swapping
the left and right children of some nodes. Only the shape matters, not the
values.

Solutions
---------
``are_quasi_isomorphic``
    Two non-empty trees are quasi-isomorphic when their children match
    straight (left with left, right with right) *or* crossed (left with right,
    right with left). Up to four recursive calls per node, O(n^2) worst case.
``canonical_shape`` / ``are_quasi_isomorphic_canonical``
    Describe every subtree by a canonical tuple whose two children are put in
    sorted order; quasi-isomorphic trees have equal canonical shapes. Building
    the shapes costs O(n log n) (the cost of ordering two children is
    proportional to the smaller one) and the final comparison O(n).
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "are_quasi_isomorphic",
    "are_quasi_isomorphic_canonical",
    "canonical_shape",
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


def are_quasi_isomorphic(root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None) -> bool:
    """Return ``True`` if the trees match after swapping children at some nodes.

    Examples:
        >>> N = BinaryTreeNode
        >>> a = N(1, N(2, N(4)), N(3))
        >>> b = N(9, N(8), N(7, None, N(6)))
        >>> are_quasi_isomorphic(a, b)
        True
        >>> are_quasi_isomorphic(a, N(1, N(2, N(4)), N(3, N(5))))
        False
        >>> are_quasi_isomorphic(None, None), are_quasi_isomorphic(a, None)
        (True, False)
    """
    if root1 is None and root2 is None:
        return True
    if root1 is None or root2 is None:
        return False
    straight = are_quasi_isomorphic(root1.left, root2.left) and are_quasi_isomorphic(
        root1.right, root2.right
    )
    if straight:
        return True
    return are_quasi_isomorphic(root1.left, root2.right) and are_quasi_isomorphic(
        root1.right, root2.left
    )


def canonical_shape(root: BinaryTreeNode[T] | None) -> tuple:
    """Return a shape description that ignores values and the order of children.

    Examples:
        >>> N = BinaryTreeNode
        >>> canonical_shape(None)
        ()
        >>> canonical_shape(N(1, N(2), None)) == canonical_shape(N(5, None, N(6)))
        True
    """
    if root is None:
        return ()
    left = canonical_shape(root.left)
    right = canonical_shape(root.right)
    return (left, right) if left <= right else (right, left)


def are_quasi_isomorphic_canonical(
    root1: BinaryTreeNode[T] | None, root2: BinaryTreeNode[T] | None
) -> bool:
    """Return ``True`` if the canonical shapes of both trees are equal.

    Examples:
        >>> N = BinaryTreeNode
        >>> a = N(1, N(2, N(4)), N(3))
        >>> are_quasi_isomorphic_canonical(a, N(9, N(8), N(7, None, N(6))))
        True
        >>> are_quasi_isomorphic_canonical(a, N(1, N(2, N(4)), N(3, N(5))))
        False
    """
    return canonical_shape(root1) == canonical_shape(root2)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
