"""Count keys greater than k in a size-augmented BST (Problem 72).

Problem
-------
Every node ``r`` of a BST stores ``r.size``, the number of keys in the subtree
rooted at ``r`` (including ``r``). Count the keys strictly greater than ``k``
in O(h) time, ``h`` being the height of the tree.

Solution
--------
``count_greater``
    Walk down from the root. At a node with key ``> k`` the node and its whole
    right subtree are greater (add ``1 + size(right)``) and the answer
    continues in the left subtree. At a node with key ``<= k`` neither the node
    nor its left subtree counts, so continue right. Because ``==`` is handled
    like ``<``, the same loop is also correct for trees that store duplicate
    keys. O(h) time, O(1) space; h is O(log n) on average.
``insert``
    Maintains the ``size`` fields (needed to build trees for the examples).
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "SizedNode",
    "count_greater",
    "insert",
]


@dataclass(eq=False, slots=True)
class SizedNode:
    """A BST node that also stores the number of keys in its subtree."""

    data: int
    size: int = 1
    left: SizedNode | None = None
    right: SizedNode | None = None


def _size(node: SizedNode | None) -> int:
    return node.size if node is not None else 0


def insert(root: SizedNode | None, key: int) -> SizedNode:
    """Insert ``key`` (ignored if present), update sizes and return the root.

    Examples:
        >>> root = None
        >>> for key in (5, 3, 8, 3):
        ...     root = insert(root, key)
        >>> root.size, root.left.size
        (3, 1)
    """
    if root is None:
        return SizedNode(key)
    path: list[SizedNode] = []
    node = root
    while True:
        if key == node.data:
            return root  # duplicate: sizes unchanged
        path.append(node)
        child = node.left if key < node.data else node.right
        if child is None:
            break
        node = child
    if key < node.data:
        node.left = SizedNode(key)
    else:
        node.right = SizedNode(key)
    for ancestor in path:
        ancestor.size += 1
    return root


def count_greater(root: SizedNode | None, k: int) -> int:
    """Return the number of keys strictly greater than ``k``.

    Examples:
        >>> root = None
        >>> for key in (50, 30, 70, 20, 40, 60, 80):
        ...     root = insert(root, key)
        >>> [count_greater(root, k) for k in (10, 20, 50, 55, 80, 99)]
        [7, 6, 3, 3, 0, 0]
        >>> count_greater(None, 5)
        0
    """
    count = 0
    node = root
    while node is not None:
        if node.data > k:
            count += 1 + _size(node.right)
            node = node.left
        else:  # node.data <= k: the node and its left subtree are not greater
            node = node.right
    return count


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
