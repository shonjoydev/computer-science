NULL = 0  # address 0 plays the role of a null pointer


class Node:
    """A single node in an XOR linked list.

    Instead of two pointers (prev and next) it stores ONE field:

        npx = address(prev) XOR address(next)

    A missing neighbour has address NULL (0), so the head stores
    `0 ^ next == next` and the tail stores `prev ^ 0 == prev`.
    """

    __slots__ = ("data", "npx")

    def __init__(self, data, npx=NULL):
        self.data = data
        self.npx = npx


class XORLinkedList:
    """A memory-efficient doubly linked list built on XOR links.

    Python has no raw pointers, so memory is simulated: every node lives in
    an arena (`_memory`, a dict) under an integer "address" (>= 1). Freed
    addresses are recycled through a free list, like a tiny allocator.
    The XOR trick itself is exactly the one used in C/C++.

    To walk the list you must already know one neighbour:

        next_address = node.npx ^ prev_address     (walking forward)
        prev_address = node.npx ^ next_address     (walking backward)

    Because the link is symmetric, `reverse()` is just swapping head/tail.

    1. Direct methods   - dedicated pointer logic for the head/tail:
         insert_at_beginning, insert_at_end,
         delete_at_beginning, delete_at_end
    2. Positional methods - thin wrappers over insert_at / delete_at:
         insert_at_beginning_via_position, insert_at_end_via_position,
         delete_at_beginning_via_position, delete_at_end_via_position

    `insert_at` and `delete_at` are fully self-contained, so neither style
    depends on the other. `delete_list` (alias `clear`) empties the whole list.
    Positions are 0-based. Both head and tail are kept, so BOTH ends are O(1).

    Note on "memory-efficient": in C each node saves one pointer (8 bytes on
    64-bit). In this Python simulation there is no real saving - the point
    is to show the technique. Downsides of XOR lists: no walking from an
    arbitrary node alone, and garbage collectors/debuggers can't follow them.

    Complexity (n = number of nodes; extra space is auxiliary space):

        Operation                          Time              Space
        ---------------------------------  ----------------  -----
        insert_at / delete_at              O(min(i, n-i))    O(1)
                                           [O(1) at either end]
        insert_at_beginning                O(1)              O(1)
        insert_at_end                      O(1)              O(1)
        delete_at_beginning                O(1)              O(1)
        delete_at_end                      O(1)              O(1)
        *_via_position variants            same as the method they call
        reverse                            O(1)              O(1)
        delete_list / clear                O(n)              O(1)
        len(list)                          O(1)              O(1)
        iteration / reversed / str(list)   O(n)              O(1) / O(n)

    Every insert allocates one new node, so the list itself grows by O(1)
    per insert; the "Space" column counts only extra working memory.
    """

    def __init__(self):
        self._memory = {}  # address -> Node  (the simulated RAM)
        self._next_address = 1  # next never-used address
        self._free_addresses = []  # recycled addresses
        self.head = NULL
        self.tail = NULL
        self.size = 0

    # ================= simulated memory management =================

    def _allocate(self, data, npx):
        """Store a new node in the arena and return its address. O(1)."""
        if self._free_addresses:
            address = self._free_addresses.pop()
        else:
            address = self._next_address
            self._next_address += 1
        self._memory[address] = Node(data, npx)
        return address

    def _release(self, address):
        """Free a node, recycle its address and return its data. O(1)."""
        node = self._memory.pop(address)
        self._free_addresses.append(address)
        return node.data

    def _locate(self, position):
        """Return (before, current, after) addresses for index `position`.

        Valid for 0 <= position < size. Walks from whichever end is closer.
        Time: O(min(position, size - position)). Space: O(1).
        """
        memory = self._memory
        if position <= self.size - 1 - position:  # closer to the head
            before, cur = NULL, self.head
            for _ in range(position):
                before, cur = cur, memory[cur].npx ^ before
            after = memory[cur].npx ^ before
        else:  # closer to the tail: walk backward
            after, cur = NULL, self.tail
            for _ in range(self.size - 1 - position):
                after, cur = cur, memory[cur].npx ^ after
            before = memory[cur].npx ^ after
        return before, cur, after

    # ================= core positional operations =================

    def insert_at(self, position, data):
        """Insert `data` so it lands at index `position` (0-based).

        `position == size` appends at the tail. Raises IndexError if
        position is negative or greater than size.

        Time:  O(min(position, size - position)); O(1) at either end.
        Space: O(1) - only one new node and a few addresses.
        """
        if position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size})")

        # The new node goes between `before` and `cur`.
        if position == self.size:
            before, cur = self.tail, NULL
        else:
            before, cur, _ = self._locate(position)

        new = self._allocate(data, before ^ cur)

        if before != NULL:
            self._memory[before].npx ^= cur ^ new  # swap `cur` for `new`
        else:
            self.head = new
        if cur != NULL:
            self._memory[cur].npx ^= before ^ new  # swap `before` for `new`
        else:
            self.tail = new

        self.size += 1

    def delete_at(self, position):
        """Remove and return the value at index `position` (0-based).

        Raises IndexError if the list is empty, or position is negative
        or greater than or equal to size.

        Time:  O(min(position, size - position)); O(1) at either end.
        Space: O(1).
        """
        if self.size == 0:
            raise IndexError(f"Position {position} out of range (list is empty)")

        if position < 0 or position >= self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size - 1})")

        before, cur, after = self._locate(position)

        if before != NULL:
            self._memory[before].npx ^= cur ^ after  # swap `cur` for `after`
        else:
            self.head = after
        if after != NULL:
            self._memory[after].npx ^= cur ^ before  # swap `cur` for `before`
        else:
            self.tail = before

        self.size -= 1
        return self._release(cur)

    # ================= type 1: direct beginning / end =================

    def insert_at_beginning(self, data):
        """Insert `data` at the head.

        Time: O(1). Space: O(1).
        """
        address = self._allocate(data, self.head)  # prev = NULL, next = old head
        if self.head == NULL:
            self.tail = address
        else:
            self._memory[self.head].npx ^= address  # old head gains a prev
        self.head = address
        self.size += 1

    def insert_at_end(self, data):
        """Insert `data` at the tail.

        Time: O(1) - the tail address is stored. Space: O(1).
        """
        address = self._allocate(data, self.tail)  # prev = old tail, next = NULL
        if self.tail == NULL:
            self.head = address
        else:
            self._memory[self.tail].npx ^= address  # old tail gains a next
        self.tail = address
        self.size += 1

    def delete_at_beginning(self):
        """Remove and return the head value. Raises IndexError if empty.

        Time: O(1). Space: O(1).
        """
        if self.head == NULL:
            raise IndexError("Cannot delete from an empty list")
        address = self.head
        after = self._memory[address].npx  # NULL ^ npx == next
        if after == NULL:  # that was the only node
            self.tail = NULL
        else:
            self._memory[after].npx ^= address  # next loses its prev
        self.head = after
        self.size -= 1
        return self._release(address)

    def delete_at_end(self):
        """Remove and return the tail value. Raises IndexError if empty.

        Time: O(1) - unlike a singly linked list, no walk is needed.
        Space: O(1).
        """
        if self.tail == NULL:
            raise IndexError("Cannot delete from an empty list")
        address = self.tail
        before = self._memory[address].npx  # prev ^ NULL == prev
        if before == NULL:  # that was the only node
            self.head = NULL
        else:
            self._memory[before].npx ^= address  # prev loses its next
        self.tail = before
        self.size -= 1
        return self._release(address)

    # ============ type 2: beginning / end built on insert_at / delete_at ============

    def insert_at_beginning_via_position(self, data):
        """Insert `data` at the head using insert_at(0, ...).

        Time: O(1). Space: O(1).
        """
        self.insert_at(0, data)

    def insert_at_end_via_position(self, data):
        """Insert `data` at the tail using insert_at(size, ...).

        Time: O(1). Space: O(1).
        """
        self.insert_at(self.size, data)

    def delete_at_beginning_via_position(self):
        """Remove and return the head value using delete_at(0).

        Time: O(1). Space: O(1).
        """
        return self.delete_at(0)

    def delete_at_end_via_position(self):
        """Remove and return the tail value using delete_at(size - 1).

        Time: O(1) (the walk starts from the tail). Space: O(1).
        """
        return self.delete_at(self.size - 1)

    # ================= reverse =================

    def reverse(self):
        """Reverse the list in place.

        The XOR link is symmetric (prev ^ next == next ^ prev), so no node
        needs to change - swapping head and tail is enough.

        Time: O(1). Space: O(1).
        """
        self.head, self.tail = self.tail, self.head

    # ================= delete whole list =================

    def delete_list(self):
        """Remove every node and return how many were removed. O(n) time, O(1) space.

        The list is reset to empty *first*, so it is never left half-deleted.
        Dropping the whole arena releases all nodes at once (no recursion).

        Time:  O(n) - the arena frees each node once.
        Space: O(1) - no extra data structures.
        """
        removed_count = self.size
        self.head = NULL
        self.tail = NULL
        self.size = 0
        self._memory.clear()
        self._free_addresses.clear()
        self._next_address = 1
        return removed_count

    clear = delete_list  # familiar alias, like list.clear()

    # ================= helpers =================

    def __len__(self):
        """Number of nodes. Time: O(1) (size is stored). Space: O(1)."""
        return self.size

    def __iter__(self):
        """Yield values head to tail. Time: O(n) in total. Space: O(1)."""
        memory = self._memory
        prev, cur = NULL, self.head
        while cur != NULL:
            node = memory[cur]
            yield node.data
            prev, cur = cur, node.npx ^ prev

    def __reversed__(self):
        """Yield values tail to head. Time: O(n) in total. Space: O(1)."""
        memory = self._memory
        nxt, cur = NULL, self.tail
        while cur != NULL:
            node = memory[cur]
            yield node.data
            nxt, cur = cur, node.npx ^ nxt

    def dump(self):
        """Return [(address, data, npx), ...] head to tail (for learning/debugging).

        Time: O(n). Space: O(n).
        """
        memory = self._memory
        rows = []
        prev, cur = NULL, self.head
        while cur != NULL:
            node = memory[cur]
            rows.append((cur, node.data, node.npx))
            prev, cur = cur, node.npx ^ prev
        return rows

    def __str__(self):
        """Readable form. Time: O(n). Space: O(n) for the output string."""
        return (
            "None <-> " + " <-> ".join(map(str, self)) + " <-> None"
            if self.head != NULL
            else "None"
        )


