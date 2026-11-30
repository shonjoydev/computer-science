"""All FINDs before all UNIONs (Problem 7).

Problem
-------
Explain why, if all ``FIND`` operations of a sequence of ``n`` operations are executed
before any ``UNION``, the sequence is guaranteed to take O(n) time.

Answer
------
Before the first union every element is the root of its own singleton tree, so each
``FIND`` follows **zero** parent pointers: O(1). The ``UNION`` operations come
afterwards and, as in the ADT of Section 8.8, work on **set names (roots)**: they link
one root under another in O(1) (finding the roots first would cost extra, which is why
``UNION`` is defined on roots here). So every one of the ``n`` operations costs O(1)
and the total is **O(n)**, whatever the linking rule.

(If ``UNION`` took arbitrary elements, it would call ``FIND`` itself and the bound
would depend on the balancing rule.)

``total_cost``
    Runs a sequence on a counting forest and returns the work, one unit per
    operation plus one per parent pointer followed.
``finds_then_unions``
    Builds a valid random sequence of that shape; the cost always equals the number of
    operations.
"""

from __future__ import annotations

import random
from collections.abc import Sequence

__all__ = [
    "Operation",
    "finds_then_unions",
    "total_cost",
]


Operation = tuple  # ("find", x) or ("union", root_a, root_b)


def total_cost(n: int, operations: Sequence[Operation]) -> int:
    """Run ``operations`` on ``n`` singletons and return the total work.

    One unit is charged per operation and one per parent pointer followed by a ``find``.
    A ``("union", a, b)`` makes the root ``a`` a child of the root ``b`` (O(1)).

    Raises:
        ValueError: If a union argument is not a root.

    Examples:
        >>> total_cost(4, [("find", 0), ("find", 3), ("union", 0, 1), ("union", 1, 2)])
        4
        >>> total_cost(3, [("union", 0, 1), ("union", 0, 2)])
        Traceback (most recent call last):
            ...
        ValueError: union arguments must be roots
    """
    parent = list(range(n))
    cost = 0
    for operation in operations:
        cost += 1
        if operation[0] == "find":
            x = operation[1]
            while parent[x] != x:
                x = parent[x]
                cost += 1
        else:
            _, a, b = operation
            if parent[a] != a or parent[b] != b:
                raise ValueError("union arguments must be roots")
            if a != b:
                parent[a] = b
    return cost


def finds_then_unions(n: int, finds: int, unions: int, rng: random.Random) -> list[Operation]:
    """Return ``finds`` random finds followed by ``unions`` unions of random distinct roots.

    Examples:
        >>> rng = random.Random(7)
        >>> operations = finds_then_unions(50, 30, 20, rng)
        >>> len(operations), total_cost(50, operations)
        (50, 50)
        >>> total_cost(1000, finds_then_unions(1000, 600, 399, rng))
        999
    """
    operations: list[Operation] = [("find", rng.randrange(n)) for _ in range(finds)]
    roots = list(range(n))
    for _ in range(min(unions, n - 1)):
        a, b = rng.sample(roots, 2)
        operations.append(("union", a, b))
        roots.remove(a)
    return operations


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
