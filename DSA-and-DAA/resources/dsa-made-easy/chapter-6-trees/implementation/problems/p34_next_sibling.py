"""Connect nodes of the same level with ``next_sibling`` pointers (Problems 34, 35, 88, 89).

Problem
-------
Every node has a ``left``, a ``right`` and a ``next_sibling`` pointer, the last
one ``None`` initially. Make ``next_sibling`` point to the node immediately to
the right on the same level (``None`` for the rightmost node of a level).
Problems 88 and 89 of the chapter state exactly the same task and are solved
here as well.

Solutions
---------
``fill_next_siblings_queue`` (Problems 34 and 88)
    Level order traversal with a queue; within one level every node is linked
    to the next one. O(n) time, O(w) space.
``fill_next_siblings_perfect`` (Problem 35)
    Reuses pointers that are already filled: the left child points to the right
    child, and the right child points to the *left child of the parent's
    ``next_sibling``*. This requires a **perfect** binary tree (every internal
    node has two children and all leaves share one depth). O(n) time, O(h)
    stack.
``fill_next_siblings`` (Problem 89)
    Works for any binary tree and needs no queue. A level that is already
    linked is walked through its ``next_sibling`` pointers while the *next*
    level is linked, using a throw-away dummy head. O(n) time, O(1) extra
    space.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Generic, TypeVar

__all__ = [
    "SiblingNode",
    "fill_next_siblings",
    "fill_next_siblings_perfect",
    "fill_next_siblings_queue",
    "levels_by_next",
]


T = TypeVar("T")


@dataclass(eq=False, slots=True)
class SiblingNode(Generic[T]):
    """A binary tree node with an extra ``next_sibling`` pointer."""

    data: T
    left: SiblingNode[T] | None = None
    right: SiblingNode[T] | None = None
    next_sibling: SiblingNode[T] | None = None


def fill_next_siblings_queue(root: SiblingNode[T] | None) -> None:
    """Link each node to its right neighbour on the same level, using a queue.

    Examples:
        >>> N = SiblingNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, None, N(7)))
        >>> fill_next_siblings_queue(tree)
        >>> levels_by_next(tree)
        [[1], [2, 3], [4, 5, 7]]
    """
    queue: deque[SiblingNode[T]] = deque([root] if root is not None else [])
    while queue:
        previous: SiblingNode[T] | None = None
        for _ in range(len(queue)):  # exactly one level
            node = queue.popleft()
            if previous is not None:
                previous.next_sibling = node
            previous = node
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)


def fill_next_siblings_perfect(root: SiblingNode[T] | None) -> None:
    """Link neighbours of a *perfect* binary tree by reusing filled pointers.

    Examples:
        >>> N = SiblingNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> fill_next_siblings_perfect(tree)
        >>> levels_by_next(tree)
        [[1], [2, 3], [4, 5, 6, 7]]
    """
    if root is None or root.left is None or root.right is None:
        return
    root.left.next_sibling = root.right
    if root.next_sibling is not None:
        root.right.next_sibling = root.next_sibling.left
    fill_next_siblings_perfect(root.left)
    fill_next_siblings_perfect(root.right)


def fill_next_siblings(root: SiblingNode[T] | None) -> None:
    """Link neighbours of any binary tree in O(1) extra space.

    Examples:
        >>> N = SiblingNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, None, N(7)))
        >>> fill_next_siblings(tree)
        >>> levels_by_next(tree)
        [[1], [2, 3], [4, 5, 7]]
        >>> fill_next_siblings(None)
    """
    level_start = root
    while level_start is not None:
        dummy: SiblingNode[T] = SiblingNode(None)  # type: ignore[arg-type]
        tail = dummy
        node: SiblingNode[T] | None = level_start
        while node is not None:  # walk the already linked level
            for child in (node.left, node.right):
                if child is not None:
                    tail.next_sibling = child
                    tail = child
            node = node.next_sibling
        level_start = dummy.next_sibling


def levels_by_next(root: SiblingNode[T] | None) -> list[list[T]]:
    """Return every level by following ``next_sibling`` from its leftmost node.

    The leftmost node of the next level is found by scanning the current one.
    Used to verify the pointers.
    """
    levels: list[list[T]] = []
    start = root
    while start is not None:
        level: list[T] = []
        following: SiblingNode[T] | None = None
        node: SiblingNode[T] | None = start
        while node is not None:
            level.append(node.data)
            if following is None:
                following = node.left or node.right
            node = node.next_sibling
        levels.append(level)
        start = following
    return levels


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
