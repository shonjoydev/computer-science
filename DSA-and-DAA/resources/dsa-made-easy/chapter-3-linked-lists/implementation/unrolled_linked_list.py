class Node:
    """A single block in an unrolled linked list.

    Instead of one value per node, a block holds a small array of values
    (`items`), so the per-node overhead (the `next` pointer, object header)
    is shared by up to `capacity` values.
    """

    __slots__ = ("items", "next")

    def __init__(self, items=None, next=None):
        self.items = items if items is not None else []
        self.next = next


class UnrolledLinkedList:
    """An unrolled singly linked list: a linked list of small arrays.

    Why: fewer nodes means fewer pointers and better cache behaviour than a
    plain linked list, while inserts/deletes stay cheap because only one
    small array (at most `capacity` values) is ever shifted.

    Rules kept by every operation:
      * a block never holds more than `capacity` values;
      * a block is never empty (empty blocks are unlinked);
      * a full block is split in two when an insert lands in it;
      * after a delete, a block that falls under `capacity // 2` values is
        merged with its next block (if they fit) or borrows one value from it.
    Blocks are therefore usually at least half full, though the last block
    (and the head, after `insert_at_beginning`) may be emptier.

    1. Direct methods   - dedicated pointer logic for the head/tail:
         insert_at_beginning, insert_at_end,
         delete_at_beginning, delete_at_end
    2. Positional methods - thin wrappers over insert_at / delete_at:
         insert_at_beginning_via_position, insert_at_end_via_position,
         delete_at_beginning_via_position, delete_at_end_via_position

    `insert_at` and `delete_at` are fully self-contained, so neither style
    depends on the other. `delete_list` (alias `clear`) empties the whole list.
    Positions are 0-based and count VALUES, not blocks.

    Complexity (n = number of values, C = block capacity, so there are about
    n / C blocks; extra space is auxiliary space):

        Operation                          Time              Space
        ---------------------------------  ----------------  -----
        insert_at / delete_at              O(n/C + C)        O(1)
                                           [O(C) at the head]
        insert_at_beginning                O(C)              O(1)
        insert_at_end                      O(n/C)            O(1)
        delete_at_beginning                O(C)              O(1)
        delete_at_end                      O(n/C)            O(1)
        *_via_position variants            same as the method they call
        delete_list / clear                O(n/C)            O(1)
        len(list)                          O(1)              O(1)
        iteration / str(list)              O(n)              O(1) / O(n)

    O(n/C) is the walk across blocks; O(C) is shifting values inside one
    block. C is a constant you choose, so this is O(n) asymptotically, with
    a much smaller constant than a plain linked list (typical C: 16-64).

    Every insert stores one more value, so the list itself grows by O(1)
    per insert (a new block only when needed); the "Space" column counts
    only extra working memory.
    """

    def __init__(self, capacity=4):
        if capacity < 2:
            raise ValueError("capacity must be at least 2")
        self.capacity = capacity
        self.min_fill = capacity // 2
        self.head = None
        self.size = 0

    # ================= internal helpers =================

    def _locate(self, position):
        """Return (prev_block, block, offset) for index `position`.

        Valid for 0 <= position <= size when the list is not empty.
        `position == size` returns the last block with offset == len(items).

        Time: O(n/C) block hops. Space: O(1).
        """
        prev, node, remaining = None, self.head, position
        while node.next is not None and remaining >= len(node.items):
            remaining -= len(node.items)
            prev, node = node, node.next
        return prev, node, remaining

    def _rebalance(self, prev, node):
        """Repair `node` after a value was removed from it.

        Time: O(C) (merging/borrowing touches at most two blocks). Space: O(1).
        """
        if not node.items:  # empty block: unlink it
            if prev is None:
                self.head = node.next
            else:
                prev.next = node.next
            node.next = None
        elif len(node.items) < self.min_fill and node.next is not None:
            following = node.next
            if len(node.items) + len(following.items) <= self.capacity:
                node.items.extend(following.items)  # merge the next block in
                node.next = following.next
                following.next = None
            else:
                node.items.append(following.items.pop(0))  # borrow one value

    # ================= core positional operations =================

    def insert_at(self, position, data):
        """Insert `data` so it lands at index `position` (0-based).

        `position == size` appends at the tail. Raises IndexError if
        position is negative or greater than size.

        Time:  O(n/C + C) worst case (walk to the block, shift/split inside it).
        Space: O(1) - at most one new block.
        """
        if position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size})")

        if self.head is None:
            self.head = Node([data])
            self.size = 1
            return

        _, node, offset = self._locate(position)

        if len(node.items) < self.capacity:
            node.items.insert(offset, data)
        elif offset == len(node.items) and node.next is None:
            node.next = Node([data])  # appending to a full tail: just start a new block
        else:
            # Full block: split in half, then insert into the correct half.
            half = self.capacity // 2
            new_block = Node(node.items[half:], node.next)
            del node.items[half:]
            node.next = new_block
            if offset <= half:
                node.items.insert(offset, data)
            else:
                new_block.items.insert(offset - half, data)

        self.size += 1

    def delete_at(self, position):
        """Remove and return the value at index `position` (0-based).

        Raises IndexError if the list is empty, or position is negative
        or greater than or equal to size.

        Time:  O(n/C + C) worst case (walk to the block, shift/merge inside it).
        Space: O(1).
        """
        if self.size == 0:
            raise IndexError(f"Position {position} out of range (list is empty)")

        if position < 0 or position >= self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size - 1})")

        prev, node, offset = self._locate(position)
        removed = node.items.pop(offset)
        self._rebalance(prev, node)

        self.size -= 1
        return removed

    # ================= type 1: direct beginning / end =================

    def insert_at_beginning(self, data):
        """Insert `data` at the head.

        If the head block is full, a fresh one-value block is linked in front
        of it (no split needed).

        Time: O(C) (shift inside the head block). Space: O(1).
        """
        head = self.head
        if head is not None and len(head.items) < self.capacity:
            head.items.insert(0, data)
        else:
            self.head = Node([data], head)
        self.size += 1

    def insert_at_end(self, data):
        """Insert `data` at the tail.

        Time: O(n/C) - walks to the last block. Space: O(1).
        """
        node = self.head
        if node is None:
            self.head = Node([data])
        else:
            while node.next is not None:
                node = node.next
            if len(node.items) < self.capacity:
                node.items.append(data)
            else:
                node.next = Node([data])
        self.size += 1

    def delete_at_beginning(self):
        """Remove and return the head value. Raises IndexError if empty.

        Time: O(C). Space: O(1).
        """
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        node = self.head
        removed = node.items.pop(0)
        self._rebalance(None, node)
        self.size -= 1
        return removed

    def delete_at_end(self):
        """Remove and return the tail value.

        Raises IndexError if the list is empty.

        Time: O(n/C) - must reach the last block and its predecessor. Space: O(1).
        """
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")

        prev, node = None, self.head
        while node.next is not None:
            prev, node = node, node.next
        removed = node.items.pop()
        self._rebalance(prev, node)  # the last block has no next: it can only be unlinked if empty
        self.size -= 1
        return removed

    # ============ type 2: beginning / end built on insert_at / delete_at ============

    def insert_at_beginning_via_position(self, data):
        """Insert `data` at the head using insert_at(0, ...).

        Time: O(C). Space: O(1).
        """
        self.insert_at(0, data)

    def insert_at_end_via_position(self, data):
        """Insert `data` at the tail using insert_at(size, ...).

        Time: O(n/C + C). Space: O(1).
        """
        self.insert_at(self.size, data)

    def delete_at_beginning_via_position(self):
        """Remove and return the head value using delete_at(0).

        Time: O(C). Space: O(1).
        """
        return self.delete_at(0)

    def delete_at_end_via_position(self):
        """Remove and return the tail value using delete_at(size - 1).

        Time: O(n/C + C). Space: O(1).
        """
        return self.delete_at(self.size - 1)

    # ================= delete whole list =================

    def delete_list(self):
        """Remove every value and return how many were removed. O(n/C) time, O(1) space.

        The list is reset to empty *first*, so it is never left half-deleted.
        Each block is then unlinked one at a time: this frees blocks immediately
        and avoids a deep recursive deallocation chain on very long lists.

        Time:  O(n/C) - every block is visited exactly once.
        Space: O(1) - no recursion and no extra data structures.
        """
        current = self.head
        removed_count = self.size
        self.head = None
        self.size = 0

        while current is not None:
            next_block = current.next
            current.next = None  # break the link so the block can be freed now
            current.items.clear()
            current = next_block
        return removed_count

    clear = delete_list  # familiar alias, like list.clear()

    # ================= helpers =================

    def __len__(self):
        """Number of values. Time: O(1) (size is stored). Space: O(1)."""
        return self.size

    def __iter__(self):
        """Yield values head to tail. Time: O(n) in total. Space: O(1)."""
        cur = self.head
        while cur:
            yield from cur.items
            cur = cur.next

    def block_count(self):
        """Number of blocks. Time: O(n/C). Space: O(1)."""
        count, cur = 0, self.head
        while cur:
            count += 1
            cur = cur.next
        return count

    def blocks(self):
        """Return a list of copies of each block's values. Time/Space: O(n)."""
        result, cur = [], self.head
        while cur:
            result.append(list(cur.items))
            cur = cur.next
        return result

    def __str__(self):
        """Readable form, one [..] per block. Time: O(n). Space: O(n) for the output string."""
        return " -> ".join(map(str, self.blocks())) + " -> None" if self.head else "None"


