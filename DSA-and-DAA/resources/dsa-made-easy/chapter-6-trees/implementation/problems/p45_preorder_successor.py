"""PreOrder successor in an unthreaded binary tree (Problem 45).

Problem
-------
Find the PreOrder successor of a node of an ordinary (unthreaded) binary tree
without changing any pointer.

Solutions
---------
``preorder_successor``
    If the node has a left child, that child is next. Otherwise climb through
    the remembered ancestors until one has a right child, which is next. The
    ancestors are kept on a stack owned by the caller: start at the root with
    an empty list and pass every returned node back in; the list is updated in
    place. Each call is O(h) in the worst case, O(1) amortised over a whole
    traversal.
``pre_order_walk``
    Drives ``preorder_successor`` to yield all nodes in PreOrder.
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "pre_order_walk",
    "preorder_successor",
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


def preorder_successor(
    node: BinaryTreeNode, ancestors: list[BinaryTreeNode]
) -> BinaryTreeNode | None:
    """Return the PreOrder successor of ``node``, or ``None`` after the last node.

    Args:
        node: The current node of a PreOrder walk that started at the root.
        ancestors: A list used as a stack, updated in place; pass an empty list
            when ``node`` is the root, then reuse the same list on every call.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> order, ancestors = [], []
        >>> current = tree
        >>> while current is not None:
        ...     order.append(current.data)
        ...     current = preorder_successor(current, ancestors)
        >>> order
        [1, 2, 4, 3]
    """
    if node.left is not None:
        ancestors.append(node)
        return node.left
    current = node
    while current.right is None:
        if not ancestors:
            return None
        current = ancestors.pop()
    return current.right


def pre_order_walk(root: BinaryTreeNode[T] | None) -> Iterator[BinaryTreeNode[T]]:
    """Yield every node in PreOrder by repeatedly asking for the successor.

    Examples:
        >>> N = BinaryTreeNode
        >>> tree = N(1, N(2, N(4), N(5)), N(3, N(6), N(7)))
        >>> [node.data for node in pre_order_walk(tree)]
        [1, 2, 4, 5, 3, 6, 7]
        >>> list(pre_order_walk(None))
        []
    """
    ancestors: list[BinaryTreeNode[T]] = []
    node = root
    while node is not None:
        yield node
        node = preorder_successor(node, ancestors)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
