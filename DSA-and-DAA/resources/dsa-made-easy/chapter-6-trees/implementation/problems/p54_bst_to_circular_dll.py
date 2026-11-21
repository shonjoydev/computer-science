"""Convert a BST to a circular doubly linked list (Problems 54 and 55).

Problem
-------
Rearrange the pointers of a BST *in place* so that its nodes form a sorted
circular doubly linked list: ``left`` becomes the previous pointer, ``right``
the next pointer, the smallest node's ``left`` points to the largest and the
largest node's ``right`` points back to the smallest. Return the smallest node.

Solutions
---------
``bst_to_circular_dll`` (Problem 54)
    An iterative InOrder traversal links each node to the one visited before
    it; the list ends are joined at the end. O(n) time, O(h) stack.
``bst_to_circular_dll_divide_conquer`` (Problem 55)
    Convert the left and right subtrees into circular lists, then splice the
    node between them: ``left_list + node + right_list``. Joining two circular
    lists is O(1) because the tail is the head's ``left`` pointer. O(n) time,
    O(h) stack.
``dll_values``
    Reads the list forwards from the head, for verification.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "bst_to_circular_dll",
    "bst_to_circular_dll_divide_conquer",
    "dll_values",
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


def dll_values(head: BinaryTreeNode[T] | None) -> list[T]:
    """Return the values of a circular list, following ``right`` from ``head`` once around.

    Examples:
        >>> dll_values(None)
        []
    """
    if head is None:
        return []
    values = [head.data]
    node = head.right
    while node is not head:
        values.append(node.data)
        node = node.right
    return values


def bst_to_circular_dll(root: BinaryTreeNode[T] | None) -> BinaryTreeNode[T] | None:
    """Turn the tree into a sorted circular doubly linked list, using InOrder order.

    Examples:
        >>> N = BinaryTreeNode
        >>> head = bst_to_circular_dll(N(4, N(2, N(1), N(3)), N(5)))
        >>> dll_values(head)
        [1, 2, 3, 4, 5]
        >>> head.left.data, head.right.left is head  # circular in both directions
        (5, True)
        >>> bst_to_circular_dll(None) is None
        True
    """
    head: BinaryTreeNode[T] | None = None
    tail: BinaryTreeNode[T] | None = None
    stack: list[BinaryTreeNode[T]] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        following = node.right  # read before the pointer is reused as "next"
        if tail is None:
            head = node
        else:
            tail.right = node
            node.left = tail
        tail = node
        node = following
    if head is not None and tail is not None:
        tail.right = head
        head.left = tail
    return head


def bst_to_circular_dll_divide_conquer(
    root: BinaryTreeNode[T] | None,
) -> BinaryTreeNode[T] | None:
    """Turn the tree into a circular list by converting and splicing the two subtrees.

    Examples:
        >>> N = BinaryTreeNode
        >>> head = bst_to_circular_dll_divide_conquer(N(4, N(2, N(1), N(3)), N(5)))
        >>> dll_values(head)
        [1, 2, 3, 4, 5]
        >>> head.left.data
        5
    """

    def join(first: BinaryTreeNode[T] | None, second: BinaryTreeNode[T] | None):
        """Concatenate two circular lists in O(1) and return the head of the result."""
        if first is None:
            return second
        if second is None:
            return first
        first_tail, second_tail = first.left, second.left
        first_tail.right = second
        second.left = first_tail
        second_tail.right = first
        first.left = second_tail
        return first

    if root is None:
        return None
    left_list = bst_to_circular_dll_divide_conquer(root.left)
    right_list = bst_to_circular_dll_divide_conquer(root.right)
    root.left = root.right = root  # a one-node circular list
    return join(join(left_list, root), right_list)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
