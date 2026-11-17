"""Palindrome check for a sequence with a middle marker.

Problem
-------
A sequence of characters contains exactly one special *marker* character
(``"X"`` by default) that denotes its middle, for example ``"abXba"``.
Decide whether the sequence is a palindrome, that is, whether the characters
after the marker are the characters before it in reverse order.

Solutions
---------
``is_marked_palindrome_two_pointers``
    Walk two indices inward from both ends, comparing characters.
    O(n) time, O(1) extra space.
``is_marked_palindrome_stack``
    Push characters until the marker is reached, then pop one stacked
    character for every character that follows the marker and compare.
    O(n) time, O(n) extra space; works in a single pass over a stream.

Both solutions require exactly one marker and agree on every valid input.
"""

from __future__ import annotations

from collections.abc import Sequence

__all__ = ["is_marked_palindrome_stack", "is_marked_palindrome_two_pointers"]


def _require_single_marker(text: Sequence[str], marker: str) -> None:
    """Validate that ``marker`` is one character occurring exactly once."""
    if len(marker) != 1:
        raise ValueError("marker must be a single character")
    if text.count(marker) != 1:
        raise ValueError(f"text must contain exactly one marker {marker!r}")


def is_marked_palindrome_two_pointers(text: Sequence[str], marker: str = "X") -> bool:
    """Check the marked palindrome by comparing characters from both ends.

    Args:
        text: Sequence of characters containing exactly one ``marker``.
        marker: The character that denotes the middle.

    Returns:
        ``True`` if the sequence reads the same forwards and backwards.

    Raises:
        ValueError: If ``text`` does not contain exactly one ``marker``.

    Examples:
        >>> is_marked_palindrome_two_pointers("abXba")
        True
        >>> is_marked_palindrome_two_pointers("abXab")
        False
    """
    _require_single_marker(text, marker)
    left, right = 0, len(text) - 1
    while left < right and text[left] == text[right]:
        left += 1
        right -= 1
    return left >= right


def is_marked_palindrome_stack(text: Sequence[str], marker: str = "X") -> bool:
    """Check the marked palindrome using a stack.

    Args:
        text: Sequence of characters containing exactly one ``marker``.
        marker: The character that denotes the middle.

    Returns:
        ``True`` if the characters after the marker mirror those before it.

    Raises:
        ValueError: If ``text`` does not contain exactly one ``marker``.

    Examples:
        >>> is_marked_palindrome_stack("abXba")
        True
        >>> is_marked_palindrome_stack("abXbb")
        False
        >>> is_marked_palindrome_stack("aXaa")
        False
    """
    _require_single_marker(text, marker)
    stack: list[str] = []
    index = 0
    while text[index] != marker:
        stack.append(text[index])
        index += 1
    for char in text[index + 1 :]:
        if not stack or stack.pop() != char:
            return False
    return not stack


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
