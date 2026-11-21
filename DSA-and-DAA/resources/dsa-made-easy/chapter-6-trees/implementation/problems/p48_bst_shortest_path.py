"""Shortest path between two nodes of a BST (Problem 48).

Problem
-------
Return the shortest path between the nodes holding two given keys of a BST,
as the list of keys from the first node to the second. The number of edges is
``len(path) - 1``.

Solution
--------
``shortest_path``
    In a tree the only simple path between two nodes goes up to their lowest
    common ancestor and then down. In a BST the LCA is found by walking down
    until the two keys split, and each half of the path is a plain BST search
    from the LCA. O(h) time and space.

``ValueError`` is raised when a key is missing.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "shortest_path",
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


def _path_down(start: BinaryTreeNode[int], key: int) -> list[int]:
    """Return the keys on the search path from ``start`` to ``key`` (inclusive)."""
    path: list[int] = []
    node: BinaryTreeNode[int] | None = start
    while node is not None:
        path.append(node.data)
        if key == node.data:
            return path
        node = node.left if key < node.data else node.right
    raise ValueError(f"key {key} is not in the tree")


def shortest_path(root: BinaryTreeNode[int] | None, a: int, b: int) -> list[int]:
    """Return the keys on the shortest path from key ``a`` to key ``b``.

    Raises:
        ValueError: If either key is not in the tree.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(8, N(3, N(1), N(6, N(4), N(7))), N(10, None, N(14, N(13))))
        >>> shortest_path(tree, 4, 14)
        [4, 6, 3, 8, 10, 14]
        >>> shortest_path(tree, 6, 6), shortest_path(tree, 3, 7)
        ([6], [3, 6, 7])
        >>> shortest_path(tree, 1, 99)
        Traceback (most recent call last):
            ...
        ValueError: key 99 is not in the tree
    """
    node = root
    while node is not None and not (a <= node.data <= b or b <= node.data <= a):
        node = node.left if max(a, b) < node.data else node.right
    if node is None:
        raise ValueError("a key is not in the tree")
    up = _path_down(node, a)
    down = _path_down(node, b)
    return up[::-1] + down[1:]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
