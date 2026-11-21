"""Count the children of a node in a generic tree (Problem 41).

Problem
-------
Given a node of a generic tree in first-child / next-sibling form, count its
children.

Solution
--------
``count_children``
    Move to the first child, then follow ``next_sibling`` pointers to the end
    of the chain, counting nodes. O(k) time for ``k`` children, O(1) space.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "GenericTreeNode",
    "count_children",
]


@dataclass(eq=False, slots=True)
class GenericTreeNode:
    """A node of a generic tree in first-child / next-sibling form."""

    data: int
    first_child: GenericTreeNode | None = None
    next_sibling: GenericTreeNode | None = None


def count_children(node: GenericTreeNode) -> int:
    """Return the number of children of ``node``.

    Examples:
        >>> kids = GenericTreeNode(2, None, GenericTreeNode(3, None, GenericTreeNode(4)))
        >>> count_children(GenericTreeNode(1, kids)), count_children(GenericTreeNode(9))
        (3, 0)
    """
    count = 0
    child = node.first_child
    while child is not None:
        count += 1
        child = child.next_sibling
    return count


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