if __name__ == "__main__":
    # --- type 1: direct methods (capacity 4 values per block) ---
    a = UnrolledLinkedList(capacity=4)
    a.insert_at_end(2)
    a.insert_at_end(3)
    a.insert_at_beginning(1)
    a.insert_at(3, 4)
    print("direct     :", a)  # [1, 2, 3, 4] -> None
    print(a.delete_at_beginning(), a.delete_at_end(), a.delete_at(1), a)  # 1 4 3 [2] -> None

    # --- type 2: positional wrappers ---
    b = UnrolledLinkedList(capacity=4)
    b.insert_at_end_via_position(2)
    b.insert_at_end_via_position(3)
    b.insert_at_beginning_via_position(1)
    b.insert_at(3, 4)
    print("positional :", b)  # [1, 2, 3, 4] -> None
    print(
        b.delete_at_beginning_via_position(),
        b.delete_at_end_via_position(),
        b.delete_at(1),
        b,
    )  # 1 4 3 [2] -> None

    # --- splitting and merging blocks ---
    u = UnrolledLinkedList(capacity=4)
    for i in range(1, 8):
        u.insert_at_end(i)
    print("7 appends  :", u)  # [1, 2, 3, 4] -> [5, 6, 7] -> None
    u.insert_at(2, 99)  # first block is full -> it splits, then 99 goes in
    print("insert_at 2:", u)  # [1, 2, 99] -> [3, 4] -> [5, 6, 7] -> None
    u.delete_at(2)
    u.delete_at(1)  # block drops below capacity // 2 -> merges with the next block
    print(
        "after dels :", u, "| blocks:", u.block_count()
    )  # [1, 3, 4] -> [5, 6, 7] -> None | blocks: 2

    # --- delete the whole list ---
    c = UnrolledLinkedList(capacity=3)
    for i in range(5):
        c.insert_at_end(i)
    print("delete_list:", c.delete_list(), "values removed ->", c)  # 5 values removed -> None
    print("clear on empty:", c.clear())  # 0

    # --- empty list: both styles raise IndexError (messages differ slightly) ---
    for name in ("delete_at_end", "delete_at_end_via_position"):
        try:
            getattr(UnrolledLinkedList(), name)()
        except IndexError as e:
            print(f"{name}: IndexError: {e}")
