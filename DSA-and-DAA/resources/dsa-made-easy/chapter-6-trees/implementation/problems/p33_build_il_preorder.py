"""Build a tree from its I/L PreOrder string (Problem 33).

Problem
-------
Every node of a binary tree has either 0 or 2 children. Internal nodes are
labelled ``I`` and leaves ``L``. Given the PreOrder traversal as a string,
rebuild the tree. For ``ILILL`` the root ``I`` has the leaf ``L`` as its left
child and the internal node ``I(L, L)`` as its right child.

Solutions
---------
``build_il_tree``
    A leaf ends the current subtree immediately; an internal node is followed
    by exactly two subtrees (its left one, then its right one), so a single
    shared cursor over the string always knows where the next subtree starts.
    O(n) time, O(h) stack.
``build_il_tree_iterative``
    The same construction with an explicit stack of internal nodes that still
    need a child. O(n) time, O(h) space.

Both raise ``ValueError`` for a string that is not a valid PreOrder of such a
tree (unknown symbol, too short or too long).
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "build_il_tree",
    "build_il_tree_iterative",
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
    """Return the tree as nested ``(data, left, right)`` tuples (handy for printing and tests)."""
    if root is None:
        return None
    return (root.data, to_tuple(root.left), to_tuple(root.right))


def build_il_tree(preorder: str) -> BinaryTreeNode[str]:
    """Rebuild the tree described by an I/L PreOrder string.

    Examples:
        >>> to_tuple(build_il_tree("ILILL"))
        ('I', ('L', None, None), ('I', ('L', None, None), ('L', None, None)))
        >>> to_tuple(build_il_tree("L"))
        ('L', None, None)
        >>> build_il_tree("IL")
        Traceback (most recent call last):
            ...
        ValueError: preorder string ends before the tree is complete
        >>> build_il_tree("LL")
        Traceback (most recent call last):
            ...
        ValueError: unexpected symbols after the end of the tree
    """
    symbols = iter(preorder)

    def build() -> BinaryTreeNode[str]:
        symbol = next(symbols, None)
        if symbol is None:
            raise ValueError("preorder string ends before the tree is complete")
        if symbol not in "IL":
            raise ValueError(f"unknown symbol {symbol!r}")
        node = BinaryTreeNode(symbol)
        if symbol == "I":
            node.left = build()
            node.right = build()
        return node

    root = build()
    if next(symbols, None) is not None:
        raise ValueError("unexpected symbols after the end of the tree")
    return root


def _attach_to_pending_parent(
    node: BinaryTreeNode[str], pending: list[BinaryTreeNode[str]]
) -> None:
    """Hang ``node`` on the innermost internal node still missing a child."""
    parent = pending[-1]
    if parent.left is None:
        parent.left = node
    else:
        parent.right = node
        pending.pop()  # both children are set, so the parent is complete


def build_il_tree_iterative(preorder: str) -> BinaryTreeNode[str]:
    """Rebuild the tree without recursion.

    Examples:
        >>> to_tuple(build_il_tree_iterative("ILILL")) == to_tuple(build_il_tree("ILILL"))
        True
        >>> build_il_tree_iterative("ILI")
        Traceback (most recent call last):
            ...
        ValueError: preorder string ends before the tree is complete
    """
    root: BinaryTreeNode[str] | None = None
    pending: list[BinaryTreeNode[str]] = []  # internal nodes waiting for a child
    for symbol in preorder:
        if symbol not in "IL":
            raise ValueError(f"unknown symbol {symbol!r}")
        if root is not None and not pending:
            raise ValueError("unexpected symbols after the end of the tree")
        node = BinaryTreeNode(symbol)
        if root is None:
            root = node
        else:
            _attach_to_pending_parent(node, pending)
        if symbol == "I":
            pending.append(node)
    if root is None or pending:
        raise ValueError("preorder string ends before the tree is complete")
    return root


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
