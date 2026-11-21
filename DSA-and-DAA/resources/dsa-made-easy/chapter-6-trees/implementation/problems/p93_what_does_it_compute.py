"""What does this tree algorithm compute? (Problem 93).

Problem
-------
Let ``T`` be a *proper* binary tree (every node has 0 or 2 children) with root
``r``. What does the following algorithm compute?

.. code-block:: text

    TreeTraversal(r):
        if r is a leaf: return 1
        a = TreeTraversal(left(r))
        b = TreeTraversal(right(r))
        return a + b

1. It always returns the value 1.
2. It computes the number of nodes in the tree.
3. It computes the depth of the nodes.
4. It computes the height of the tree.
5. It computes the number of leaves in the tree.

Answer
------
**5.** Every leaf contributes 1 and each internal node adds the totals of its two
subtrees, so the result is the number of leaves.

Caveat: the version that tests ``root is None`` as its base case (returning 1
for every missing child) behaves differently. It counts the ``None`` links of
the tree, which is ``n + 1`` for any tree with ``n`` nodes and ``2 * leaves``
for a proper tree. Both functions are included to show the difference.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "tree_traversal",
    "tree_traversal_none_base",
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


def tree_traversal(root: BinaryTreeNode[T]) -> int:
    """Return 1 for a leaf, else the sum over the two subtrees (the number of leaves).

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3))
        >>> tree_traversal(tree)
        3
        >>> tree_traversal(N(1))
        1
    """
    if root.left is None and root.right is None:
        return 1
    return tree_traversal(root.left) + tree_traversal(root.right)


def tree_traversal_none_base(root: BinaryTreeNode[T] | None) -> int:
    """Return 1 for a missing child, else the sum over the subtrees (``n + 1``).

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3))  # 5 nodes, 3 leaves
        >>> tree_traversal_none_base(tree)
        6
        >>> tree_traversal_none_base(None)
        1
    """
    if root is None:
        return 1
    return tree_traversal_none_base(root.left) + tree_traversal_none_base(root.right)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
