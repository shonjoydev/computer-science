"""Admissible push/pop operation strings.

Problem
-------
A string of ``S`` (push) and ``X`` (pop) operations is *admissible* on an
initially empty stack if it never pops from an empty stack and, being made of
``n`` pushes and ``n`` pops, leaves the stack empty. Decide whether a given
string is admissible.

Solution
--------
Track the stack depth while scanning left to right: ``S`` increments it and
``X`` decrements it. The string is admissible if the depth never becomes
negative (no underflow) and is zero at the end. Only a counter is needed, not
the stack itself.

Complexity: O(n) time, O(1) space.
"""

from __future__ import annotations

__all__ = ["is_admissible"]

_VALID_OPERATIONS = frozenset("SX")


def is_admissible(operations: str) -> bool:
    """Return ``True`` if ``operations`` is an admissible push/pop string.

    Args:
        operations: A string consisting only of ``"S"`` (push) and ``"X"``
            (pop).

    Returns:
        Whether the operations never underflow and leave the stack empty.

    Raises:
        ValueError: If ``operations`` contains any character other than
            ``"S"`` or ``"X"``.

    Examples:
        >>> is_admissible("SSXXSXSX")
        True
        >>> is_admissible("SXXS")  # pops an empty stack
        False
        >>> is_admissible("SSX")  # leaves an item behind
        False
        >>> is_admissible("SAX")  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        ValueError: operations may only contain 'S' and 'X'
    """
    if not _VALID_OPERATIONS.issuperset(operations):
        raise ValueError("operations may only contain 'S' and 'X'")
    depth = 0
    for operation in operations:
        depth += 1 if operation == "S" else -1
        if depth < 0:
            return False
    return depth == 0


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
