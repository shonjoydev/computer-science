"""Binary tree node and the standard traversals.

Problem
-------
A binary tree is either empty or a root node with a left and a right subtree.
Visit every node exactly once, in each of the standard orders (D = the current
node, L = the left subtree, R = the right subtree):

* PreOrder (D, L, R),
* InOrder (L, D, R) - on a binary search tree this yields the keys in
  ascending order,
* PostOrder (L, R, D) - children before parents, useful for bottom-up work,
* Level order - level by level, left to right (breadth-first).

Solutions
---------
Each traversal is a generator that yields node values, so callers decide what to
do with them (print, collect, stop early). The recursive versions use the call
stack: O(n) time and O(h) space, where ``h`` is the height of the tree, which
reaches O(n) for a skewed tree (and then hits the interpreter's recursion limit
for trees deeper than about 1000 nodes). The iterative PreOrder, InOrder and
PostOrder versions replace the call stack with an explicit stack, and level
order uses a queue (O(w) space for a tree of maximum width ``w``).
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "in_order",
    "in_order_iterative",
    "level_order",
    "morris_in_order",
    "post_order",
    "post_order_iterative",
    "pre_order",
    "pre_order_iterative",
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


def pre_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield values in PreOrder (root, left subtree, right subtree).

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(pre_order(tree))
        [1, 2, 4, 3]
    """
    if root is not None:
        yield root.data
        yield from pre_order(root.left)
        yield from pre_order(root.right)


def pre_order_iterative(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield values in PreOrder using an explicit stack.

    Visit and push each node while moving left; then pop a node and move to its
    right child.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(pre_order_iterative(tree))
        [1, 2, 4, 3]
    """
    stack: list[BinaryTreeNode[T]] = []
    node = root
    while True:
        while node is not None:
            yield node.data
            stack.append(node)
            node = node.left
        if not stack:
            return
        node = stack.pop().right


def in_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield values in InOrder (left subtree, root, right subtree).

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(in_order(tree))
        [4, 2, 1, 3]
    """
    if root is not None:
        yield from in_order(root.left)
        yield root.data
        yield from in_order(root.right)


def in_order_iterative(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield values in InOrder using an explicit stack.

    A node's value is deferred until its entire left subtree has been visited
    and the node is popped.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(in_order_iterative(tree))
        [4, 2, 1, 3]
    """
    stack: list[BinaryTreeNode[T]] = []
    node = root
    while True:
        while node is not None:
            stack.append(node)
            node = node.left
        if not stack:
            return
        node = stack.pop()
        yield node.data
        node = node.right


def post_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield values in PostOrder (left subtree, right subtree, root).

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(post_order(tree))
        [4, 2, 3, 1]
    """
    if root is not None:
        yield from post_order(root.left)
        yield from post_order(root.right)
        yield root.data


def post_order_iterative(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield values in PostOrder using an explicit stack and a ``previous`` pointer.

    A node is popped and visited only when its right child is missing or was
    the node visited just before it.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(post_order_iterative(tree))
        [4, 2, 3, 1]
    """
    stack: list[BinaryTreeNode[T]] = []
    previous: BinaryTreeNode[T] | None = None
    node = root
    while True:
        while node is not None:
            stack.append(node)
            node = node.left
        while node is None and stack:
            node = stack[-1]
            if node.right is None or node.right is previous:
                yield node.data
                stack.pop()
                previous = node
                node = None
            else:
                node = node.right
        if not stack:
            return


def level_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield values level by level, left to right, using a queue.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> list(level_order(tree))
        [1, 2, 3, 4]
    """
    if root is None:
        return
    queue: deque[BinaryTreeNode[T]] = deque([root])
    while queue:
        node = queue.popleft()
        yield node.data
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)


def morris_in_order(root: BinaryTreeNode[T] | None) -> Iterator[T]:
    """Yield values in InOrder using O(1) extra space (Morris traversal).

    Before descending into a left subtree, the rightmost node of that subtree
    is temporarily linked back to the current node (a *thread*, as in a threaded
    binary tree). Meeting the thread again proves the left subtree is finished;
    the thread is removed, so the tree is restored. Every edge is walked at most
    twice: O(n) time, O(1) space, no stack or queue.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3))
        >>> list(morris_in_order(tree))
        [4, 2, 5, 1, 3]
        >>> list(morris_in_order(tree)) == list(in_order(tree))  # tree is restored
        True
        >>> list(morris_in_order(None))
        []
    """
    node = root
    while node is not None:
        if node.left is None:
            yield node.data
            node = node.right
            continue
        predecessor = node.left
        while predecessor.right is not None and predecessor.right is not node:
            predecessor = predecessor.right
        if predecessor.right is None:  # first visit: create the thread, go left
            predecessor.right = node
            node = node.left
        else:  # second visit: left subtree done, remove the thread
            predecessor.right = None
            yield node.data
            node = node.right


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
