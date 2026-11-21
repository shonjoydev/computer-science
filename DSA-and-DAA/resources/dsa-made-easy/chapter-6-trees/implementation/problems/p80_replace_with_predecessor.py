"""Replace the second field with the InOrder predecessor (Problems 80 and 81).

Problem
-------
Every node of a BST holds two fields: its key ``data`` and a second field
``aux`` (initially the number of nodes below it). Convert the tree *in place*
so that every node's ``aux`` holds the key of its InOrder predecessor, the
previous key in sorted order (``None`` for the smallest key). The nodes keep
their positions.

For the keys ``6, 4, 9, 2, 5, 7, 8`` the sorted order is
``2 4 5 6 7 8 9`` and the new ``aux`` values are ``None 2 4 5 6 7 8``.

Solutions
---------
``replace_level_order`` (Problem 80)
    Level order traversal; for each node the predecessor is found with a search
    from the root that remembers the last node where it went right. Each search
    is O(h), so O(n log n) time on a balanced tree, with O(w) queue space.
    (Taking the maximum of the left subtree, as one might for a node that has
    a left subtree, is not enough: a node without a left child takes its
    predecessor from an ancestor.)
``replace_in_order`` (Problem 81)
    One iterative InOrder traversal that remembers the previously visited key.
    O(n) time, O(h) stack.
``with_subtree_counts``
    Builds the starting tree from keys and fills ``aux`` with the number of
    nodes in each node's subtrees (descendants).
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable, Iterator
from dataclasses import dataclass

__all__ = [
    "PairNode",
    "pairs_in_order",
    "replace_in_order",
    "replace_level_order",
    "with_subtree_counts",
]


@dataclass(eq=False, slots=True)
class PairNode:
    """A BST node with a key and a second field (a count first, later a key)."""

    data: int
    aux: int | None = None
    left: PairNode | None = None
    right: PairNode | None = None


def _insert(root: PairNode, key: int) -> None:
    """Insert ``key`` into the BST rooted at ``root``; duplicates are ignored."""
    node = root
    while True:
        if key == node.data:
            return
        side = "left" if key < node.data else "right"
        child = getattr(node, side)
        if child is None:
            setattr(node, side, PairNode(key))
            return
        node = child


def with_subtree_counts(keys: Iterable[int]) -> PairNode | None:
    """Build a BST from ``keys`` and set ``aux`` to the number of descendants.

    Examples:
        >>> root = with_subtree_counts([6, 4, 9, 2, 5, 7, 8])
        >>> root.data, root.aux, root.left.aux, root.right.aux
        (6, 6, 2, 2)
    """
    root: PairNode | None = None
    for key in keys:
        if root is None:
            root = PairNode(key)
        else:
            _insert(root, key)

    def count(node: PairNode | None) -> int:
        if node is None:
            return -1
        node.aux = count(node.left) + count(node.right) + 2
        return node.aux

    count(root)
    return root


def _predecessor_key(root: PairNode, key: int) -> int | None:
    best: int | None = None
    node: PairNode | None = root
    while node is not None:
        if key <= node.data:
            node = node.left
        else:
            best = node.data
            node = node.right
    return best


def replace_level_order(root: PairNode | None) -> None:
    """Set ``aux`` to the predecessor's key using a level order walk (Problem 80).

    Examples:
        >>> root = with_subtree_counts([6, 4, 9, 2, 5, 7, 8])
        >>> replace_level_order(root)
        >>> list(pairs_in_order(root))
        [(2, None), (4, 2), (5, 4), (6, 5), (7, 6), (8, 7), (9, 8)]
        >>> replace_level_order(None)
    """
    if root is None:
        return
    queue: deque[PairNode] = deque([root])
    while queue:
        node = queue.popleft()
        node.aux = _predecessor_key(root, node.data)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)


def replace_in_order(root: PairNode | None) -> None:
    """Set ``aux`` to the predecessor's key with one InOrder traversal (Problem 81).

    Examples:
        >>> root = with_subtree_counts([6, 4, 9, 2, 5, 7, 8])
        >>> replace_in_order(root)
        >>> list(pairs_in_order(root))
        [(2, None), (4, 2), (5, 4), (6, 5), (7, 6), (8, 7), (9, 8)]
    """
    previous: int | None = None
    stack: list[PairNode] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        node.aux = previous
        previous = node.data
        node = node.right


def pairs_in_order(root: PairNode | None) -> Iterator[tuple[int, int | None]]:
    """Yield ``(data, aux)`` for every node in InOrder."""
    if root is not None:
        yield from pairs_in_order(root.left)
        yield (root.data, root.aux)
        yield from pairs_in_order(root.right)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
