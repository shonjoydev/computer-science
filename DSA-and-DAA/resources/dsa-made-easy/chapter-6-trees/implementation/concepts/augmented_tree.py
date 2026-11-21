"""Augmented tree: a BST whose nodes store their subtree size.

Problem
-------
Questions such as "what is the k-th smallest key?" or "how many keys are smaller
than x?" take O(n) with a plain BST. Augmenting every node with extra data,
here ``size`` (the number of nodes in its subtree), answers them by following a
single path.

Solutions
---------
``size(X) = size(X.left) + size(X.right) + 1`` is kept up to date by ``insert``.
``kth_smallest``
    Compare ``k`` with the rank ``r = size(left) + 1`` of the current node:
    ``k == r`` is the answer, ``k < r`` continues in the left subtree and
    ``k > r`` continues in the right subtree with ``k - r``.
``rank``
    The number of keys smaller than ``x``: while descending, every node whose key
    is smaller contributes itself and its left subtree.

Both take O(h) time, O(log n) when the tree is balanced (the same augmentation
works unchanged inside an AVL or red-black tree, whose rotations only have to
recompute ``size`` of the two nodes they move).
"""

from __future__ import annotations

__all__ = [
    "SizedNode",
    "insert",
    "kth_smallest",
    "rank",
    "size",
]


class SizedNode:
    """A BST node that also stores the number of nodes of its subtree."""

    __slots__ = ("data", "left", "right", "size")

    def __init__(self, data: int) -> None:
        self.data = data
        self.left: SizedNode | None = None
        self.right: SizedNode | None = None
        self.size = 1


def size(node: SizedNode | None) -> int:
    """Return the stored subtree size (0 for an empty subtree)."""
    return node.size if node is not None else 0


def insert(root: SizedNode | None, key: int) -> SizedNode:
    """Insert ``key`` (ignored if present), keep the sizes correct and return the root.

    Examples:
        >>> root = None
        >>> for key in (50, 30, 70, 20, 40, 60, 80, 40):
        ...     root = insert(root, key)
        >>> root.size, root.left.size, root.right.size
        (7, 3, 3)
    """
    if root is None:
        return SizedNode(key)
    if key < root.data:
        root.left = insert(root.left, key)
    elif key > root.data:
        root.right = insert(root.right, key)
    else:
        return root
    root.size = 1 + size(root.left) + size(root.right)
    return root


def kth_smallest(root: SizedNode | None, k: int) -> int | None:
    """Return the k-th smallest key (``k`` starts at 1), or ``None`` if out of range.

    Examples:
        >>> root = None
        >>> for key in (50, 30, 70, 20, 40, 60, 80):
        ...     root = insert(root, key)
        >>> [kth_smallest(root, k) for k in range(1, 8)]
        [20, 30, 40, 50, 60, 70, 80]
        >>> kth_smallest(root, 0), kth_smallest(root, 8), kth_smallest(None, 1)
        (None, None, None)
    """
    if k < 1 or k > size(root):
        return None
    node = root
    while node is not None:
        r = size(node.left) + 1
        if k == r:
            return node.data
        if k < r:
            node = node.left
        else:
            k -= r
            node = node.right
    return None


def rank(root: SizedNode | None, key: int) -> int:
    """Return the number of keys strictly smaller than ``key``.

    Examples:
        >>> root = None
        >>> for key in (50, 30, 70, 20, 40, 60, 80):
        ...     root = insert(root, key)
        >>> [rank(root, key) for key in (10, 20, 50, 55, 90)]
        [0, 0, 3, 4, 7]
    """
    count = 0
    node = root
    while node is not None:
        if key <= node.data:
            node = node.left
        else:
            count += size(node.left) + 1
            node = node.right
    return count


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
