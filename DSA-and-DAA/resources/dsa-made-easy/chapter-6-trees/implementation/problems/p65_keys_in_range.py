"""Print the keys of a BST in a range (Problems 65, 66, 67 and 68).

Problem
-------
Given a BST and two numbers ``k1 <= k2``, produce all keys ``k`` with
``k1 <= k <= k2``. (Problem 68, trimming a BST to a range, is a different task
and is solved in Problem 87.)

Solutions
---------
``keys_in_range`` (Problem 65)
    InOrder traversal that skips subtrees which cannot contain a key of the
    range: the left subtree is visited only if ``k1 < node.key`` and the right
    one only if ``node.key < k2``. Output is sorted. O(h + r) time for ``r``
    reported keys, O(h) stack.
``keys_in_range_level_order`` (Problem 66)
    Level order traversal that enqueues a child only when its subtree may
    intersect the range and collects keys that lie inside. The result is in
    level order, not sorted. O(n) worst case, O(w) space.
``keys_in_range_successor`` (Problem 67)
    Locate ``k1`` with a normal search (recording the path), then repeatedly
    take the InOrder successor until a key exceeds ``k2``. Sorted output,
    O(h + r) time, O(h) space.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "keys_in_range",
    "keys_in_range_level_order",
    "keys_in_range_successor",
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


def keys_in_range(root: BinaryTreeNode[int] | None, k1: int, k2: int) -> Iterator[int]:
    """Yield, in sorted order, the keys ``k`` with ``k1 <= k <= k2``.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(10, N(5, N(2), N(8)), N(15, N(12), N(20)))
        >>> list(keys_in_range(tree, 6, 15))
        [8, 10, 12, 15]
        >>> list(keys_in_range(tree, 21, 30)), list(keys_in_range(None, 1, 2))
        ([], [])
    """
    if root is None:
        return
    if k1 < root.data:
        yield from keys_in_range(root.left, k1, k2)
    if k1 <= root.data <= k2:
        yield root.data
    if root.data < k2:
        yield from keys_in_range(root.right, k1, k2)


def keys_in_range_level_order(root: BinaryTreeNode[int] | None, k1: int, k2: int) -> list[int]:
    """Return the keys of the range in level order (not sorted).

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(10, N(5, N(2), N(8)), N(15, N(12), N(20)))
        >>> keys_in_range_level_order(tree, 6, 15)
        [10, 15, 8, 12]
    """
    found: list[int] = []
    queue: deque[BinaryTreeNode[int]] = deque([root] if root is not None else [])
    while queue:
        node = queue.popleft()
        if k1 <= node.data <= k2:
            found.append(node.data)
        if node.left is not None and k1 < node.data:
            queue.append(node.left)
        if node.right is not None and node.data < k2:
            queue.append(node.right)
    return found


def keys_in_range_successor(root: BinaryTreeNode[int] | None, k1: int, k2: int) -> Iterator[int]:
    """Yield the keys of the range, starting at ``k1`` and following InOrder successors.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(10, N(5, N(2), N(8)), N(15, N(12), N(20)))
        >>> list(keys_in_range_successor(tree, 6, 15))
        [8, 10, 12, 15]
        >>> list(keys_in_range_successor(tree, 1, 100))
        [2, 5, 8, 10, 12, 15, 20]
    """
    stack: list[BinaryTreeNode[int]] = []  # nodes still to be visited after the current subtree
    node = root
    while node is not None:  # find the first key >= k1
        if node.data >= k1:
            stack.append(node)
            node = node.left
        else:
            node = node.right
    while stack:
        node = stack.pop()
        if node.data > k2:
            return
        yield node.data
        node = node.right
        while node is not None:
            stack.append(node)
            node = node.left


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
