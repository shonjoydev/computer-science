"""Count the siblings of a node in a generic tree (Problem 40).

Problem
-------
Given a node of a generic tree in first-child / next-sibling form, count its
siblings.

Solutions
---------
A node only links to the siblings that come *after* it, so the answer depends
on what else is known:

``count_next_siblings``
    Follows ``next_sibling`` from the node. It counts the siblings to its
    right, the only ones reachable from the node alone. O(k) time for ``k``
    siblings.
``count_siblings``
    Given the node's parent as well, counts every sibling (children of the
    parent except the node itself). O(k) time.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "GenericTreeNode",
    "count_next_siblings",
    "count_siblings",
]


@dataclass(eq=False, slots=True)
class GenericTreeNode:
    """A node of a generic tree in first-child / next-sibling form."""

    data: int
    first_child: GenericTreeNode | None = None
    next_sibling: GenericTreeNode | None = None


def count_next_siblings(node: GenericTreeNode) -> int:
    """Return the number of siblings that follow ``node``.

    Examples:
        >>> c = GenericTreeNode(3)
        >>> b = GenericTreeNode(2, None, c)
        >>> a = GenericTreeNode(1, None, b)
        >>> count_next_siblings(a), count_next_siblings(b), count_next_siblings(c)
        (2, 1, 0)
    """
    count = 0
    current = node.next_sibling
    while current is not None:
        count += 1
        current = current.next_sibling
    return count


def count_siblings(parent: GenericTreeNode, node: GenericTreeNode) -> int:
    """Return the total number of siblings of ``node``, a child of ``parent``.

    Raises:
        ValueError: If ``node`` is not a child of ``parent``.

    Examples:
        >>> c = GenericTreeNode(4)
        >>> b = GenericTreeNode(3, None, c)
        >>> a = GenericTreeNode(2, None, b)
        >>> root = GenericTreeNode(1, a)
        >>> count_siblings(root, a), count_siblings(root, b), count_siblings(root, c)
        (2, 2, 2)
        >>> count_siblings(a, b)
        Traceback (most recent call last):
            ...
        ValueError: node is not a child of parent
    """
    children = 0
    found = False
    current = parent.first_child
    while current is not None:
        children += 1
        found = found or current is node
        current = current.next_sibling
    if not found:
        raise ValueError("node is not a child of parent")
    return children - 1


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
