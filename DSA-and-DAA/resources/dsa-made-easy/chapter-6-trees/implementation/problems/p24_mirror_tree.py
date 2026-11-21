"""Mirror of a binary tree (Problem 24).

Problem
-------
Convert a binary tree into its mirror image, in which the left and right
children of every node are interchanged.

Solutions
---------
``mirror``
    Recursively mirror both subtrees, then swap the node's two child
    references. The tree is modified in place. O(n) time, O(h) stack.
``mirror_iterative``
    Swaps the children of each node popped from an explicit stack. O(n) time,
    O(h) extra space on a balanced tree.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "mirror",
    "mirror_iterative",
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


def mirror(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    """Mirror the tree in place and return its root.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2), BinaryTreeNode(3))
        >>> mirrored = mirror(tree)
        >>> mirrored.left.data, mirrored.right.data
        (3, 2)
        >>> mirror(None) is None
        True
    """
    if root is not None:
        mirror(root.left)
        mirror(root.right)
        root.left, root.right = root.right, root.left
    return root


def mirror_iterative(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    """Mirror the tree in place without recursion and return its root.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4)), N(3))
        >>> mirrored = mirror_iterative(tree)
        >>> mirrored.left.data, mirrored.right.data, mirrored.right.right.data
        (3, 2, 4)
        >>> mirror_iterative(None) is None
        True
    """
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        node.left, node.right = node.right, node.left
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return root


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