if __name__ == "__main__":
    # --- type 1: direct methods ---
    a = XORLinkedList()
    a.insert_at_end(2)
    a.insert_at_end(3)
    a.insert_at_beginning(1)
    a.insert_at(3, 4)
    print("direct     :", a)  # None <-> 1 <-> 2 <-> 3 <-> 4 <-> None
    print(
        a.delete_at_beginning(), a.delete_at_end(), a.delete_at(1), a
    )  # 1 4 3 None <-> 2 <-> None

    # --- type 2: positional wrappers ---
    b = XORLinkedList()
    b.insert_at_end_via_position(2)
    b.insert_at_end_via_position(3)
    b.insert_at_beginning_via_position(1)
    b.insert_at(3, 4)
    print("positional :", b)  # None <-> 1 <-> 2 <-> 3 <-> 4 <-> None
    print(
        b.delete_at_beginning_via_position(),
        b.delete_at_end_via_position(),
        b.delete_at(1),
        b,
    )  # 1 4 3 None <-> 2 <-> None

    # --- the XOR links, and walking both ways ---
    d = XORLinkedList()
    for v in "ABCD":
        d.insert_at_end(v)
    print("dump       :", d.dump())  # (address, data, prev ^ next)
    print("forward    :", list(d))  # ['A', 'B', 'C', 'D']
    print("backward   :", list(reversed(d)))  # ['D', 'C', 'B', 'A']
    d.reverse()  # O(1): just swaps head and tail
    print("reversed   :", d)  # None <-> D <-> C <-> B <-> A <-> None

    # --- delete the whole list ---
    c = XORLinkedList()
    for i in range(5):
        c.insert_at_end(i)
    print("delete_list:", c.delete_list(), "nodes removed ->", c)  # 5 nodes removed -> None
    print("clear on empty:", c.clear())  # 0

    # --- empty list: both styles raise IndexError (messages differ slightly) ---
    for name in ("delete_at_end", "delete_at_end_via_position"):
        try:
            getattr(XORLinkedList(), name)()
        except IndexError as e:
            print(f"{name}: IndexError: {e}")
