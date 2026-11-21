"""Path with a given sum (Problem 21).

Problem
-------
Given a target sum, decide whether a path that starts at the root adds up to it.
By default the path may stop at any node; pass ``leaf_only=True`` to require it
to end at a leaf (the classic variant).

Solutions
---------
``has_path_sum``
    Subtract each node's value from the target and recurse into both children;
    stop when the remainder reaches 0. O(n) time, O(h) stack.
``has_path_sum_iterative``
    An explicit stack of ``(node, remaining)`` pairs. O(n) time, O(h) extra
    space on a balanced tree (up to O(n) on a degenerate one).
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "has_path_sum",
    "has_path_sum_iterative",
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


def has_path_sum(
    root: BinaryTreeNode[int] | None, target: int, *, leaf_only: bool = False
) -> bool:
    """Return ``True`` if a path starting at the root adds up to ``target``.

    The path may end at any node. With ``leaf_only=True`` it must end at a leaf.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> has_path_sum(tree, 7), has_path_sum(tree, 3), has_path_sum(tree, 5)
        (True, True, False)
        >>> has_path_sum(tree, 3, leaf_only=True), has_path_sum(tree, 4, leaf_only=True)
        (False, True)
        >>> has_path_sum(None, 0)
        False
    """
    if root is None:
        return False
    remaining = target - root.data
    is_leaf = root.left is None and root.right is None
    if remaining == 0 and (is_leaf or not leaf_only):
        return True
    return has_path_sum(root.left, remaining, leaf_only=leaf_only) or has_path_sum(
        root.right, remaining, leaf_only=leaf_only
    )


def has_path_sum_iterative(
    root: BinaryTreeNode[int] | None, target: int, *, leaf_only: bool = False
) -> bool:
    """Return ``True`` if a path starting at the root adds up to ``target``, without recursion.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> has_path_sum_iterative(tree, 7), has_path_sum_iterative(tree, 3)
        (True, True)
        >>> has_path_sum_iterative(tree, 3, leaf_only=True)
        False
        >>> has_path_sum_iterative(None, 0)
        False
    """
    if root is None:
        return False
    stack: list[tuple[BinaryTreeNode[int], int]] = [(root, target)]
    while stack:
        node, expected = stack.pop()
        remaining = expected - node.data
        is_leaf = node.left is None and node.right is None
        if remaining == 0 and (is_leaf or not leaf_only):
            return True
        if node.left is not None:
            stack.append((node.left, remaining))
        if node.right is not None:
            stack.append((node.right, remaining))
    return False


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
