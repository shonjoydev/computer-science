"""Closest value to a key in a BST (Problems 82 and 83).

Problem
-------
Return the key of a BST that is closest to a given number. When two keys are
equally close the smaller one is returned. An empty tree gives ``None``.

Solutions
---------
``closest_value_level_order`` (Problem 82)
    Level order traversal that keeps the best difference seen so far.
    O(n) time, O(w) space.
``closest_value_recursive`` (Problem 83)
    If the root is the key it is the answer. Otherwise recurse into the side
    where the key would be, and return whichever of the root and the recursive
    answer is nearer. O(h) time (O(log n) on average, O(n) when skewed), O(h)
    stack.
``closest_value``
    The same descent written as a loop, O(h) time and O(1) space.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass

__all__ = [
    "BSTNode",
    "closest_value",
    "closest_value_level_order",
    "closest_value_recursive",
]


@dataclass(eq=False, slots=True)
class BSTNode:
    """A BST node holding an integer key."""

    data: int
    left: BSTNode | None = None
    right: BSTNode | None = None


def _nearer(target: int, a: int, b: int) -> int:
    """Return whichever of ``a`` and ``b`` is closer to ``target`` (the smaller on a tie)."""
    return min(a, b, key=lambda value: (abs(value - target), value))


def closest_value_level_order(root: BSTNode | None, target: int) -> int | None:
    """Return the key closest to ``target`` by scanning every node in level order.

    Examples:
        >>> tree = BSTNode(10, BSTNode(5, BSTNode(2), BSTNode(8)), BSTNode(15, None, BSTNode(20)))
        >>> [closest_value_level_order(tree, t) for t in (0, 6, 9, 12, 13, 99)]
        [2, 5, 8, 10, 15, 20]
        >>> closest_value_level_order(None, 3)
    """
    if root is None:
        return None
    best = root.data
    queue: deque[BSTNode] = deque([root])
    while queue:
        node = queue.popleft()
        best = _nearer(target, best, node.data)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return best


def closest_value_recursive(root: BSTNode | None, target: int) -> int | None:
    """Return the key closest to ``target`` by descending one side at each node.

    Examples:
        >>> tree = BSTNode(10, BSTNode(5, BSTNode(2), BSTNode(8)), BSTNode(15, None, BSTNode(20)))
        >>> [closest_value_recursive(tree, t) for t in (0, 6, 9, 12, 13, 99)]
        [2, 5, 8, 10, 15, 20]
        >>> closest_value_recursive(None, 3)
    """
    if root is None:
        return None
    if root.data == target:
        return root.data
    child = root.left if target < root.data else root.right
    candidate = closest_value_recursive(child, target)
    return root.data if candidate is None else _nearer(target, root.data, candidate)


def closest_value(root: BSTNode | None, target: int) -> int | None:
    """Return the key closest to ``target`` with a single downward loop.

    Examples:
        >>> tree = BSTNode(10, BSTNode(5, BSTNode(2), BSTNode(8)), BSTNode(15, None, BSTNode(20)))
        >>> [closest_value(tree, t) for t in (0, 6, 9, 12, 13, 99)]
        [2, 5, 8, 10, 15, 20]
        >>> closest_value(None, 3)
    """
    best: int | None = None
    node = root
    while node is not None:
        best = node.data if best is None else _nearer(target, best, node.data)
        if node.data == target:
            break
        node = node.left if target < node.data else node.right
    return best


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
