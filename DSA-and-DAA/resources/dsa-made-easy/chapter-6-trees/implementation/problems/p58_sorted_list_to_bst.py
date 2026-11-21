"""Convert a sorted singly linked list to a balanced BST (Problems 58 and 59).

Problem
-------
Convert a singly linked list sorted in ascending order into a height-balanced
BST.

Solutions
---------
``sorted_list_to_bst_naive`` (Problem 58)
    Find the middle of the list, make it the root and recurse on both halves.
    Each recursion level walks the whole list once, so there are ``log n``
    levels of O(n) work: O(n log n) time, O(log n) stack.
``sorted_list_to_bst`` (Problem 59)
    Build the tree **bottom-up** in InOrder order. The list length is counted
    once; ``build(count)`` creates the left subtree from the first
    ``count // 2`` nodes, then consumes the next list node as the root, then
    builds the right subtree. The list is traversed exactly once: O(n) time,
    O(log n) stack.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass

__all__ = [
    "ListNode",
    "TreeNode",
    "bst_height",
    "bst_inorder",
    "list_from_values",
    "sorted_list_to_bst",
    "sorted_list_to_bst_naive",
]


@dataclass(eq=False, slots=True)
class ListNode:
    """A node of a singly linked list."""

    data: int
    next: ListNode | None = None


@dataclass(eq=False, slots=True)
class TreeNode:
    """A BST node."""

    data: int
    left: TreeNode | None = None
    right: TreeNode | None = None


def list_from_values(values: Iterable[int]) -> ListNode | None:
    """Build a singly linked list from ``values`` and return its head.

    Examples:
        >>> list_from_values([1, 2]).next.data
        2
        >>> list_from_values([]) is None
        True
    """
    head: ListNode | None = None
    for value in reversed(list(values)):
        head = ListNode(value, head)
    return head


def sorted_list_to_bst_naive(head: ListNode | None) -> TreeNode | None:
    """Build a balanced BST by repeatedly finding the middle of a list segment.

    Examples:
        >>> root = sorted_list_to_bst_naive(list_from_values(range(1, 8)))
        >>> root.data, list(bst_inorder(root))
        (4, [1, 2, 3, 4, 5, 6, 7])
    """

    def build(start: ListNode | None, end: ListNode | None) -> TreeNode | None:
        """Build from the nodes in ``[start, end)``."""
        if start is end:
            return None
        slow, fast = start, start
        while fast is not end and fast.next is not end:
            slow = slow.next
            fast = fast.next.next
        node = TreeNode(slow.data)
        node.left = build(start, slow)
        node.right = build(slow.next, end)
        return node

    return build(head, None)


def sorted_list_to_bst(head: ListNode | None) -> TreeNode | None:
    """Build a balanced BST bottom-up, visiting every list node exactly once.

    Examples:
        >>> root = sorted_list_to_bst(list_from_values(range(1, 8)))
        >>> root.data, list(bst_inorder(root))
        (4, [1, 2, 3, 4, 5, 6, 7])
        >>> bst_height(sorted_list_to_bst(list_from_values(range(100))))
        7
        >>> sorted_list_to_bst(None) is None
        True
    """
    length = 0
    node = head
    while node is not None:
        length += 1
        node = node.next

    current = head

    def build(count: int) -> TreeNode | None:
        nonlocal current
        if count <= 0:
            return None
        left = build(count // 2)
        root = TreeNode(current.data)
        current = current.next
        root.left = left
        root.right = build(count - count // 2 - 1)
        return root

    return build(length)


def bst_inorder(root: TreeNode | None) -> Iterator[int]:
    """Yield the keys of a tree in sorted order."""
    if root is not None:
        yield from bst_inorder(root.left)
        yield root.data
        yield from bst_inorder(root.right)


def bst_height(root: TreeNode | None) -> int:
    """Return the height of the tree in nodes (0 for an empty tree)."""
    if root is None:
        return 0
    return 1 + max(bst_height(root.left), bst_height(root.right))


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
