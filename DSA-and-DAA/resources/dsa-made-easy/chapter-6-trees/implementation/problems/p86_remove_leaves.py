"""Remove the leaves of a binary tree (Problem 86).

Problem
-------
Remove every leaf of a binary tree (once; nodes that become leaves stay) and
return the new root. A tree consisting of one node becomes empty.

Solutions
---------
``remove_leaves``
    A leaf is replaced by ``None``; every other node keeps itself and
    reassigns its children to the results of the recursive calls.
    O(n) time, O(h) stack.
``remove_leaves_iterative``
    A queue-based walk that, for each node, cuts off its leaf children and
    queues the rest. O(n) time, O(w) space.
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "remove_leaves",
    "remove_leaves_iterative",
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


def remove_leaves(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    """Remove all leaves (in place) and return the new root.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, None, N(6)))
        >>> to_tuple(remove_leaves(tree))
        (1, (2, None, None), (3, None, None))
        >>> remove_leaves(N(1)) is None, remove_leaves(None) is None
        (True, True)
    """
    if root is None or (root.left is None and root.right is None):
        return None
    root.left = remove_leaves(root.left)
    root.right = remove_leaves(root.right)
    return root


def remove_leaves_iterative(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    """Remove all leaves without recursion and return the new root.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, None, N(6)))
        >>> to_tuple(remove_leaves_iterative(tree))
        (1, (2, None, None), (3, None, None))
        >>> remove_leaves_iterative(N(1)) is None
        True
    """
    if root is None or (root.left is None and root.right is None):
        return None
    queue: deque[BinaryTreeNode[T]] = deque([root])
    while queue:
        node = queue.popleft()
        for side in ("left", "right"):
            child = getattr(node, side)
            if child is None:
                continue
            if child.left is None and child.right is None:
                setattr(node, side, None)
            else:
                queue.append(child)
    return root


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
