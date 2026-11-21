"""Insert an element into a binary tree (Problem 5).

Problem
-------
Insert a value into a binary tree that is not ordered. Any free position is
acceptable; the tree stays as compact as possible if the new node goes into the
first free position found in level order.

Solution
--------
``insert_in_binary_tree``
    Level order traversal: the first node with a missing child receives the new
    node. O(n) time, O(w) space. The updated root is returned, which is a new
    node when the tree was empty.
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "insert_in_binary_tree",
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


def insert_in_binary_tree(root: BinaryTreeNode[T] | None, data: T) -> BinaryTreeNode[T]:
    """Insert ``data`` at the first free position in level order.

    Returns:
        The root of the tree (a new node if the tree was empty).

    Examples:
        >>> tree = None
        >>> for value in (1, 2, 3, 4):
        ...     tree = insert_in_binary_tree(tree, value)
        >>> tree.left.left.data, tree.right.left is None
        (4, True)
    """
    new_node = BinaryTreeNode(data)
    if root is None:
        return new_node
    queue: deque[BinaryTreeNode[T]] = deque([root])
    while queue:
        node = queue.popleft()
        if node.left is None:
            node.left = new_node
            break
        queue.append(node.left)
        if node.right is None:
            node.right = new_node
            break
        queue.append(node.right)
    return root


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
