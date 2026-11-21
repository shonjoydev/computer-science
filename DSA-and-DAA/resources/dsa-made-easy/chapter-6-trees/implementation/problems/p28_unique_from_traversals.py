"""Can two traversals identify a binary tree uniquely? (Problem 28).

Problem
-------
Given two traversal sequences (of a tree with distinct values), is the tree
determined uniquely?

Answer
------
Yes when one of the two sequences is the InOrder traversal, because the InOrder
position of the root separates the left subtree from the right subtree. The
pairs that work are InOrder + PreOrder, InOrder + PostOrder and
InOrder + Level order. Any pair *without* InOrder is ambiguous: a root with a
single child has the same PreOrder, PostOrder and Level order whether that
child is a left or a right child.

Solutions
---------
``build_from_in_pre``, ``build_from_in_post``, ``build_from_in_level``
    Reconstruct the tree from the three valid pairs. The first two are O(n)
    with a value-to-index dictionary; the Level order version filters the level
    sequence at every split and is O(n * h).
``traversals``
    Returns all four traversals of a tree; the doctest shows two different
    trees with identical PreOrder, PostOrder and Level order sequences.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "build_from_in_level",
    "build_from_in_post",
    "build_from_in_pre",
    "to_tuple",
    "traversals",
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


def _check(inorder: Sequence[T], other: Sequence[T]) -> None:
    same_length = len(inorder) == len(other)
    if not same_length or len(set(inorder)) != len(inorder) or set(inorder) != set(other):
        raise ValueError("the sequences are not traversals of the same tree")


def build_from_in_pre(inorder: Sequence[T], preorder: Sequence[T]) -> BinaryTreeNode[T] | None:
    """Rebuild a tree from its InOrder and PreOrder traversals.

    Examples:
        >>> to_tuple(build_from_in_pre("BA", "AB"))
        ('A', ('B', None, None), None)
    """
    _check(inorder, preorder)
    position = {value: index for index, value in enumerate(inorder)}
    roots = iter(preorder)

    def build(low: int, high: int) -> BinaryTreeNode[T] | None:
        if low > high:
            return None
        node = BinaryTreeNode(next(roots))
        split = position[node.data]
        node.left = build(low, split - 1)
        node.right = build(split + 1, high)
        return node

    return build(0, len(inorder) - 1)


def build_from_in_post(inorder: Sequence[T], postorder: Sequence[T]) -> BinaryTreeNode[T] | None:
    """Rebuild a tree from its InOrder and PostOrder traversals.

    The PostOrder sequence is consumed from the end (root, right subtree, left
    subtree), so the right subtree is built first.

    Examples:
        >>> to_tuple(build_from_in_post("BA", "BA"))
        ('A', ('B', None, None), None)
        >>> to_tuple(build_from_in_post("DBEAFC", "DEBFCA"))
        ('A', ('B', ('D', None, None), ('E', None, None)), ('C', ('F', None, None), None))
    """
    _check(inorder, postorder)
    position = {value: index for index, value in enumerate(inorder)}
    roots = iter(reversed(postorder))

    def build(low: int, high: int) -> BinaryTreeNode[T] | None:
        if low > high:
            return None
        node = BinaryTreeNode(next(roots))
        split = position[node.data]
        node.right = build(split + 1, high)
        node.left = build(low, split - 1)
        return node

    return build(0, len(inorder) - 1)


def build_from_in_level(
    inorder: Sequence[T], level_order: Sequence[T]
) -> BinaryTreeNode[T] | None:
    """Rebuild a tree from its InOrder and Level order traversals.

    Examples:
        >>> to_tuple(build_from_in_level("DBEAFC", "ABCDEF"))
        ('A', ('B', ('D', None, None), ('E', None, None)), ('C', ('F', None, None), None))
    """
    _check(inorder, level_order)

    def build(inorder_part: Sequence[T], level_part: list[T]) -> BinaryTreeNode[T] | None:
        if not level_part:
            return None
        node = BinaryTreeNode(level_part[0])
        split = inorder_part.index(node.data)
        left_values = set(inorder_part[:split])
        rest = level_part[1:]
        node.left = build(inorder_part[:split], [v for v in rest if v in left_values])
        node.right = build(inorder_part[split + 1 :], [v for v in rest if v not in left_values])
        return node

    return build(list(inorder), list(level_order))


def traversals(root: BinaryTreeNode[T] | None) -> dict[str, list[T]]:
    """Return the ``pre``, ``in``, ``post`` and ``level`` traversals of a tree.

    The two trees below differ (B is a left child in one, a right child in the
    other) yet share three of the four sequences; only InOrder tells them apart.

    Examples:
        >>> left_child = BinaryTreeNode("A", BinaryTreeNode("B"))
        >>> right_child = BinaryTreeNode("A", None, BinaryTreeNode("B"))
        >>> a, b = traversals(left_child), traversals(right_child)
        >>> a["pre"] == b["pre"] and a["post"] == b["post"] and a["level"] == b["level"]
        True
        >>> a["in"], b["in"]
        (['B', 'A'], ['A', 'B'])
    """
    pre: list[T] = []
    inorder: list[T] = []
    post: list[T] = []

    def walk(node: BinaryTreeNode[T] | None) -> None:
        if node is None:
            return
        pre.append(node.data)
        walk(node.left)
        inorder.append(node.data)
        walk(node.right)
        post.append(node.data)

    walk(root)
    level: list[T] = []
    layer = [root] if root is not None else []
    while layer:
        level.extend(node.data for node in layer)
        layer = [c for node in layer for c in (node.left, node.right) if c is not None]
    return {"pre": pre, "in": inorder, "post": post, "level": level}


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
