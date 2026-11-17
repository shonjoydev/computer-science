"""Recursively remove adjacent duplicates.

Problem
-------
Given a string, repeatedly remove the leftmost run of two or more identical
adjacent characters until no adjacent duplicates remain. Removal can expose
new duplicates. For example ``"careermonk"`` becomes ``"camonk"``: removing
``"ee"`` leaves ``"carrmonk"``, and removing ``"rr"`` leaves ``"camonk"``.

Runs are removed left to right, so the result can differ from deleting every
run of the original string at once: in ``"bccbb"`` removing ``"cc"`` joins the
first ``"b"`` to ``"bb"``, forming a run of three, so the result is ``""``.

Solution
--------
Simulate the repeated removal with a stack of surviving characters. If the
next character equals the stack top, skip the entire run of that character and
pop the top as well; otherwise push the character. Popping the top exposes the
previous survivor, so cascading removals are handled naturally.

Complexity: O(n) time, O(n) space.
"""

from __future__ import annotations

__all__ = ["remove_adjacent_duplicates"]


def remove_adjacent_duplicates(text: str) -> str:
    """Remove adjacent duplicate characters from ``text``, recursively.

    Args:
        text: The input string.

    Returns:
        ``text`` with runs of identical adjacent characters removed, leftmost
        first, until no adjacent duplicates remain.

    Examples:
        >>> remove_adjacent_duplicates("careermonk")
        'camonk'
        >>> remove_adjacent_duplicates("abba")
        ''
        >>> remove_adjacent_duplicates("aaab")
        'b'
        >>> remove_adjacent_duplicates("bccbb")
        ''
        >>> remove_adjacent_duplicates("abc")
        'abc'
    """
    survivors: list[str] = []
    index = 0
    while index < len(text):
        char = text[index]
        if survivors and survivors[-1] == char:
            while index < len(text) and text[index] == char:
                index += 1
            survivors.pop()
        else:
            survivors.append(char)
            index += 1
    return "".join(survivors)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
