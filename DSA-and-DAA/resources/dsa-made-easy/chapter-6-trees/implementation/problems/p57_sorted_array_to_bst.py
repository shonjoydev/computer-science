"""Convert a sorted array to a balanced BST (Problem 57).

Problem
-------
Build a height-balanced binary search tree from a strictly ascending array.

Solution
--------
``sorted_array_to_bst``
    Divide and conquer: the middle element is the root, the left half becomes
    the left subtree and the right half the right subtree. The subtree heights
    differ by at most one. O(n) time, O(log n) stack. ``ValueError`` is raised
    when the array is not strictly ascending.
"""

from __future__ import annotations

from collections.abc import Sequence

__all__ = [
    "BinarySearchTreeNode",
    "sorted_array_to_bst",
]


class BinarySearchTreeNode:
    """A BST node holding an integer key."""

    __slots__ = ("data", "left", "right")

    def __init__(self, data: int) -> None:
        self.data = data
        self.left: BinarySearchTreeNode | None = None
        self.right: BinarySearchTreeNode | None = None


def _build(values: Sequence[int], left: int, right: int) -> BinarySearchTreeNode | None:
    """Build a balanced BST from ``values[left..right]`` (inclusive bounds)."""
    if left > right:
        return None
    middle = (left + right) // 2
    node = BinarySearchTreeNode(values[middle])
    node.left = _build(values, left, middle - 1)
    node.right = _build(values, middle + 1, right)
    return node


def sorted_array_to_bst(values: Sequence[int]) -> BinarySearchTreeNode | None:
    """Build a height-balanced BST from strictly ascending ``values``.

    Returns:
        The root, or ``None`` for an empty sequence.

    Raises:
        ValueError: If ``values`` is not in strictly ascending order.

    Examples:
        >>> root = sorted_array_to_bst([1, 2, 3, 4, 5, 6, 7])
        >>> root.data, root.left.data, root.right.data
        (4, 2, 6)
        >>> sorted_array_to_bst([]) is None
        True
    """
    if any(values[i] >= values[i + 1] for i in range(len(values) - 1)):
        raise ValueError("values must be in strictly ascending order")
    return _build(values, 0, len(values) - 1)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
