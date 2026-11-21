"""Remove the half nodes of a binary tree (Problem 85).

Problem
-------
A *half node* has exactly one child. Remove all half nodes, replacing each by its
only child, and leave the leaves untouched. Return the new root.

Solutions
---------
``remove_half_nodes``
    PostOrder: process both subtrees first, so that when a node is examined its
    children are already cleaned. A node left with a single child is replaced
    by that child. O(n) time, O(h) stack.
``remove_half_nodes_iterative``
    The same bottom-up processing without recursion: record a root-first order,
    then walk it backwards (children before parents), remembering each node's
    replacement. O(n) time and space.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "remove_half_nodes",
    "remove_half_nodes_iterative",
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


def remove_half_nodes(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    """Remove every node with exactly one child (in place) and return the new root.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4)), N(3, None, N(5, N(6), N(7))))
        >>> to_tuple(remove_half_nodes(tree))
        (1, (4, None, None), (5, (6, None, None), (7, None, None)))
        >>> remove_half_nodes(None) is None
        True
    """
    if root is None:
        return None
    root.left = remove_half_nodes(root.left)
    root.right = remove_half_nodes(root.right)
    if root.left is None and root.right is not None:
        return root.right
    if root.right is None and root.left is not None:
        return root.left
    return root


def _collapse(node: BinaryTreeNode[T]) -> BinaryTreeNode[T]:
    """Return the node that replaces ``node`` once its children are already cleaned."""
    if node.left is None and node.right is not None:
        return node.right
    if node.right is None and node.left is not None:
        return node.left
    return node


def remove_half_nodes_iterative(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    """Remove every node with exactly one child without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4)), N(3, None, N(5, N(6), N(7))))
        >>> to_tuple(remove_half_nodes_iterative(tree))
        (1, (4, None, None), (5, (6, None, None), (7, None, None)))
        >>> to_tuple(remove_half_nodes_iterative(N(1, N(2, N(3)))))
        (3, None, None)
        >>> remove_half_nodes_iterative(None) is None
        True
    """
    order: list[BinaryTreeNode[T]] = []
    stack: list[BinaryTreeNode[T] | None] = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        order.append(node)
        stack.append(node.left)
        stack.append(node.right)
    # A missing child maps to None, so no special case is needed below.
    replacement: dict[BinaryTreeNode[T] | None, BinaryTreeNode[T] | None] = {None: None}
    for node in reversed(order):  # children are processed before their parent
        node.left = replacement[node.left]
        node.right = replacement[node.right]
        replacement[node] = _collapse(node)
    return replacement[root]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
