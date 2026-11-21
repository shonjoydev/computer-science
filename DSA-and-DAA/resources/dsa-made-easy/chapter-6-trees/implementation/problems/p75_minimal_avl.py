"""Minimal AVL trees (Problems 75 and 78).

Problem
-------
* Problem 75: construct minimal AVL trees (fewest nodes) of height 0..5 and
  give the number of nodes of a minimal AVL tree of height 6.
* Problem 78: given a height ``h``, generate an AVL tree with the minimum number
  of nodes.

A single node has height 0.

Answer
------
A minimal AVL tree of height ``h`` has a minimal subtree of height ``h - 1`` on
one side and a minimal subtree of height ``h - 2`` on the other, so
``N(h) = 1 + N(h - 1) + N(h - 2)`` with ``N(0) = 1`` and ``N(1) = 2``. The sizes
for ``h = 0..6`` are 1, 2, 4, 7, 12, 20 and **33**.

Solutions
---------
``min_avl_nodes``
    Evaluates the recurrence iteratively. O(h) time.
``build_min_avl``
    Builds the tree recursively (height ``h - 1`` on the left, ``h - 2`` on the
    right), numbering nodes in InOrder so that it is a BST holding
    ``1 .. N(h)``. O(N(h)) time, O(h) stack.
``is_avl``
    Verifies balance of any tree (used by the examples).
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "build_min_avl",
    "height",
    "in_order_keys",
    "is_avl",
    "min_avl_nodes",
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


def height(root: BinaryTreeNode[T] | None) -> int:
    """Return the height in edges (a single node has height 0, an empty tree -1)."""
    if root is None:
        return -1
    return 1 + max(height(root.left), height(root.right))


def min_avl_nodes(h: int) -> int:
    """Return the number of nodes of a minimal AVL tree of height ``h``.

    Examples:
        >>> [min_avl_nodes(h) for h in range(7)]
        [1, 2, 4, 7, 12, 20, 33]
    """
    if h < 0:
        raise ValueError("height must be non-negative")
    previous, current = 1, 2  # N(0), N(1)
    if h == 0:
        return previous
    for _ in range(h - 1):
        previous, current = current, 1 + current + previous
    return current


def build_min_avl(h: int) -> BinaryTreeNode[int] | None:
    """Build a minimal AVL tree of height ``h`` holding the keys ``1..N(h)``.

    Examples:
        >>> tree = build_min_avl(3)
        >>> height(tree), len(in_order_keys(tree)), is_avl(tree)
        (3, 7, True)
        >>> in_order_keys(tree)
        [1, 2, 3, 4, 5, 6, 7]
        >>> build_min_avl(-1) is None
        True
    """
    counter = 0

    def build(level: int) -> BinaryTreeNode[int] | None:
        nonlocal counter
        if level < 0:
            return None
        left = build(level - 1)
        counter += 1
        node = BinaryTreeNode(counter, left)
        node.right = build(level - 2)
        return node

    return build(h)


def in_order_keys(root: BinaryTreeNode[int] | None) -> list[int]:
    """Return the keys of the tree in InOrder.

    Examples:
        >>> in_order_keys(None)
        []
    """
    if root is None:
        return []
    return in_order_keys(root.left) + [root.data] + in_order_keys(root.right)


def is_avl(root: BinaryTreeNode[int] | None) -> bool:
    """Return ``True`` if every node's subtree heights differ by at most 1.

    Examples:
        >>> all(is_avl(build_min_avl(h)) for h in range(8))
        True
        >>> is_avl(BinaryTreeNode(1, None, BinaryTreeNode(2, None, BinaryTreeNode(3))))
        False
    """
    if root is None:
        return True
    balanced_here = abs(height(root.left) - height(root.right)) <= 1
    return balanced_here and is_avl(root.left) and is_avl(root.right)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
