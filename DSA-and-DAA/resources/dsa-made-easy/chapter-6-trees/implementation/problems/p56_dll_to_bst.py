"""Convert a sorted doubly linked list to a balanced BST (Problem 56).

Problem
-------
Turn a sorted doubly linked list into a height-balanced binary search tree,
reusing the list nodes: ``prev`` becomes the left child and ``next`` the right
child.

Solution
--------
``dll_to_bst``
    Find the middle node with a slow and a fast pointer; it becomes the root.
    The part before it becomes the left subtree and the part after it the right
    subtree, each built the same way. Finding a middle costs O(n) per level, so
    ``T(n) = 2T(n/2) + O(n) = O(n log n)`` time, O(log n) stack.
``from_values`` / ``bst_inorder``
    Build a list from values and read a tree back InOrder, for verification.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass

__all__ = [
    "DNode",
    "bst_height",
    "bst_inorder",
    "dll_to_bst",
    "from_values",
]


@dataclass(eq=False, slots=True)
class DNode:
    """A doubly linked list node; as a tree node ``prev`` is left and ``next`` is right."""

    data: int
    prev: DNode | None = None
    next: DNode | None = None


def from_values(values: Iterable[int]) -> DNode | None:
    """Build a doubly linked list from ``values`` and return its head.

    Examples:
        >>> head = from_values([1, 2, 3])
        >>> head.next.next.prev.data
        2
        >>> from_values([]) is None
        True
    """
    head: DNode | None = None
    tail: DNode | None = None
    for value in values:
        node = DNode(value, prev=tail)
        if tail is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def dll_to_bst(head: DNode | None) -> DNode | None:
    """Convert a sorted doubly linked list into a balanced BST and return its root.

    Examples:
        >>> root = dll_to_bst(from_values(range(1, 8)))
        >>> root.data, root.prev.data, root.next.data
        (4, 2, 6)
        >>> list(bst_inorder(root))
        [1, 2, 3, 4, 5, 6, 7]
        >>> bst_height(dll_to_bst(from_values(range(1, 11))))
        4
        >>> dll_to_bst(None) is None
        True
    """
    if head is None:
        return None
    slow = fast = head
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next
    before, after = slow.prev, slow.next
    left_head = head if slow is not head else None
    if before is not None:
        before.next = None  # cut the left part off
    if after is not None:
        after.prev = None  # cut the right part off
    slow.prev = dll_to_bst(left_head)
    slow.next = dll_to_bst(after)
    return slow


def bst_inorder(root: DNode | None) -> Iterator[int]:
    """Yield the keys of a tree built from list nodes in sorted order."""
    if root is not None:
        yield from bst_inorder(root.prev)
        yield root.data
        yield from bst_inorder(root.next)


def bst_height(root: DNode | None) -> int:
    """Return the height of the tree in nodes (0 for an empty tree)."""
    if root is None:
        return 0
    return 1 + max(bst_height(root.prev), bst_height(root.next))


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
