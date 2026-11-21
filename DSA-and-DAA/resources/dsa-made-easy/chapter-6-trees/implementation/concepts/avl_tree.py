"""AVL tree: node, rotations and insertion.

Problem
-------
An AVL tree is a height-balanced binary search tree: for every node the heights
of its left and right subtrees differ by at most 1, which keeps the height at
O(log n). After an insertion unbalances a node, balance is restored with
rotations that preserve the InOrder (sorted) order of the keys.

Solutions
---------
Heights stored in nodes use the edge-based convention: a leaf has height 0 and an
empty subtree has height ``-1`` (``node_height(None) == -1``).

``rotate_with_left_child``  (fixes a Left-Left, LL, imbalance)
    The left child becomes the new subtree root and the old root becomes its
    right child. O(1).
``rotate_with_right_child`` (fixes a Right-Right, RR, imbalance)
    The mirror image. O(1).
``double_rotate_with_left_child``  (Left-Right, LR)
    Rotate the left child with *its* right child, then rotate with the left
    child. O(1).
``double_rotate_with_right_child`` (Right-Left, RL)
    The mirror image. O(1).
``insert``
    Ordinary BST insertion; on the way back up each node updates its height and
    is rebalanced if its two subtree heights differ by 2. Only the first
    unbalanced node on the path needs fixing, and one single or double rotation
    suffices. Duplicates are ignored. O(log n) time and stack.
"""

from __future__ import annotations

from collections.abc import Iterator

__all__ = [
    "AVLTreeNode",
    "balance_factor",
    "double_rotate_with_left_child",
    "double_rotate_with_right_child",
    "in_order",
    "insert",
    "node_height",
    "rotate_with_left_child",
    "rotate_with_right_child",
]


class AVLTreeNode:
    """An AVL tree node holding a key and its subtree ``height`` (a leaf has 0)."""

    __slots__ = ("data", "height", "left", "right")

    def __init__(
        self,
        data: int,
        left: AVLTreeNode | None = None,
        right: AVLTreeNode | None = None,
    ) -> None:
        self.data = data
        self.left = left
        self.right = right
        self.height = max(node_height(left), node_height(right)) + 1


def node_height(node: AVLTreeNode | None) -> int:
    """Return a node's stored height, or ``-1`` for an empty subtree.

    Examples:
        >>> node_height(None), node_height(AVLTreeNode(1))
        (-1, 0)
    """
    return node.height if node is not None else -1


def balance_factor(node: AVLTreeNode | None) -> int:
    """Return ``height(left) - height(right)``; AVL trees keep it in ``-1..1``.

    Examples:
        >>> balance_factor(AVLTreeNode(2, AVLTreeNode(1))), balance_factor(None)
        (1, 0)
    """
    if node is None:
        return 0
    return node_height(node.left) - node_height(node.right)


def _update_height(node: AVLTreeNode) -> None:
    node.height = max(node_height(node.left), node_height(node.right)) + 1


def rotate_with_left_child(x: AVLTreeNode) -> AVLTreeNode:
    """Rotate ``x`` with its left child (LL case) and return the new subtree root.

    Raises:
        ValueError: If ``x`` has no left child.

    Examples:
        >>> chain = AVLTreeNode(3, AVLTreeNode(2, AVLTreeNode(1)))
        >>> root = rotate_with_left_child(chain)
        >>> root.data, root.left.data, root.right.data, root.height
        (2, 1, 3, 1)
    """
    w = x.left
    if w is None:
        raise ValueError("node has no left child")
    x.left = w.right
    w.right = x
    _update_height(x)
    _update_height(w)
    return w


def rotate_with_right_child(w: AVLTreeNode) -> AVLTreeNode:
    """Rotate ``w`` with its right child (RR case) and return the new subtree root.

    Raises:
        ValueError: If ``w`` has no right child.

    Examples:
        >>> chain = AVLTreeNode(1, None, AVLTreeNode(2, None, AVLTreeNode(3)))
        >>> root = rotate_with_right_child(chain)
        >>> root.data, root.left.data, root.right.data, root.height
        (2, 1, 3, 1)
    """
    x = w.right
    if x is None:
        raise ValueError("node has no right child")
    w.right = x.left
    x.left = w
    _update_height(w)
    _update_height(x)
    return x


def double_rotate_with_left_child(x: AVLTreeNode) -> AVLTreeNode:
    """Fix a Left-Right (LR) imbalance at ``x``; return the new subtree root.

    Examples:
        >>> bent = AVLTreeNode(3, AVLTreeNode(1, None, AVLTreeNode(2)))
        >>> root = double_rotate_with_left_child(bent)
        >>> root.data, root.left.data, root.right.data
        (2, 1, 3)
    """
    if x.left is None:
        raise ValueError("node has no left child")
    x.left = rotate_with_right_child(x.left)
    return rotate_with_left_child(x)


def double_rotate_with_right_child(w: AVLTreeNode) -> AVLTreeNode:
    """Fix a Right-Left (RL) imbalance at ``w``; return the new subtree root.

    Examples:
        >>> bent = AVLTreeNode(1, None, AVLTreeNode(3, AVLTreeNode(2)))
        >>> root = double_rotate_with_right_child(bent)
        >>> root.data, root.left.data, root.right.data
        (2, 1, 3)
    """
    if w.right is None:
        raise ValueError("node has no right child")
    w.right = rotate_with_left_child(w.right)
    return rotate_with_right_child(w)


def _rebalance(node: AVLTreeNode) -> AVLTreeNode:
    """Update ``node``'s height and restore balance with at most one (double) rotation."""
    _update_height(node)
    balance = balance_factor(node)
    if balance > 1:  # left side too tall
        if balance_factor(node.left) < 0:  # Left-Right case
            return double_rotate_with_left_child(node)
        return rotate_with_left_child(node)  # Left-Left case
    if balance < -1:  # right side too tall
        if balance_factor(node.right) > 0:  # Right-Left case
            return double_rotate_with_right_child(node)
        return rotate_with_right_child(node)  # Right-Right case
    return node


def insert(root: AVLTreeNode | None, data: int) -> AVLTreeNode:
    """Insert ``data`` (ignored if present) and return the new root of the subtree.

    Examples:
        >>> root = None
        >>> for key in range(1, 8):  # sorted input would make a plain BST a list
        ...     root = insert(root, key)
        >>> root.data, root.height, list(in_order(root))
        (4, 2, [1, 2, 3, 4, 5, 6, 7])
        >>> root = None
        >>> for key in (3, 1, 2):  # Left-Right case
        ...     root = insert(root, key)
        >>> root.data, root.left.data, root.right.data
        (2, 1, 3)
    """
    if root is None:
        return AVLTreeNode(data)
    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)
    else:
        return root
    return _rebalance(root)


def in_order(root: AVLTreeNode | None) -> Iterator[int]:
    """Yield the keys in ascending order.

    Examples:
        >>> list(in_order(None))
        []
    """
    if root is not None:
        yield from in_order(root.left)
        yield root.data
        yield from in_order(root.right)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
