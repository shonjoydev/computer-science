"""Union and intersection of two BSTs (Problems 62, 63 and 64).

Problem
-------
Given two BSTs with ``m`` and ``n`` keys, compute the union and the intersection
of their key sets, in sorted order.

Solutions
---------
``union_with_parents`` / ``intersection_with_parents`` (Problem 62)
    Nodes have parent pointers, so the InOrder successor of any node can be
    found without a stack. Walking both trees with successors is exactly the
    merge step of merge sort. O(m + n) time, O(1) extra space.
``union_via_lists`` / ``intersection_via_lists`` (Problem 63)
    Without parent pointers, flatten each tree into a sorted list with an
    iterative InOrder traversal and merge the lists. O(m + n) time and space.
    ``balanced_bst_from_sorted`` can turn a merged list back into a balanced
    BST, also in O(m + n).
``union_hash`` / ``intersection_hash`` (Problem 64)
    Store the keys of one tree in a hash set while traversing it, then
    traverse the other. The intersection is O(m + n) time, O(min(m, n)) space,
    and comes out sorted (it follows the InOrder of one tree); the union
    must be sorted afterwards, O((m + n) log(m + n)).
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass

__all__ = [
    "BSTNode",
    "balanced_bst_from_sorted",
    "insert",
    "intersection_hash",
    "intersection_via_lists",
    "intersection_with_parents",
    "union_hash",
    "union_via_lists",
    "union_with_parents",
]


@dataclass(eq=False, slots=True)
class BSTNode:
    """A BST node with an optional ``parent`` pointer (set by :func:`insert`)."""

    data: int
    left: BSTNode | None = None
    right: BSTNode | None = None
    parent: BSTNode | None = None


def insert(root: BSTNode | None, key: int) -> BSTNode:
    """Insert ``key`` (ignored if present), set parent pointers and return the root.

    Examples:
        >>> root = None
        >>> for key in (5, 3, 8, 3):
        ...     root = insert(root, key)
        >>> root.data, root.left.data, root.right.data, root.left.parent is root
        (5, 3, 8, True)
    """
    if root is None:
        return BSTNode(key)
    node = root
    while True:
        if key == node.data:
            return root
        side = "left" if key < node.data else "right"
        child = getattr(node, side)
        if child is None:
            setattr(node, side, BSTNode(key, parent=node))
            return root
        node = child


def _leftmost(node: BSTNode) -> BSTNode:
    while node.left is not None:
        node = node.left
    return node


def _successor(node: BSTNode) -> BSTNode | None:
    """InOrder successor using parent pointers (O(h), no stack)."""
    if node.right is not None:
        return _leftmost(node.right)
    while node.parent is not None and node is node.parent.right:
        node = node.parent
    return node.parent


def _keys_with_parents(root: BSTNode | None) -> Iterator[int]:
    node = _leftmost(root) if root is not None else None
    while node is not None:
        yield node.data
        node = _successor(node)


def _keys_with_stack(root: BSTNode | None) -> list[int]:
    keys: list[int] = []
    stack: list[BSTNode] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        keys.append(node.data)
        node = node.right
    return keys


def _merge(
    first: Iterator[int] | list[int], second: Iterator[int] | list[int], keep_union: bool
) -> list[int]:
    """Merge two sorted key streams into their union or intersection."""
    a, b = iter(first), iter(second)
    x, y = next(a, None), next(b, None)
    result: list[int] = []
    while x is not None or y is not None:
        if y is None or (x is not None and x < y):
            if keep_union:
                result.append(x)
            x = next(a, None)
        elif x is None or y < x:
            if keep_union:
                result.append(y)
            y = next(b, None)
        else:  # equal keys belong to both sets
            result.append(x)
            x, y = next(a, None), next(b, None)
    return result


def union_with_parents(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    """Return the sorted union, merging InOrder successor walks (Problem 62).

    Examples:
        >>> a = b = None
        >>> for key in (10, 5, 20, 15, 30):
        ...     a = insert(a, key)
        >>> for key in (20, 25, 5, 3):
        ...     b = insert(b, key)
        >>> union_with_parents(a, b)
        [3, 5, 10, 15, 20, 25, 30]
        >>> union_with_parents(None, None)
        []
    """
    return _merge(_keys_with_parents(first), _keys_with_parents(second), keep_union=True)


def intersection_with_parents(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    """Return the sorted intersection using successor walks (Problem 62).

    Examples:
        >>> a = b = None
        >>> for key in (10, 5, 20, 15, 30):
        ...     a = insert(a, key)
        >>> for key in (20, 25, 5, 3):
        ...     b = insert(b, key)
        >>> intersection_with_parents(a, b)
        [5, 20]
    """
    return _merge(_keys_with_parents(first), _keys_with_parents(second), keep_union=False)


def union_via_lists(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    """Return the sorted union by flattening both trees to lists (Problem 63).

    Examples:
        >>> a = b = None
        >>> for key in (2, 1, 3):
        ...     a = insert(a, key)
        >>> for key in (3, 4):
        ...     b = insert(b, key)
        >>> union_via_lists(a, b)
        [1, 2, 3, 4]
    """
    return _merge(_keys_with_stack(first), _keys_with_stack(second), keep_union=True)


def intersection_via_lists(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    """Return the sorted intersection by flattening both trees to lists (Problem 63).

    Examples:
        >>> a = b = None
        >>> for key in (2, 1, 3):
        ...     a = insert(a, key)
        >>> for key in (3, 4, 1):
        ...     b = insert(b, key)
        >>> intersection_via_lists(a, b)
        [1, 3]
    """
    return _merge(_keys_with_stack(first), _keys_with_stack(second), keep_union=False)


def balanced_bst_from_sorted(keys: list[int]) -> BSTNode | None:
    """Build a balanced BST (with parent pointers) from sorted distinct keys.

    Examples:
        >>> root = balanced_bst_from_sorted([1, 2, 3, 4, 5])
        >>> root.data, _keys_with_stack(root)
        (3, [1, 2, 3, 4, 5])
    """

    def build(low: int, high: int, parent: BSTNode | None) -> BSTNode | None:
        if low > high:
            return None
        middle = (low + high) // 2
        node = BSTNode(keys[middle], parent=parent)
        node.left = build(low, middle - 1, node)
        node.right = build(middle + 1, high, node)
        return node

    return build(0, len(keys) - 1, None)


def intersection_hash(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    """Return the sorted intersection using a hash set (Problem 64).

    Examples:
        >>> a = b = None
        >>> for key in (10, 5, 20):
        ...     a = insert(a, key)
        >>> for key in (20, 7, 5):
        ...     b = insert(b, key)
        >>> intersection_hash(a, b)
        [5, 20]
    """
    seen = set(_keys_with_stack(first))
    return [key for key in _keys_with_stack(second) if key in seen]


def union_hash(first: BSTNode | None, second: BSTNode | None) -> list[int]:
    """Return the sorted union using a hash set (Problem 64).

    Examples:
        >>> a = b = None
        >>> for key in (10, 5, 20):
        ...     a = insert(a, key)
        >>> for key in (20, 7, 5):
        ...     b = insert(b, key)
        >>> union_hash(a, b)
        [5, 7, 10, 20]
    """
    return sorted(set(_keys_with_stack(first)) | set(_keys_with_stack(second)))


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
