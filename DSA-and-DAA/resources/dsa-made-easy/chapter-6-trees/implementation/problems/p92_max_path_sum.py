"""Maximum path sum in a binary tree (Problem 92).

Problem
-------
Find the maximum sum of the values on a path that may start and end at any
node. A path moves along parent-child edges and never visits a node twice.

Solutions
---------
``max_path_sum``
    For every node compute the best *downward* path starting at it
    (``value + max(0, best_left, best_right)``, dropping negative branches).
    A path that bends at the node uses both branches:
    ``value + max(0, best_left) + max(0, best_right)``; the answer is the
    largest such value over all nodes. O(n) time, O(h) stack.
``max_path_sum_iterative``
    The same bottom-up computation over a reversed root-first order.
    O(n) time and space.

``ValueError`` is raised for an empty tree.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "max_path_sum",
    "max_path_sum_iterative",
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


def max_path_sum(root: BinaryTreeNode[int] | None) -> int:
    """Return the largest sum of any path in the tree.

    Raises:
        ValueError: If the tree is empty.

    Examples:
        >>> N = BinaryTreeNode
        >>> max_path_sum(N(1, N(2), N(3)))
        6
        >>> max_path_sum(N(-10, N(9), N(20, N(15), N(7))))
        42
        >>> max_path_sum(N(-3)), max_path_sum(N(-2, N(-1)))
        (-3, -1)
        >>> max_path_sum(None)
        Traceback (most recent call last):
            ...
        ValueError: an empty tree has no path
    """
    if root is None:
        raise ValueError("an empty tree has no path")
    best = root.data

    def downward(node: BinaryTreeNode[int] | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left = max(0, downward(node.left))
        right = max(0, downward(node.right))
        best = max(best, node.data + left + right)
        return node.data + max(left, right)

    downward(root)
    return best


def max_path_sum_iterative(root: BinaryTreeNode[int] | None) -> int:
    """Return the largest sum of any path, without recursion.

    Examples:
        >>> N = BinaryTreeNode
        >>> max_path_sum_iterative(N(-10, N(9), N(20, N(15), N(7))))
        42
        >>> max_path_sum_iterative(N(-2, N(-1)))
        -1
    """
    if root is None:
        raise ValueError("an empty tree has no path")
    order: list[BinaryTreeNode[int]] = []
    stack = [root]
    while stack:
        node = stack.pop()
        order.append(node)
        for child in (node.left, node.right):
            if child is not None:
                stack.append(child)
    gain: dict[BinaryTreeNode[int], int] = {}  # best downward path starting at the node
    best = root.data
    for node in reversed(order):
        left = max(0, gain[node.left]) if node.left is not None else 0
        right = max(0, gain[node.right]) if node.right is not None else 0
        best = max(best, node.data + left + right)
        gain[node] = node.data + max(left, right)
    return best


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
