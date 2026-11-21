"""Root-to-leaf paths (Problem 20).

Problem
-------
Produce every path from the root of a binary tree to a leaf, left to right.

Solutions
---------
``root_to_leaf_paths``
    Keep the current path in a list: append on the way down, pop on the way
    back, and yield a copy at every leaf. O(n * h) time (each path is copied),
    O(h) stack.
``root_to_leaf_paths_iterative``
    An explicit stack of ``(node, path_so_far)`` pairs; the right child is
    pushed first so the left one is processed first. O(n * h) time and space.
``print_root_to_leaf_paths``
    Prints each path as space-separated values.
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "print_root_to_leaf_paths",
    "root_to_leaf_paths",
    "root_to_leaf_paths_iterative",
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


def root_to_leaf_paths(root: BinaryTreeNode[T] | None) -> Iterator[list[T]]:
    """Yield every root-to-leaf path (as a list of values), left to right.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(root_to_leaf_paths(tree))
        [[1, 2, 4], [1, 3]]
        >>> list(root_to_leaf_paths(BinaryTreeNode(1)))
        [[1]]
        >>> list(root_to_leaf_paths(None))
        []
    """
    path: list[T] = []

    def walk(node: BinaryTreeNode[T]) -> Iterator[list[T]]:
        path.append(node.data)
        if node.left is None and node.right is None:
            yield list(path)
        else:
            if node.left is not None:
                yield from walk(node.left)
            if node.right is not None:
                yield from walk(node.right)
        path.pop()

    if root is not None:
        yield from walk(root)


def root_to_leaf_paths_iterative(root: BinaryTreeNode[T] | None) -> Iterator[list[T]]:
    """Yield every root-to-leaf path without recursion, left to right.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(root_to_leaf_paths_iterative(tree))
        [[1, 2, 4], [1, 3]]
        >>> list(root_to_leaf_paths_iterative(None))
        []
    """
    if root is None:
        return
    stack: list[tuple[BinaryTreeNode[T], list[T]]] = [(root, [root.data])]
    while stack:
        node, path = stack.pop()
        if node.left is None and node.right is None:
            yield path
            continue
        # Push right first so the left subtree is processed first.
        if node.right is not None:
            stack.append((node.right, [*path, node.right.data]))
        if node.left is not None:
            stack.append((node.left, [*path, node.left.data]))


def print_root_to_leaf_paths(root: BinaryTreeNode[T] | None) -> None:
    """Print every root-to-leaf path on its own line, e.g. ``1 -> 2 -> 4``.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> print_root_to_leaf_paths(tree)
        1 -> 2 -> 4
        1 -> 3
    """
    for path in root_to_leaf_paths(root):
        print(" -> ".join(map(str, path)))


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
