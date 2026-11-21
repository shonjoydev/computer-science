"""Generic (N-ary) tree in first-child / next-sibling form.

Problem
-------
A node of a generic tree may have any number of children. Storing a fixed array
of child pointers wastes space, so each node keeps just two links: ``first_child``
(its leftmost child) and ``next_sibling`` (the next child of the same parent).
Every generic tree is then an ordinary binary tree in disguise.

Solution
--------
``GenericTreeNode``
    The node. ``first_child`` plays the role of ``left`` and ``next_sibling``
    that of ``right``.
``from_nested`` / ``to_nested``
    Convert between the node form and a readable nested form
    ``(data, [child, child, ...])``.
``children``
    Iterates over the children of a node by following the sibling chain.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass

__all__ = [
    "GenericTreeNode",
    "children",
    "from_nested",
    "to_nested",
]


@dataclass(eq=False, slots=True)
class GenericTreeNode:
    """A node of a generic tree in first-child / next-sibling form."""

    data: int
    first_child: GenericTreeNode | None = None
    next_sibling: GenericTreeNode | None = None


def children(node: GenericTreeNode) -> Iterator[GenericTreeNode]:
    """Yield the children of ``node`` from left to right.

    Examples:
        >>> root = from_nested((1, [(2, []), (3, []), (4, [])]))
        >>> [child.data for child in children(root)]
        [2, 3, 4]
    """
    child = node.first_child
    while child is not None:
        yield child
        child = child.next_sibling


def from_nested(nested: tuple[int, list]) -> GenericTreeNode:
    """Build a tree from ``(data, [children...])`` tuples.

    Examples:
        >>> root = from_nested((1, [(2, [(5, [])]), (3, [])]))
        >>> root.first_child.data, root.first_child.next_sibling.data
        (2, 3)
        >>> root.first_child.first_child.data
        5
    """
    data, kids = nested
    node = GenericTreeNode(data)
    previous: GenericTreeNode | None = None
    for kid in kids:
        child = from_nested(kid)
        if previous is None:
            node.first_child = child
        else:
            previous.next_sibling = child
        previous = child
    return node


def to_nested(node: GenericTreeNode) -> tuple[int, list]:
    """Return the ``(data, [children...])`` form of the tree.

    Examples:
        >>> shape = (1, [(2, [(5, [])]), (3, []), (4, [])])
        >>> to_nested(from_nested(shape)) == shape
        True
    """
    return (node.data, [to_nested(child) for child in children(node)])


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
