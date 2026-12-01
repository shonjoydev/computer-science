"""Course scheduling with prerequisites (Problems 28, 29 and 30).

Problem
-------
Courses and prerequisites form a directed graph with an edge ``prerequisite -> course``.
A schedule is valid if every course comes after all its prerequisites. Assume the graph is
acyclic (a prerequisite loop makes the curriculum impossible: ``ValueError``).

* Problem 28: any number of courses may be taken in the same semester; what is the
  **minimum number of semesters**?
* Problem 29: design a schedule for a student who takes **one course per semester**.
* Problem 30: design a schedule for a student who takes **every available course** each
  semester.

Solutions
---------
``schedule_by_semester`` (Problem 30)
    Kahn's algorithm *by levels*: in semester ``k`` take all courses whose prerequisites are
    all done (in-degree 0 in what remains), remove them and decrement the in-degrees of
    their successors. O(V + E).
``minimum_semesters`` (Problem 28)
    The number of levels of that schedule, which equals **1 + the depth of the DAG** (the
    number of edges of its longest prerequisite chain): a chain of ``d`` courses
    forces ``d`` separate semesters, and the level schedule never needs more.
``schedule_one_per_semester`` (Problem 29)
    Any topological order: take the courses in that sequence. O(V + E).
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "minimum_semesters",
    "schedule_by_semester",
    "schedule_one_per_semester",
]


V = TypeVar("V", bound=Hashable)


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def schedule_by_semester(prerequisites: Mapping[V, Iterable[V]]) -> list[list[V]]:
    """Return the courses of every semester when all available courses are taken at once.

    Raises:
        ValueError: If the prerequisites contain a cycle.

    Examples:
        >>> courses = {"Math1": ["Math2", "Phys1"], "Math2": ["Calc", "Phys2"],
        ...            "Phys1": ["Phys2"], "Calc": [], "Phys2": []}
        >>> schedule_by_semester(courses)
        [['Math1'], ['Math2', 'Phys1'], ['Calc', 'Phys2']]
        >>> schedule_by_semester({"a": ["b"], "b": ["a"]})
        Traceback (most recent call last):
            ...
        ValueError: the prerequisites contain a cycle
    """
    nodes = _vertices(prerequisites)
    remaining = dict.fromkeys(nodes, 0)
    for successors in prerequisites.values():
        for v in successors:
            remaining[v] += 1
    available = [v for v in nodes if remaining[v] == 0]
    semesters: list[list[V]] = []
    taken = 0
    while available:
        semesters.append(available)
        taken += len(available)
        following: list[V] = []
        for u in available:
            for v in prerequisites.get(u, ()):
                remaining[v] -= 1
                if remaining[v] == 0:
                    following.append(v)
        available = following
    if taken != len(nodes):
        raise ValueError("the prerequisites contain a cycle")
    return semesters


def minimum_semesters(prerequisites: Mapping[V, Iterable[V]]) -> int:
    """Return the minimum number of semesters (1 + the length of the longest chain).

    Examples:
        >>> courses = {"Math1": ["Math2", "Phys1"], "Math2": ["Calc", "Phys2"],
        ...            "Phys1": ["Phys2"], "Calc": [], "Phys2": []}
        >>> minimum_semesters(courses)       # Math1 -> Math2 -> Calc: depth 2
        3
        >>> minimum_semesters({}), minimum_semesters({"only": []})
        (0, 1)
    """
    return len(schedule_by_semester(prerequisites))


def schedule_one_per_semester(prerequisites: Mapping[V, Iterable[V]]) -> list[V]:
    """Return the courses in a valid order, one per semester.

    Examples:
        >>> courses = {"Math1": ["Math2", "Phys1"], "Math2": ["Calc", "Phys2"],
        ...            "Phys1": ["Phys2"], "Calc": [], "Phys2": []}
        >>> schedule_one_per_semester(courses)
        ['Math1', 'Math2', 'Phys1', 'Calc', 'Phys2']
    """
    return [course for semester in schedule_by_semester(prerequisites) for course in semester]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
