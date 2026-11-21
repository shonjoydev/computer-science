"""Inorder threaded binary tree with a header node.

Problem
-------
A binary tree with ``n`` nodes has ``n + 1`` null child pointers. A *threaded*
binary tree stores useful information in them, so the tree can be traversed
without a stack or a queue. In an InOrder threaded tree a null left pointer
becomes a *thread* to the InOrder predecessor and a null right pointer a thread
to the InOrder successor. Two tags tell a child from a thread:

* ``left_tag == 1``: ``left`` is the left child; ``left_tag == 0``: it is a
  thread to the predecessor.
* ``right_tag == 1``: ``right`` is the right child; ``right_tag == 0``: it is a
  thread to the successor.

A *header* (dummy) node, present even for an empty tree, gives the first node's
left thread and the last node's right thread something to point to. Its
``right`` points to itself with ``right_tag == 1``; its ``left`` is the root
(``left_tag == 1``), or itself with ``left_tag == 0`` for an empty tree.

Solutions
---------
``inorder_successor`` / ``inorder_predecessor``
    A thread gives the neighbour immediately; otherwise it is the leftmost
    (rightmost) node of the right (left) subtree. O(h) worst case, O(1)
    amortised per step of a whole traversal, O(1) space.
``preorder_successor``
    With a left child, that child is next; otherwise follow right threads until
    a node with a real right child is reached, and take that child.
``inorder_traversal`` / ``preorder_traversal`` / ``reverse_inorder_traversal``
    Start at the header and follow successors (predecessors) until the header
    is reached again. O(n) time, O(1) space.
``insert_right``
    Attach node ``q`` as the right child of ``p``: ``q`` inherits ``p``'s right
    pointer (a thread or a whole subtree) and ``p`` becomes ``q``'s predecessor
    thread; if ``q`` inherited a subtree, the leftmost node of it must now have
    its left thread point to ``q``.
``ThreadedBinaryTree``
    A small binary search tree built on these nodes: ``insert`` adds a key as a
    new leaf and sets both of its threads; iteration is stack-free.
"""

from __future__ import annotations

from collections.abc import Iterator

__all__ = [
    "ThreadedBinaryTree",
    "ThreadedBinaryTreeNode",
    "inorder_predecessor",
    "inorder_successor",
    "inorder_traversal",
    "insert_right",
    "preorder_successor",
    "preorder_traversal",
    "reverse_inorder_traversal",
]


class ThreadedBinaryTreeNode:
    """A node of a (fully) threaded binary tree; tags are 1 for a child, 0 for a thread."""

    __slots__ = ("data", "left", "left_tag", "right", "right_tag")

    def __init__(self, data: int | None) -> None:
        self.data = data
        self.left: ThreadedBinaryTreeNode | None = None
        self.left_tag = 0
        self.right: ThreadedBinaryTreeNode | None = None
        self.right_tag = 0


def inorder_successor(node: ThreadedBinaryTreeNode) -> ThreadedBinaryTreeNode:
    """Return the InOrder successor of ``node`` (the header after the last node)."""
    if node.right_tag == 0:
        return node.right
    position = node.right
    while position.left_tag == 1:
        position = position.left
    return position


def inorder_predecessor(node: ThreadedBinaryTreeNode) -> ThreadedBinaryTreeNode:
    """Return the InOrder predecessor of ``node`` (the header before the first node)."""
    if node.left_tag == 0:
        return node.left
    position = node.left
    while position.right_tag == 1:
        position = position.right
    return position


def preorder_successor(node: ThreadedBinaryTreeNode) -> ThreadedBinaryTreeNode:
    """Return the PreOrder successor of ``node`` (the header after the last node)."""
    if node.left_tag == 1:
        return node.left
    position = node
    while position.right_tag == 0:
        position = position.right
    return position.right


