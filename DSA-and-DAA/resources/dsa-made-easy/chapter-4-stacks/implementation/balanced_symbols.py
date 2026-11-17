"""Balancing of symbols.

Problem
-------
Given an expression, decide whether its brackets - (), [] and {} - are
balanced: every opening bracket is closed by the matching closing bracket,
in the correct order. All other characters are ignored.

Solution
--------
Scan the expression left to right. Push every opening bracket onto a stack.
On a closing bracket, pop the stack and verify that the popped bracket is the
matching opener. The expression is balanced if no mismatch occurs and the
stack is empty at the end.

Complexity: O(n) time, O(n) space.
"""

from __future__ import annotations

__all__ = ["is_balanced"]

_CLOSING_TO_OPENING = {")": "(", "]": "[", "}": "{"}
_OPENING = frozenset(_CLOSING_TO_OPENING.values())


def is_balanced(expression: str) -> bool:
    """Return True if all brackets in expression are balanced.

    Args:
        expression: Text that may contain (), [] and {}.

    Returns:
        Whether every bracket is properly opened, closed and nested.

    Examples:
        >>> is_balanced("([A+B]+{C-D})")
        True
        >>> is_balanced("([)]")
        False
        >>> is_balanced("((")
        False
        >>> is_balanced("A + B")
        True
        >>> is_balanced(")")
        False
        >>> is_balanced("")
        True
        >>> is_balanced("{[()]}")
        True
    """
    stack: list[str] = []

    for char in expression:
        if char in _OPENING:
            stack.append(char)
        elif char in _CLOSING_TO_OPENING and (
            not stack or stack.pop() != _CLOSING_TO_OPENING[char]
        ):
            return False

    return not stack


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
