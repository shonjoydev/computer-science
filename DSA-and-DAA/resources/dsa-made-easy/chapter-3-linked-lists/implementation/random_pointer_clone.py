"""Clone a linked list with random pointers.

Problem
-------
Each node has a ``next`` pointer and a ``random`` pointer that may point to any
node of the list (or ``None``). Create a deep copy of the list: new nodes with
the same values whose ``next`` and ``random`` pointers refer to the new nodes.

Solutions
---------
``clone_with_hash``
    Map every original node to its copy in a hash table, then wire up the
    pointers. O(n) time, O(n) extra space.
``clone_in_place``
    Temporarily interleave each copy right after its original, set the copies'
    ``random`` pointers from their originals' neighbours, then separate the two
    lists again. O(n) time, O(1) extra space; the original list is restored.
"""

from __future__ import annotations

__all__ = ["RandomNode", "clone_in_place", "clone_with_hash"]


class RandomNode:
    """A list node with an extra ``random`` pointer."""

    __slots__ = ("data", "next", "random")

    def __init__(self, data: int = 0) -> None:
        self.data = data
        self.next: RandomNode | None = None
        self.random: RandomNode | None = None


def clone_with_hash(head: RandomNode | None) -> RandomNode | None:
    """Deep-copy the list using a hash table from originals to copies.

    Examples:
        >>> a, b = RandomNode(1), RandomNode(2)
        >>> a.next, a.random, b.random = b, b, a
        >>> copy = clone_with_hash(a)
        >>> copy is not a, copy.data, copy.next.data, copy.random is copy.next
        (True, 1, 2, True)
    """
    if head is None:
        return None
    copies: dict[int, RandomNode] = {}
    node: RandomNode | None = head
    while node is not None:
        copies[id(node)] = RandomNode(node.data)
        node = node.next
    node = head
    while node is not None:
        copy = copies[id(node)]
        copy.next = copies[id(node.next)] if node.next is not None else None
        copy.random = copies[id(node.random)] if node.random is not None else None
        node = node.next
    return copies[id(head)]


def clone_in_place(head: RandomNode | None) -> RandomNode | None:
    """Deep-copy the list without extra data structures by interleaving copies.

    Examples:
        >>> a, b = RandomNode(1), RandomNode(2)
        >>> a.next, a.random, b.random = b, b, a
        >>> copy = clone_in_place(a)
        >>> copy.next.random is copy, a.next is b
        (True, True)
    """
    if head is None:
        return None
    # Step 1: insert a copy after every original node.
    node: RandomNode | None = head
    while node is not None:
        inserted = RandomNode(node.data)
        inserted.next = node.next
        node.next = inserted
        node = inserted.next
    # Step 2: a copy's random pointer is the copy that follows its original's target.
    node = head
    while node is not None:
        twin = node.next
        assert twin is not None
        if node.random is not None:
            twin.random = node.random.next
        node = twin.next
    # Step 3: separate the two lists.
    node = head
    copy_head = head.next
    while node is not None:
        twin = node.next
        assert twin is not None
        node.next = twin.next
        twin.next = twin.next.next if twin.next is not None else None
        node = node.next
    return copy_head


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
