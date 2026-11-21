"""Build a full k-ary tree from its PreOrder string (Problem 44).

Problem
-------
In a full k-ary tree every node has either 0 or ``k`` children. Given the
PreOrder traversal as a string of ``I`` (internal node) and ``L`` (leaf)
symbols, rebuild the tree. A PreOrder sequence of plain values would not
determine the shape, so the leaf/internal marker is part of the input; with
``k = 2`` this is Problem 33.

Solutions
---------
``build_full_kary_tree``
    A leaf ends its subtree; an internal node is followed by exactly ``k``
    subtrees, so one shared cursor finds where each subtree starts. O(n) time,
    O(h) stack.
``build_full_kary_tree_iterative``
    The same construction with an explicit stack of internal nodes that still
    need children. O(n) time, O(h) space.
``to_preorder``
    Serialises a tree back to its PreOrder string (used to verify the result).

Both builders raise ``ValueError`` for a string that is not a valid PreOrder
of a full k-ary tree.

Note: in a *complete* k-ary tree stored in an array, the children of the node
at index ``i`` live at indices ``k*i + 1 .. k*i + k``; that indexing belongs to
the array (heap) layout and is not used here.
"""

from __future__ import annotations

from dataclasses import dataclass, field

__all__ = [
    "KaryNode",
    "build_full_kary_tree",
    "build_full_kary_tree_iterative",
    "to_preorder",
]


@dataclass(eq=False, slots=True)
class KaryNode:
    """A k-ary tree node: ``data`` is ``"I"`` or ``"L"``; ``children`` holds 0 or k nodes."""

    data: str
    children: list[KaryNode] = field(default_factory=list)


def to_preorder(root: KaryNode | None) -> str:
    """Return the PreOrder string of a tree.

    Examples:
        >>> to_preorder(KaryNode("I", [KaryNode("L"), KaryNode("L"), KaryNode("L")]))
        'ILLL'
        >>> to_preorder(None)
        ''
    """
    if root is None:
        return ""
    return root.data + "".join(to_preorder(child) for child in root.children)


def build_full_kary_tree(preorder: str, k: int) -> KaryNode:
    """Rebuild the full k-ary tree described by an I/L PreOrder string.

    Examples:
        >>> tree = build_full_kary_tree("IILLLLL", 3)
        >>> [len(child.children) for child in tree.children]
        [3, 0, 0]
        >>> to_preorder(tree)
        'IILLLLL'
        >>> build_full_kary_tree("IL", 3)
        Traceback (most recent call last):
            ...
        ValueError: preorder string ends before the tree is complete
        >>> build_full_kary_tree("LL", 3)
        Traceback (most recent call last):
            ...
        ValueError: unexpected symbols after the end of the tree
    """
    if k < 1:
        raise ValueError("k must be at least 1")
    symbols = iter(preorder)

    def build() -> KaryNode:
        symbol = next(symbols, None)
        if symbol is None:
            raise ValueError("preorder string ends before the tree is complete")
        if symbol not in "IL":
            raise ValueError(f"unknown symbol {symbol!r}")
        node = KaryNode(symbol)
        if symbol == "I":
            node.children = [build() for _ in range(k)]
        return node

    root = build()
    if next(symbols, None) is not None:
        raise ValueError("unexpected symbols after the end of the tree")
    return root


def _attach_to_pending_parent(node: KaryNode, k: int, pending: list[KaryNode]) -> None:
    """Append ``node`` to the innermost internal node that still misses children."""
    parent = pending[-1]
    parent.children.append(node)
    if len(parent.children) == k:
        pending.pop()  # the parent now has all k children


def build_full_kary_tree_iterative(preorder: str, k: int) -> KaryNode:
    """Rebuild the full k-ary tree without recursion.

    Examples:
        >>> to_preorder(build_full_kary_tree_iterative("IILLLLL", 3))
        'IILLLLL'
        >>> build_full_kary_tree_iterative("IILLL", 3)
        Traceback (most recent call last):
            ...
        ValueError: preorder string ends before the tree is complete
    """
    if k < 1:
        raise ValueError("k must be at least 1")
    root: KaryNode | None = None
    pending: list[KaryNode] = []  # internal nodes that still miss children
    for symbol in preorder:
        if symbol not in "IL":
            raise ValueError(f"unknown symbol {symbol!r}")
        if root is not None and not pending:
            raise ValueError("unexpected symbols after the end of the tree")
        node = KaryNode(symbol)
        if root is None:
            root = node
        else:
            _attach_to_pending_parent(node, k, pending)
        if symbol == "I":
            pending.append(node)
    if root is None or pending:
        raise ValueError("preorder string ends before the tree is complete")
    return root


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
