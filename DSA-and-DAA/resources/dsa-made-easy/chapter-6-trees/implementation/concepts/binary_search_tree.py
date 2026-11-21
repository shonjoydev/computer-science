"""Binary search tree (BST): search, minimum, maximum, insert, delete, neighbours.

Problem
-------
A BST stores distinct keys so that, for every node, all keys of its left subtree
are smaller and all keys of its right subtree are larger. Support search,
minimum, maximum, insertion, deletion and finding the InOrder predecessor and
successor of a key.

Solutions
---------
Every operation follows one root-to-leaf path, so it costs O(h) time for a tree
of height ``h`` (O(log n) when balanced, O(n) for a skewed tree). Each has a
recursive form (O(h) stack) and an iterative form (O(1) space), with the same
behaviour.

``find`` / ``find_iterative``
    Compare and go left or right; ``None`` when the key is absent.
``find_min`` / ``find_max`` (+ ``_iterative``)
    The minimum is the leftmost node, the maximum the rightmost.
``insert`` / ``insert_iterative``
    Walk to the empty position where the key belongs. A key that is already
    present leaves the tree unchanged. The (possibly new) root is returned, so
    callers write ``root = insert(root, key)``.
``delete`` / ``delete_iterative``
    Three cases: a leaf is removed; a node with one child is replaced by that
    child; a node with two children takes the *maximum key of its left subtree*
    (its InOrder predecessor), and that node, which has no right child, is then
    removed. The new root is returned.
``inorder_predecessor`` / ``inorder_successor``
    The predecessor of a key is the maximum of its left subtree, or, without a
    left subtree, its nearest ancestor reached by going right (the successor is
    the mirror image). The search path is walked once, O(h).
``in_order``
    Yields the keys in ascending order.
"""

from __future__ import annotations

from collections.abc import Iterator

__all__ = [
    "BinarySearchTreeNode",
    "delete",
    "delete_iterative",
    "find",
    "find_iterative",
    "find_max",
    "find_max_iterative",
    "find_min",
    "find_min_iterative",
    "in_order",
    "inorder_predecessor",
    "inorder_successor",
    "insert",
    "insert_iterative",
]


class BinarySearchTreeNode:
    """A BST node holding an integer key."""

    __slots__ = ("data", "left", "right")

    def __init__(
        self,
        data: int,
        left: BinarySearchTreeNode | None = None,
        right: BinarySearchTreeNode | None = None,
    ) -> None:
        self.data = data
        self.left = left
        self.right = right


