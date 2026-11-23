"""Heaps whose traversal is sorted (Problems 2, 3, 4 and 5).

Problem
-------
Does a heap with seven distinct elements exist whose

* Problem 2: PreOrder traversal lists the elements in ascending order (min-heap)?
* Problem 3: PreOrder traversal lists the elements in descending order (max-heap)?
* Problem 4: InOrder traversal lists the elements in sorted order (min- or max-heap)?
* Problem 5: PostOrder traversal lists the elements in sorted order (min- or max-heap)?

Answers
-------
Problem 2: **yes**, for example the min-heap ``[1, 2, 5, 3, 4, 6, 7]`` has the
PreOrder ``1 2 3 4 5 6 7``. Problem 3: **yes**, mirror it with a max-heap.
Problem 4: **no**. The root is the overall minimum (maximum), yet an InOrder
walk visits the left subtree first and the right subtree last, so with at least
three elements the root can be neither first nor last. Problem 5: **yes**; the
root is visited *last*, which fits the maximum of a max-heap (ascending order) and
the minimum of a min-heap (descending order).

Solutions
---------
``preorder`` / ``inorder`` / ``postorder``
    The three traversals of a heap stored as a level order array.
``is_min_heap`` / ``is_max_heap``
    Heap-order checks.
``find_heap_with_sorted_traversal``
    Decides any of the questions by brute force: it tries every arrangement of
    ``1..n`` (``n <= 8``), keeps those that are heaps and returns the first whose
    traversal is sorted, or ``None``. O(n! * n).
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from itertools import permutations
from typing import Literal, TypeVar

__all__ = [
    "Traversal",
    "find_heap_with_sorted_traversal",
    "inorder",
    "is_max_heap",
    "is_min_heap",
    "postorder",
    "preorder",
]


T = TypeVar("T")


Traversal = Literal["preorder", "inorder", "postorder"]


def preorder(heap: Sequence[T]) -> list[T]:
    """Return the PreOrder traversal (root, left, right) of an array-form heap.

    Examples:
        >>> preorder([1, 2, 5, 3, 4, 6, 7])
        [1, 2, 3, 4, 5, 6, 7]
    """
    out: list[T] = []

    def visit(i: int) -> None:
        if i < len(heap):
            out.append(heap[i])
            visit(2 * i + 1)
            visit(2 * i + 2)

    visit(0)
    return out


def inorder(heap: Sequence[T]) -> list[T]:
    """Return the InOrder traversal (left, root, right) of an array-form heap.

    Examples:
        >>> inorder([1, 2, 3])
        [2, 1, 3]
    """
    out: list[T] = []

    def visit(i: int) -> None:
        if i < len(heap):
            visit(2 * i + 1)
            out.append(heap[i])
            visit(2 * i + 2)

    visit(0)
    return out


def postorder(heap: Sequence[T]) -> list[T]:
    """Return the PostOrder traversal (left, right, root) of an array-form heap.

    Examples:
        >>> postorder([1, 2, 3])
        [2, 3, 1]
    """
    out: list[T] = []

    def visit(i: int) -> None:
        if i < len(heap):
            visit(2 * i + 1)
            visit(2 * i + 2)
            out.append(heap[i])

    visit(0)
    return out


def is_min_heap(array: Sequence[int]) -> bool:
    """Return ``True`` if every element is at least as large as its parent."""
    return all(array[(i - 1) // 2] <= array[i] for i in range(1, len(array)))


def is_max_heap(array: Sequence[int]) -> bool:
    """Return ``True`` if every element is at most as large as its parent."""
    return all(array[(i - 1) // 2] >= array[i] for i in range(1, len(array)))


_TRAVERSALS: dict[str, Callable[[Sequence[int]], list[int]]] = {
    "preorder": preorder,
    "inorder": inorder,
    "postorder": postorder,
}


def find_heap_with_sorted_traversal(
    n: int, traversal: Traversal, *, max_heap: bool, ascending: bool
) -> list[int] | None:
    """Find a heap of ``1..n`` whose traversal is sorted, or return ``None``.

    Args:
        n: Number of elements; at most 8 (the search tries all ``n!`` arrays).
        traversal: ``"preorder"``, ``"inorder"`` or ``"postorder"``.
        max_heap: Search max-heaps if ``True``, min-heaps otherwise.
        ascending: Require ascending order if ``True``, descending otherwise.

    Returns:
        The heap in array (level order) form, or ``None`` if none exists.

    Raises:
        ValueError: If ``n`` is negative or larger than 8.

    Examples:
        >>> find_heap_with_sorted_traversal(7, "preorder", max_heap=False, ascending=True)
        [1, 2, 5, 3, 4, 6, 7]
        >>> find_heap_with_sorted_traversal(7, "inorder", max_heap=False, ascending=True) is None
        True
    """
    if not 0 <= n <= 8:
        raise ValueError("n must be between 0 and 8")
    walk = _TRAVERSALS[traversal]
    for arrangement in permutations(range(1, n + 1)):
        heap = list(arrangement)
        if not (is_max_heap(heap) if max_heap else is_min_heap(heap)):
            continue
        sequence = walk(heap)
        if sequence == sorted(sequence, reverse=not ascending):
            return heap
    return None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