def inorder_traversal(header: ThreadedBinaryTreeNode) -> Iterator[int]:
    """Yield the keys in InOrder, starting at the header, with O(1) extra space."""
    node = inorder_successor(header)
    while node is not header:
        yield node.data
        node = inorder_successor(node)


def reverse_inorder_traversal(header: ThreadedBinaryTreeNode) -> Iterator[int]:
    """Yield the keys in descending order by following predecessors from the header."""
    node = inorder_predecessor(header)
    while node is not header:
        yield node.data
        node = inorder_predecessor(node)


def preorder_traversal(header: ThreadedBinaryTreeNode) -> Iterator[int]:
    """Yield the keys in PreOrder, starting at the header, with O(1) extra space."""
    node = preorder_successor(header)
    while node is not header:
        yield node.data
        node = preorder_successor(node)


def insert_right(p: ThreadedBinaryTreeNode, q: ThreadedBinaryTreeNode) -> None:
    """Attach the node ``q`` as the right child of ``p`` in an InOrder threaded tree.

    Examples:
        >>> tree = ThreadedBinaryTree()
        >>> for key in (10, 5, 20):
        ...     tree.insert(key)
        >>> five = tree.header.left.left          # leaf without a right child
        >>> insert_right(five, ThreadedBinaryTreeNode(7))
        >>> list(tree)
        [5, 7, 10, 20]
        >>> ten = tree.header.left                # has a right subtree
        >>> insert_right(ten, ThreadedBinaryTreeNode(15))
        >>> list(tree), list(tree.reversed())
        ([5, 7, 10, 15, 20], [20, 15, 10, 7, 5])
    """
    q.right = p.right
    q.right_tag = p.right_tag
    q.left = p
    q.left_tag = 0
    p.right = q
    p.right_tag = 1
    if q.right_tag == 1:  # q inherited a subtree: fix the thread of its leftmost node
        leftmost = q.right
        while leftmost.left_tag == 1:
            leftmost = leftmost.left
        leftmost.left = q


class ThreadedBinaryTree:
    """A binary search tree of distinct keys whose nodes are InOrder threaded.

    Examples:
        >>> tree = ThreadedBinaryTree()
        >>> for key in (5, 3, 8, 2, 4, 7, 9, 3):
        ...     tree.insert(key)
        >>> list(tree)
        [2, 3, 4, 5, 7, 8, 9]
        >>> list(tree.preorder())
        [5, 3, 2, 4, 8, 7, 9]
        >>> list(tree.reversed())
        [9, 8, 7, 5, 4, 3, 2]
        >>> list(ThreadedBinaryTree())
        []
    """

    def __init__(self) -> None:
        self.header = ThreadedBinaryTreeNode(None)
        self.header.left = self.header  # empty tree: left thread to itself
        self.header.right = self.header
        self.header.right_tag = 1

    def insert(self, key: int) -> None:
        """Insert ``key`` as a new leaf (ignored if present) and set both its threads."""
        new = ThreadedBinaryTreeNode(key)
        header = self.header
        if header.left_tag == 0:  # empty tree: the new node is the root
            new.left = new.right = header
            header.left = new
            header.left_tag = 1
            return
        node = header.left
        while True:
            if key == node.data:
                return
            if key < node.data:
                if node.left_tag == 0:  # free left slot: inherit the predecessor thread
                    new.left = node.left
                    new.right = node
                    node.left = new
                    node.left_tag = 1
                    return
                node = node.left
            else:
                if node.right_tag == 0:  # free right slot: inherit the successor thread
                    new.right = node.right
                    new.left = node
                    node.right = new
                    node.right_tag = 1
                    return
                node = node.right

    def __iter__(self) -> Iterator[int]:
        return inorder_traversal(self.header)

    def preorder(self) -> Iterator[int]:
        """Yield the keys in PreOrder."""
        return preorder_traversal(self.header)

    def reversed(self) -> Iterator[int]:
        """Yield the keys in descending order."""
        return reverse_inorder_traversal(self.header)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
