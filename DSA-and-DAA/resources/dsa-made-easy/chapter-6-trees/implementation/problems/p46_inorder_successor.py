"""InOrder successor in an unthreaded binary tree (Problem 46).

Problem
-------
Find the InOrder successor of a node of an ordinary (unthreaded) binary tree
without changing any pointer.

Solutions
---------
``first_in_order`` / ``inorder_successor``
    The first node of an InOrder walk is the leftmost node; on the way down the
    nodes whose left child was followed are remembered on a stack owned by the
    caller. The successor of a node is then either the leftmost node of its
    right subtree (pushing the nodes passed on the way down) or, when it has no
    right child, the node popped from the stack. Each call is O(h); a full walk
    is O(n) in total with O(h) stack.
``in_order_walk``
    Drives the two functions to yield all nodes in InOrder.
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "first_in_order",
    "in_order_walk",
    "inorder_successor",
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


def first_in_order(
    root: BinaryTreeNode[T] | None, ancestors: list[BinaryTreeNode[T]]
) -> BinaryTreeNode[T] | None:
    """Return the first InOrder node (the leftmost one), recording the path in ``ancestors``.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(2, N(1), N(3))
        >>> stack = []
        >>> first_in_order(tree, stack).data, [n.data for n in stack]
        (1, [2])
        >>> first_in_order(None, [])
    """
    node = root
    while node is not None and node.left is not None:
        ancestors.append(node)
        node = node.left
    return node


def inorder_successor(
    node: BinaryTreeNode[T], ancestors: list[BinaryTreeNode[T]]
) -> BinaryTreeNode[T] | None:
    """Return the InOrder successor of ``node``, or ``None`` after the last node.

    Args:
        node: The current node of an InOrder walk that began with
            :func:`first_in_order`.
        ancestors: The caller-owned stack of nodes whose left child was
            followed; it is updated in place.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(4, N(2, N(1), N(3)), N(6, N(5), N(7)))
        >>> stack = []
        >>> node = first_in_order(tree, stack)
        >>> order = [node.data]
        >>> while (node := inorder_successor(node, stack)) is not None:
        ...     order.append(node.data)
        >>> order
        [1, 2, 3, 4, 5, 6, 7]
    """
    if node.right is None:
        return ancestors.pop() if ancestors else None
    current = node.right
    while current.left is not None:
        ancestors.append(current)
        current = current.left
    return current


def in_order_walk(root: BinaryTreeNode[T] | None) -> Iterator[BinaryTreeNode[T]]:
    """Yield every node in InOrder using :func:`inorder_successor`.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3))
        >>> [node.data for node in in_order_walk(tree)]
        [4, 2, 5, 1, 3]
        >>> list(in_order_walk(None))
        []
    """
    ancestors: list[BinaryTreeNode[T]] = []
    node = first_in_order(root, ancestors)
    while node is not None:
        yield node
        node = inorder_successor(node, ancestors)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
