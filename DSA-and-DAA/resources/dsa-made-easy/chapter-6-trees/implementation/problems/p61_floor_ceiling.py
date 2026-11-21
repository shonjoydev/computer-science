"""Floor and ceiling in a BST (Problem 61).

Problem
-------
The *floor* of a key is the largest key in the BST that is less than or equal to
it; the *ceiling* is the smallest key that is greater than or equal to it.
Either may not exist. For the keys ``{1, 2, 8, 10, 12, 19}``::

    x = 0  -> floor None, ceiling 1      x = 5  -> floor 2,  ceiling 8
    x = 1  -> floor 1,    ceiling 1      x = 20 -> floor 19, ceiling None

Solutions
---------
``floor`` / ``ceiling``
    Walk down once. For the floor: when the node's key equals ``x`` it is the
    answer; when it is larger, go left; when it is smaller, remember it as the
    best candidate so far and go right. The ceiling is symmetric. O(h) time,
    O(1) space.
``floor_inorder``
    The InOrder traversal yields sorted keys, so the floor is the last key not
    exceeding ``x``. Simple, but O(n) time and O(h) stack.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "ceiling",
    "floor",
    "floor_inorder",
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


def floor(root: BinaryTreeNode[int] | None, x: int) -> int | None:
    """Return the largest key ``<= x``, or ``None`` if there is none.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(8, N(2, N(1)), N(12, N(10), N(19)))
        >>> [floor(tree, x) for x in (0, 1, 5, 20)]
        [None, 1, 2, 19]
    """
    best: int | None = None
    node = root
    while node is not None:
        if node.data == x:
            return x
        if node.data < x:
            best = node.data
            node = node.right
        else:
            node = node.left
    return best


def ceiling(root: BinaryTreeNode[int] | None, x: int) -> int | None:
    """Return the smallest key ``>= x``, or ``None`` if there is none.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(8, N(2, N(1)), N(12, N(10), N(19)))
        >>> [ceiling(tree, x) for x in (0, 1, 5, 20)]
        [1, 1, 8, None]
    """
    best: int | None = None
    node = root
    while node is not None:
        if node.data == x:
            return x
        if node.data > x:
            best = node.data
            node = node.left
        else:
            node = node.right
    return best


def floor_inorder(root: BinaryTreeNode[int] | None, x: int) -> int | None:
    """Return the floor using an iterative InOrder traversal that stops early.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(8, N(2, N(1)), N(12, N(10), N(19)))
        >>> [floor_inorder(tree, x) for x in (0, 1, 5, 20)]
        [None, 1, 2, 19]
    """
    previous: int | None = None
    stack: list[BinaryTreeNode[int]] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if node.data > x:
            return previous
        previous = node.data
        node = node.right
    return previous


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
