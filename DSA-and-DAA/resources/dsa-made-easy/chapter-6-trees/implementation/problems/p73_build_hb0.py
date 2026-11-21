"""Generate an HB(0) tree of a given height (Problems 73 and 74).

Problem
-------
HB(0) is the full balanced binary search tree: the subtree heights of every node
are equal, so it is a perfect binary tree. Given a height ``h`` (a single node
has height 0), build it. It has ``2**(h + 1) - 1`` nodes, numbered ``1`` to
``2**(h + 1) - 1`` so that it is a valid BST.

Solutions
---------
``build_hb0`` (Problem 73)
    Recurse on the height and number the nodes with a counter that is
    incremented between the left and the right subtree (InOrder numbering).
    O(n) time, O(h) stack.
``build_hb0_range`` (Problem 74)
    Recurse on a key *range* instead, as in merge sort: the middle key of
    ``[low, high]`` is the root and the halves are the subtrees. No counter is
    needed. The initial call covers ``1 .. (1 << (h + 1)) - 1``. O(n) time,
    O(h) stack.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "build_hb0",
    "build_hb0_range",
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
    """Return the tree as nested ``(data, left, right)`` tuples."""
    if root is None:
        return None
    return (root.data, to_tuple(root.left), to_tuple(root.right))


def build_hb0(height: int) -> BinaryTreeNode[int] | None:
    """Build the perfect BST of the given height, numbering nodes with a counter.

    Examples:
        >>> to_tuple(build_hb0(1))
        (2, (1, None, None), (3, None, None))
        >>> to_tuple(build_hb0(0))
        (1, None, None)
        >>> build_hb0(-1) is None
        True
    """
    counter = 0

    def build(h: int) -> BinaryTreeNode[int] | None:
        nonlocal counter
        if h < 0:
            return None
        left = build(h - 1)
        counter += 1
        return BinaryTreeNode(counter, left, build(h - 1))

    return build(height)


def build_hb0_range(height: int) -> BinaryTreeNode[int] | None:
    """Build the same tree by recursing on the key range (merge-sort style).

    Examples:
        >>> to_tuple(build_hb0_range(2)) == to_tuple(build_hb0(2))
        True
        >>> to_tuple(build_hb0_range(2))[0]
        4
    """

    def build(low: int, high: int) -> BinaryTreeNode[int] | None:
        if low > high:
            return None
        middle = (low + high) // 2
        return BinaryTreeNode(middle, build(low, middle - 1), build(middle + 1, high))

    return build(1, (1 << (height + 1)) - 1) if height >= 0 else None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
