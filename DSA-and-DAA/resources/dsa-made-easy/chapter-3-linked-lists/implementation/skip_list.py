import random


class Node:
    """A single node in a skip list.

    A node has a random height (`level`). At each of its levels it keeps:
        forward[i] - the next node that also reaches level i (or None)
        span[i]    - how many level-0 steps that forward link jumps over

    The spans are what make the list *indexable*: you can find the i-th
    node by adding up spans while descending, in O(log n) expected time.
    """

    __slots__ = ("data", "forward", "span")

    def __init__(self, data, level):
        self.data = data
        self.forward = [None] * level
        self.span = [0] * level


class SkipList:
    """An indexable skip list: a linked list with express lanes.

    Level 0 is an ordinary sorted-or-not linked list holding every value.
    Each higher level is a random sparser "express lane" (a node is promoted
    with probability P = 1/2), so searching skips over many nodes at once.

    Because every forward link stores its span, the structure supports the
    same positional API as the other lists here in O(log n) expected time.
    If you keep values sorted (use `insert_sorted`), it also works as a
    classic ordered skip list with O(log n) `find_sorted`.

    1. Direct methods   - dedicated pointer logic for the head/tail:
         insert_at_beginning, insert_at_end,
         delete_at_beginning, delete_at_end
    2. Positional methods - thin wrappers over insert_at / delete_at:
         insert_at_beginning_via_position, insert_at_end_via_position,
         delete_at_beginning_via_position, delete_at_end_via_position

    `insert_at` and `delete_at` do not depend on the direct methods, and the
    direct methods do not depend on them. (All of them share the two small
    private helpers `_link` / `_unlink` that do the actual pointer surgery.)
    `delete_list` (alias `clear`) empties the whole list. Positions are 0-based.

    Spans in detail: the header node has rank 0, the node at index i has
    rank i + 1, and a missing forward link is treated as pointing at a
    virtual end node of rank size + 1.

    Complexity (n = number of nodes; "expected" = averaged over the random
    heights, so it does not depend on the input; the worst case is O(n)
    with vanishing probability; extra space is auxiliary space):

        Operation                          Time              Space
        ---------------------------------  ----------------  -----
        insert_at / delete_at / get        O(log n) expected O(1)*
        insert_at_beginning                O(log n) expected O(1)*
        insert_at_end                      O(log n) expected O(1)*
        delete_at_beginning                O(log n) expected O(1)*
        delete_at_end                      O(log n) expected O(1)*
        insert_sorted / find_sorted        O(log n) expected O(1)*
        *_via_position variants            same as the method they call
        delete_list / clear                O(n)              O(1)
        len(list)                          O(1)              O(1)
        iteration / str(list)              O(n)              O(1) / O(n)

        * the "update" arrays have a fixed length MAX_LEVEL, i.e. constant.

    Every insert allocates one new node with about 2 forward links on
    average (1 + 1/2 + 1/4 + ...), so the list itself uses O(n) expected
    space in total; the "Space" column counts only extra working memory.
    """

    MAX_LEVEL = 32  # enough for about 2**32 nodes at P = 1/2
    P = 0.5

    def __init__(self, seed=None):
        """Create an empty list. Pass `seed` for reproducible node heights."""
        self._rng = random.Random(seed)
        self.head = Node(None, self.MAX_LEVEL)  # header: never holds a value
        self.head.span = [1] * self.MAX_LEVEL  # empty list: virtual end is rank 1
        self.level = 1  # number of levels currently in use
        self.size = 0

    # ================= internal helpers =================

    def _random_level(self):
        """Flip coins to pick a height in 1..MAX_LEVEL. Expected O(1)."""
        level = 1
        while level < self.MAX_LEVEL and self._rng.random() < self.P:
            level += 1
        return level

    def _predecessors(self, index):
        """Find, on every level, the last node strictly before index `index`.

        Returns (update, rank_at): update[i] is that node, rank_at[i] its rank.
        Time: O(log n) expected. Space: O(1) (fixed-size arrays).
        """
        update = [self.head] * self.MAX_LEVEL
        rank_at = [0] * self.MAX_LEVEL
        node, rank = self.head, 0
        for i in range(self.level - 1, -1, -1):
            while node.forward[i] is not None and rank + node.span[i] <= index:
                rank += node.span[i]
                node = node.forward[i]
            update[i] = node
            rank_at[i] = rank
        return update, rank_at

    def _link(self, data, index, update, rank_at):
        """Splice a new node in at `index`, given its predecessors per level.

        Time: O(log n) expected. Space: O(1).
        """
        level = self._random_level()
        if level > self.level:  # new top levels start out empty
            for i in range(self.level, level):
                update[i] = self.head
                rank_at[i] = 0
                self.head.span[i] = self.size + 1
            self.level = level

        node = Node(data, level)
        for i in range(level):
            prev = update[i]
            node.forward[i] = prev.forward[i]
            prev.forward[i] = node
            node.span[i] = rank_at[i] + prev.span[i] - index
            prev.span[i] = index + 1 - rank_at[i]

        for i in range(level, self.level):  # higher links now jump over the new node
            update[i].span[i] += 1
        self.size += 1

    def _unlink(self, target, update):
        """Splice out `target`, given its predecessors per level; return its data.

        Time: O(log n) expected. Space: O(1).
        """
        for i in range(self.level):
            prev = update[i]
            if prev.forward[i] is target:
                prev.span[i] += target.span[i] - 1
                prev.forward[i] = target.forward[i]
            else:  # this link jumps over the target: it just got shorter
                prev.span[i] -= 1

        while self.level > 1 and self.head.forward[self.level - 1] is None:
            self.level -= 1  # drop empty top levels
        self.size -= 1
        return target.data

    # ================= core positional operations =================

    def insert_at(self, position, data):
        """Insert `data` so it lands at index `position` (0-based).

        `position == size` appends at the tail. Raises IndexError if
        position is negative or greater than size.

        Time:  O(log n) expected (descend using spans).
        Space: O(1) - only one new node and fixed-size arrays.
        """
        if position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size})")

        update, rank_at = self._predecessors(position)
        self._link(data, position, update, rank_at)

    def delete_at(self, position):
        """Remove and return the value at index `position` (0-based).

        Raises IndexError if the list is empty, or position is negative
        or greater than or equal to size.

        Time:  O(log n) expected. Space: O(1).
        """
        if self.size == 0:
            raise IndexError(f"Position {position} out of range (list is empty)")

        if position < 0 or position >= self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size - 1})")

        update, _ = self._predecessors(position)
        return self._unlink(update[0].forward[0], update)

    def get(self, position):
        """Return the value at index `position` (0-based) without removing it.

        Raises IndexError if position is negative or >= size.

        Time:  O(log n) expected. Space: O(1).
        """
        if position < 0 or position >= self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size - 1})")

        target_rank = position + 1
        node, rank = self.head, 0
        for i in range(self.level - 1, -1, -1):
            while node.forward[i] is not None and rank + node.span[i] <= target_rank:
                rank += node.span[i]
                node = node.forward[i]
            if rank == target_rank:
                break
        return node.data

    __getitem__ = get  # list-style indexing: sl[3]

    # ================= type 1: direct beginning / end =================

    def insert_at_beginning(self, data):
        """Insert `data` at the head.

        The predecessor on every level is simply the header node.

        Time: O(log n) expected (only the new node's few levels are rewired,
        plus a pass over the higher levels to bump their spans). Space: O(1).
        """
        update = [self.head] * self.MAX_LEVEL
        rank_at = [0] * self.MAX_LEVEL
        self._link(data, 0, update, rank_at)

    def insert_at_end(self, data):
        """Insert `data` at the tail.

        Walks right as far as possible on each level, top to bottom.

        Time: O(log n) expected. Space: O(1).
        """
        update = [self.head] * self.MAX_LEVEL
        rank_at = [0] * self.MAX_LEVEL
        node, rank = self.head, 0
        for i in range(self.level - 1, -1, -1):
            while node.forward[i] is not None:
                rank += node.span[i]
                node = node.forward[i]
            update[i] = node
            rank_at[i] = rank
        self._link(data, self.size, update, rank_at)

    def delete_at_beginning(self):
        """Remove and return the head value. Raises IndexError if empty.

        Time: O(log n) expected (one pass over the levels). Space: O(1).
        """
        target = self.head.forward[0]
        if target is None:
            raise IndexError("Cannot delete from an empty list")
        update = [self.head] * self.MAX_LEVEL
        return self._unlink(target, update)

    def delete_at_end(self):
        """Remove and return the tail value.

        Raises IndexError if the list is empty.

        Time: O(log n) expected - one descent finds the tail, a second finds
        its predecessor on each level. Space: O(1).
        """
        if self.size == 0:
            raise IndexError("Cannot delete from an empty list")

        node = self.head
        for i in range(self.level - 1, -1, -1):
            while node.forward[i] is not None:
                node = node.forward[i]
        target = node  # the last node

        update = [self.head] * self.MAX_LEVEL
        node = self.head
        for i in range(self.level - 1, -1, -1):
            while node.forward[i] is not None and node.forward[i] is not target:
                node = node.forward[i]
            update[i] = node
        return self._unlink(target, update)

    # ============ type 2: beginning / end built on insert_at / delete_at ============

    def insert_at_beginning_via_position(self, data):
        """Insert `data` at the head using insert_at(0, ...).

        Time: O(log n) expected. Space: O(1).
        """
        self.insert_at(0, data)

    def insert_at_end_via_position(self, data):
        """Insert `data` at the tail using insert_at(size, ...).

        Time: O(log n) expected. Space: O(1).
        """
        self.insert_at(self.size, data)

    def delete_at_beginning_via_position(self):
        """Remove and return the head value using delete_at(0).

        Time: O(log n) expected. Space: O(1).
        """
        return self.delete_at(0)

    def delete_at_end_via_position(self):
        """Remove and return the tail value using delete_at(size - 1).

        Time: O(log n) expected. Space: O(1).
        """
        return self.delete_at(self.size - 1)

    # ================= sorted (classic skip list) operations =================

    def insert_sorted(self, data):
        """Insert `data` keeping the list in ascending order.

        Equal values go after existing equal ones (stable). Only meaningful
        if every value was added with insert_sorted (or is otherwise sorted)
        and values are mutually comparable.

        Time:  O(log n) expected. Space: O(1).
        """
        update = [self.head] * self.MAX_LEVEL
        rank_at = [0] * self.MAX_LEVEL
        node, rank = self.head, 0
        for i in range(self.level - 1, -1, -1):
            while node.forward[i] is not None and node.forward[i].data <= data:
                rank += node.span[i]
                node = node.forward[i]
            update[i] = node
            rank_at[i] = rank
        # `rank` nodes are <= data, so the new node's index is `rank`.
        self._link(data, rank, update, rank_at)

    def find_sorted(self, data):
        """Return the index of the first node equal to `data`, or -1.

        Requires the list to be sorted ascending (see insert_sorted).

        Time:  O(log n) expected. Space: O(1).
        """
        node, rank = self.head, 0
        for i in range(self.level - 1, -1, -1):
            while node.forward[i] is not None and node.forward[i].data < data:
                rank += node.span[i]
                node = node.forward[i]
        candidate = node.forward[0]
        if candidate is not None and candidate.data == data:
            return rank  # `rank` nodes come before it
        return -1

    # ================= delete whole list =================

    def delete_list(self):
        """Remove every node and return how many were removed. O(n) time, O(1) space.

        The list is reset to empty *first*, so it is never left half-deleted.
        Each node is then unlinked one at a time: this frees nodes immediately
        and avoids a deep recursive deallocation chain on very long lists.

        Time:  O(n) - every node is visited exactly once along level 0.
        Space: O(1) - no recursion and no extra data structures.
        """
        current = self.head.forward[0]
        removed_count = self.size
        self.head.forward = [None] * self.MAX_LEVEL
        self.head.span = [1] * self.MAX_LEVEL
        self.level = 1
        self.size = 0

        while current is not None:
            next_node = current.forward[0]
            current.forward = []  # break the links so the node can be freed now
            current.span = []
            current = next_node
        return removed_count

    clear = delete_list  # familiar alias, like list.clear()

    # ================= helpers =================

    def __len__(self):
        """Number of nodes. Time: O(1) (size is stored). Space: O(1)."""
        return self.size

    def __iter__(self):
        """Yield values head to tail (level 0). Time: O(n) in total. Space: O(1)."""
        cur = self.head.forward[0]
        while cur:
            yield cur.data
            cur = cur.forward[0]

    def levels(self):
        """Return the values on each level, top level first (for learning/debugging).

        Time: O(n) expected. Space: O(n) expected.
        """
        rows = []
        for i in range(self.level - 1, -1, -1):
            row, cur = [], self.head.forward[i]
            while cur:
                row.append(cur.data)
                cur = cur.forward[i]
            rows.append(row)
        return rows

    def check_invariants(self):
        """Verify every span against real positions. Raises AssertionError if broken.

        Time: O(n) expected. Space: O(n).
        """
        rank = {id(self.head): 0}
        cur, count = self.head.forward[0], 0
        while cur:
            count += 1
            rank[id(cur)] = count
            cur = cur.forward[0]
        assert count == self.size, "size does not match the number of nodes"

        for i in range(self.level):
            node = self.head
            while True:
                nxt = node.forward[i]
                expected = (rank[id(nxt)] if nxt else self.size + 1) - rank[id(node)]
                assert node.span[i] == expected, f"bad span at level {i}"
                if nxt is None:
                    break
                node = nxt
        assert self.level == 1 or self.head.forward[self.level - 1] is not None, "empty top level"
        return True

    def __str__(self):
        """Readable form. Time: O(n). Space: O(n) for the output string."""
        return " -> ".join(map(str, self)) + " -> None" if self.size else "None"


