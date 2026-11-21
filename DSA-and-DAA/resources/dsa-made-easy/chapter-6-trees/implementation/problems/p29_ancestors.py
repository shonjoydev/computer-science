"""Ancestors of a node in a binary tree (Problem 29).

Problem
-------
Return all ancestors of the node holding a given value, from the root down to
its parent. In the full tree with keys 1..7 the ancestors of 7 are ``1, 3``
(the root-to-node path is ``1, 3, 7``).

Solutions
---------
``ancestors``
    Search for the value; on the way back from the recursion every node on the
    path to it is an ancestor. O(n) time, O(h) stack.
``ancestors_iterative``
    An iterative PostOrder walk. At the moment the target is met, the explicit
    stack holds exactly its ancestors. O(n) time, O(h) space.

Both return ``None`` when the value is not in the tree and an empty list for
the root.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "ancestors",
    "ancestors_iterative",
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


def ancestors(root: BinaryTreeNode[T] | None, data: T) -> list[T] | None:
    """Return the ancestors of ``data`` from the root down, or ``None`` if absent.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> ancestors(tree, 7)
        [1, 3]
        >>> ancestors(tree, 1), ancestors(tree, 9), ancestors(None, 1)
        ([], None, None)
    """

    def find(node: BinaryTreeNode[T] | None) -> list[T] | None:
        if node is None:
            return None
        if node.data == data:
            return []
        for child in (node.left, node.right):
            found = find(child)
            if found is not None:
                return [node.data, *found]
        return None

    return find(root)


def ancestors_iterative(root: BinaryTreeNode[T] | None, data: T) -> list[T] | None:
    """Return the ancestors of ``data`` from the root down, without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> ancestors_iterative(tree, 5), ancestors_iterative(tree, 7)
        ([1, 2], [1, 3])
        >>> ancestors_iterative(tree, 1), ancestors_iterative(tree, 9)
        ([], None)
    """
    stack: list[BinaryTreeNode[T]] = []
    last_visited: BinaryTreeNode[T] | None = None
    node = root
    while stack or node is not None:
        while node is not None:
            if node.data == data:
                return [item.data for item in stack]
            stack.append(node)
            node = node.left
        top = stack[-1]
        if top.right is not None and top.right is not last_visited:
            node = top.right
        else:
            last_visited = stack.pop()
    return None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
