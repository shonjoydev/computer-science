"""Do two BSTs hold the same elements? (Problems 69 and 70).

Problem
-------
Check whether two BSTs contain exactly the same set of keys, regardless of
their shapes (the insertion order may differ). For example, the BSTs built
from ``10 5 20 15 30`` and ``10 20 15 30 5`` hold the same keys, whereas
``10 5 20 15 30`` and ``10 15 30 20 6`` do not.

Solutions
---------
``same_elements_hash`` (Problem 69)
    Put the keys of the first tree in a hash set, then remove the keys of the
    second one; the trees agree when nothing is missing and nothing is left
    over. O(m + n) time, O(m) space.
``same_elements_parallel`` (Problem 70)
    Run an InOrder traversal of both trees in lock step; both produce their
    keys sorted, so the sequences must match element by element, and the walk
    stops at the first difference. O(m + n) time, O(h1 + h2) space for the two
    traversal stacks.
"""

from __future__ import annotations

from collections.abc import Iterator
from itertools import zip_longest
from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "same_elements_hash",
    "same_elements_parallel",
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


def _in_order(root: BinaryTreeNode[int] | None) -> Iterator[int]:
    """Lazily yield the keys in sorted order with an explicit stack."""
    stack: list[BinaryTreeNode[int]] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        yield node.data
        node = node.right


def same_elements_hash(
    first: BinaryTreeNode[int] | None, second: BinaryTreeNode[int] | None
) -> bool:
    """Return ``True`` if both trees hold the same set of keys (hash set).

    Examples:
        >>> N = BinaryTreeNode
        >>> a = N(10, N(5), N(20, N(15), N(30)))
        >>> b = N(10, N(5), N(20, N(15), N(30)))
        >>> same_elements_hash(a, b)
        True
        >>> c = N(10, N(6), N(20, N(15), N(30)))
        >>> same_elements_hash(a, c)
        False
        >>> same_elements_hash(None, None), same_elements_hash(a, None)
        (True, False)
    """
    remaining = set(_in_order(first))
    for key in _in_order(second):
        if key not in remaining:
            return False
        remaining.discard(key)
    return not remaining


def same_elements_parallel(
    first: BinaryTreeNode[int] | None, second: BinaryTreeNode[int] | None
) -> bool:
    """Return ``True`` if both trees hold the same keys, comparing InOrder walks in lock step.

    Examples:
        >>> N = BinaryTreeNode
        >>> a = N(10, N(5), N(20, N(15), N(30)))
        >>> b = N(15, N(10, N(5)), N(30, N(20)))  # same keys, different shape
        >>> same_elements_parallel(a, b)
        True
        >>> same_elements_parallel(a, N(10, N(5), N(20, N(15))))
        False
        >>> same_elements_parallel(None, None)
        True
    """
    missing = object()
    pairs = zip_longest(_in_order(first), _in_order(second), fillvalue=missing)
    return all(x == y for x, y in pairs)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
