"""Lowest common ancestor in a binary tree (Problem 26).

Problem
-------
The lowest common ancestor (LCA) of nodes ``a`` and ``b`` is the deepest node
that has both of them as descendants (a node counts as its own descendant).
Nodes are compared by identity. ``None`` is returned unless both nodes belong to
the tree.

Solution
--------
``lca_binary_tree``
    A single post-order pass finds a *candidate*: the first node that is ``a``
    or ``b``, or the node whose two subtrees each contain one target. When the
    candidate is itself a target, the other target must still be confirmed to
    lie below it, which is one extra O(n) search. O(n) time, O(h) stack.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "lca_binary_tree",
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


def _find_candidate(
    root: BinaryTreeNode | None, a: BinaryTreeNode, b: BinaryTreeNode
) -> BinaryTreeNode | None:
    """Return the LCA assuming both targets are present, else a node of a target."""
    if root is None:
        return None
    if root is a or root is b:
        return root
    left = _find_candidate(root.left, a, b)
    right = _find_candidate(root.right, a, b)
    if left is not None and right is not None:
        return root
    return left if left is not None else right


def _subtree_contains(root: BinaryTreeNode, target: BinaryTreeNode) -> bool:
    stack = [root]
    while stack:
        node = stack.pop()
        if node is target:
            return True
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return False


def lca_binary_tree(
    root: BinaryTreeNode | None, a: BinaryTreeNode, b: BinaryTreeNode
) -> BinaryTreeNode | None:
    """Return the lowest common ancestor of nodes ``a`` and ``b``.

    Returns:
        The LCA node, or ``None`` if either node is not in the tree.

    Examples:
        >>> a, b = BinaryTreeNode(4), BinaryTreeNode(5)
        >>> left = BinaryTreeNode(2, a, b)
        >>> tree = BinaryTreeNode(1, left, BinaryTreeNode(3))
        >>> lca_binary_tree(tree, a, b) is left
        True
        >>> lca_binary_tree(tree, a, left) is left
        True
        >>> lca_binary_tree(tree, a, BinaryTreeNode(9)) is None
        True
    """
    candidate = _find_candidate(root, a, b)
    if candidate is None:
        return None
    if candidate is a:  # a was found first: b must lie below it
        return candidate if _subtree_contains(a, b) else None
    if candidate is b:
        return candidate if _subtree_contains(b, a) else None
    return candidate


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