if __name__ == "__main__":
    # --- type 1: direct methods ---
    a = SkipList(seed=7)
    a.insert_at_end(2)
    a.insert_at_end(3)
    a.insert_at_beginning(1)
    a.insert_at(3, 4)
    print("direct     :", a)  # 1 -> 2 -> 3 -> 4 -> None
    print(a.delete_at_beginning(), a.delete_at_end(), a.delete_at(1), a)  # 1 4 3 2 -> None

    # --- type 2: positional wrappers ---
    b = SkipList(seed=7)
    b.insert_at_end_via_position(2)
    b.insert_at_end_via_position(3)
    b.insert_at_beginning_via_position(1)
    b.insert_at(3, 4)
    print("positional :", b)  # 1 -> 2 -> 3 -> 4 -> None
    print(
        b.delete_at_beginning_via_position(),
        b.delete_at_end_via_position(),
        b.delete_at(1),
        b,
    )  # 1 4 3 2 -> None

    # --- indexing and the express lanes ---
    s = SkipList(seed=1)
    for i in range(10, 110, 10):
        s.insert_at_end(i)
    print("values     :", s)  # 10 -> 20 -> ... -> 100 -> None
    print("s[0], s[4], s[9]:", s[0], s[4], s[9])  # 10 50 100
    for row in s.levels():  # top level first; every level is a subset of the one below
        print("level      :", row)
    print("invariants :", s.check_invariants())  # True

    # --- classic ordered skip list ---
    t = SkipList(seed=3)
    for v in (50, 20, 80, 20, 10, 70):
        t.insert_sorted(v)
    print("sorted     :", t)  # 10 -> 20 -> 20 -> 50 -> 70 -> 80 -> None
    print("find 70/20/99:", t.find_sorted(70), t.find_sorted(20), t.find_sorted(99))  # 4 1 -1
    t.delete_at(t.find_sorted(50))
    print("without 50 :", t, "| invariants:", t.check_invariants())  # True

    # --- delete the whole list ---
    c = SkipList(seed=5)
    for i in range(5):
        c.insert_at_end(i)
    print("delete_list:", c.delete_list(), "nodes removed ->", c)  # 5 nodes removed -> None
    print("clear on empty:", c.clear())  # 0

    # --- empty list: both styles raise IndexError (messages differ slightly) ---
    for name in ("delete_at_end", "delete_at_end_via_position"):
        try:
            getattr(SkipList(), name)()
        except IndexError as e:
            print(f"{name}: IndexError: {e}")