def find(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode | None:
    """Return the node holding ``data``, or ``None`` if it is absent (recursive).

    Examples:
        >>> N = BinarySearchTreeNode
        >>> tree = N(8, N(3, N(1), N(6)), N(10))
        >>> find(tree, 6).data, find(tree, 7), find(None, 1)
        (6, None, None)
    """
    if root is None or root.data == data:
        return root
    return find(root.left, data) if data < root.data else find(root.right, data)


def find_iterative(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode | None:
    """Return the node holding ``data``, or ``None`` if it is absent (iterative).

    Examples:
        >>> N = BinarySearchTreeNode
        >>> tree = N(8, N(3, N(1), N(6)), N(10))
        >>> find_iterative(tree, 6).data, find_iterative(tree, 7)
        (6, None)
    """
    node = root
    while node is not None and node.data != data:
        node = node.left if data < node.data else node.right
    return node


def find_min(root: BinarySearchTreeNode | None) -> BinarySearchTreeNode | None:
    """Return the node with the smallest key, or ``None`` for an empty tree (recursive).

    Examples:
        >>> N = BinarySearchTreeNode
        >>> find_min(N(8, N(3, N(1), N(6)), N(10))).data, find_min(None)
        (1, None)
    """
    if root is None or root.left is None:
        return root
    return find_min(root.left)


def find_min_iterative(root: BinarySearchTreeNode | None) -> BinarySearchTreeNode | None:
    """Return the node with the smallest key, or ``None`` for an empty tree (iterative).

    Examples:
        >>> N = BinarySearchTreeNode
        >>> find_min_iterative(N(8, N(3, N(1), N(6)), N(10))).data
        1
    """
    node = root
    while node is not None and node.left is not None:
        node = node.left
    return node


def find_max(root: BinarySearchTreeNode | None) -> BinarySearchTreeNode | None:
    """Return the node with the largest key, or ``None`` for an empty tree (recursive).

    Examples:
        >>> N = BinarySearchTreeNode
        >>> find_max(N(8, N(3, N(1), N(6)), N(10))).data, find_max(None)
        (10, None)
    """
    if root is None or root.right is None:
        return root
    return find_max(root.right)


def find_max_iterative(root: BinarySearchTreeNode | None) -> BinarySearchTreeNode | None:
    """Return the node with the largest key, or ``None`` for an empty tree (iterative).

    Examples:
        >>> N = BinarySearchTreeNode
        >>> find_max_iterative(N(8, N(3, N(1), N(6)), N(10))).data
        10
    """
    node = root
    while node is not None and node.right is not None:
        node = node.right
    return node


def insert(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode:
    """Insert ``data`` (ignored if present) and return the root (recursive).

    Examples:
        >>> root = None
        >>> for key in (8, 3, 10, 1, 6, 3):
        ...     root = insert(root, key)
        >>> list(in_order(root))
        [1, 3, 6, 8, 10]
    """
    if root is None:
        return BinarySearchTreeNode(data)
    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)
    return root


def insert_iterative(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode:
    """Insert ``data`` (ignored if present) and return the root (iterative).

    Examples:
        >>> root = None
        >>> for key in (8, 3, 10, 1, 6, 3):
        ...     root = insert_iterative(root, key)
        >>> list(in_order(root))
        [1, 3, 6, 8, 10]
    """
    new_node = BinarySearchTreeNode(data)
    if root is None:
        return new_node
    node = root
    while True:
        if data < node.data:
            if node.left is None:
                node.left = new_node
                return root
            node = node.left
        elif data > node.data:
            if node.right is None:
                node.right = new_node
                return root
            node = node.right
        else:  # duplicate key
            return root


def delete(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode | None:
    """Delete the node holding ``data`` (if any) and return the new root (recursive).

    Examples:
        >>> root = None
        >>> for key in (8, 3, 10, 1, 6, 4, 7, 14, 13):
        ...     root = insert(root, key)
        >>> root = delete(root, 1)   # leaf
        >>> root = delete(root, 14)  # one child
        >>> root = delete(root, 3)   # two children
        >>> list(in_order(root))
        [4, 6, 7, 8, 10, 13]
        >>> delete(None, 5) is None
        True
    """
    if root is None:
        return None
    if data < root.data:
        root.left = delete(root.left, data)
    elif data > root.data:
        root.right = delete(root.right, data)
    elif root.left is not None and root.right is not None:
        predecessor = find_max(root.left)
        root.data = predecessor.data
        root.left = delete(root.left, predecessor.data)
    else:  # leaf or one child
        return root.right if root.left is None else root.left
    return root


def delete_iterative(root: BinarySearchTreeNode | None, data: int) -> BinarySearchTreeNode | None:
    """Delete the node holding ``data`` (if any) and return the new root (iterative).

    Examples:
        >>> root = None
        >>> for key in (8, 3, 10, 1, 6, 4, 7, 14, 13):
        ...     root = insert(root, key)
        >>> for key in (1, 14, 3, 8):
        ...     root = delete_iterative(root, key)
        >>> list(in_order(root))
        [4, 6, 7, 10, 13]
        >>> delete_iterative(None, 5) is None
        True
    """
    parent: BinarySearchTreeNode | None = None
    node = root
    while node is not None and node.data != data:
        parent = node
        node = node.left if data < node.data else node.right
    if node is None:
        return root
    if node.left is not None and node.right is not None:
        predecessor_parent, predecessor = node, node.left
        while predecessor.right is not None:
            predecessor_parent, predecessor = predecessor, predecessor.right
        node.data = predecessor.data
        parent, node = predecessor_parent, predecessor  # now remove the predecessor node
    child = node.left if node.left is not None else node.right
    if parent is None:
        return child
    if parent.left is node:
        parent.left = child
    else:
        parent.right = child
    return root


def inorder_predecessor(root: BinarySearchTreeNode | None, data: int) -> int | None:
    """Return the largest key smaller than ``data`` (``data`` need not be present).

    Examples:
        >>> N = BinarySearchTreeNode
        >>> tree = N(8, N(3, N(1), N(6, N(4), N(7))), N(10))
        >>> [inorder_predecessor(tree, k) for k in (1, 3, 4, 8, 10, 11)]
        [None, 1, 3, 7, 8, 10]
    """
    best: int | None = None
    node = root
    while node is not None:
        if data <= node.data:
            node = node.left
        else:
            best = node.data
            node = node.right
    return best


def inorder_successor(root: BinarySearchTreeNode | None, data: int) -> int | None:
    """Return the smallest key larger than ``data`` (``data`` need not be present).

    Examples:
        >>> N = BinarySearchTreeNode
        >>> tree = N(8, N(3, N(1), N(6, N(4), N(7))), N(10))
        >>> [inorder_successor(tree, k) for k in (1, 3, 7, 8, 10, 0)]
        [3, 4, 8, 10, None, 1]
    """
    best: int | None = None
    node = root
    while node is not None:
        if data >= node.data:
            node = node.right
        else:
            best = node.data
            node = node.left
    return best


def in_order(root: BinarySearchTreeNode | None) -> Iterator[int]:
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
