"""Sum of all elements of a generic tree (Problem 36).

Problem
-------
Return the sum of every value in a generic (N-ary) tree stored in the first
child / next sibling form: ``first_child`` points to the leftmost child and
``next_sibling`` to the next node of the same parent.

Solution
--------
``sum_of_elements``
    ``data + sum(first_child subtree) + sum(next_sibling chain)``, evaluated
    with an explicit stack instead of recursion so trees with very many
    siblings or great depth do not hit the recursion limit. O(n) time, O(n)
    worst-case stack.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "GenericTreeNode",
    "sum_of_elements",
]


@dataclass(eq=False, slots=True)
class GenericTreeNode:
    """A node of a generic tree in first-child / next-sibling form."""

    data: int
    first_child: GenericTreeNode | None = None
    next_sibling: GenericTreeNode | None = None


def sum_of_elements(root: GenericTreeNode | None) -> int:
    """Return the sum of all values in the tree rooted at ``root``.

    Examples:
        >>> N = GenericTreeNode
        >>> tree = N(1, N(2, N(5), None), None)
        >>> tree.first_child.next_sibling = N(3, None, N(4))
        >>> sum_of_elements(tree)
        15
        >>> sum_of_elements(None)
        0
    """
    total = 0
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        total += node.data
        if node.first_child is not None:
            stack.append(node.first_child)
        if node.next_sibling is not None:
            stack.append(node.next_sibling)
    return total


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
