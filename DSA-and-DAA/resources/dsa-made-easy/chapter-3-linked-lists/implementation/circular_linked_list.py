class Node:
    """A single node in a circular singly linked list."""

    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class CircularLinkedList:
    """A circular singly linked list with two ways to insert/delete at the ends.

    The last node's `next` points back to the first node, so there is no
    None terminator. The list stores only a `tail` pointer; the head is always
    `tail.next`. This makes inserting at BOTH ends O(1), which a plain
    singly linked list cannot do without extra bookkeeping.

    1. Direct methods   - dedicated pointer logic for the head/tail:
         insert_at_beginning, insert_at_end,
         delete_at_beginning, delete_at_end
    2. Positional methods - thin wrappers over insert_at / delete_at:
         insert_at_beginning_via_position, insert_at_end_via_position,
         delete_at_beginning_via_position, delete_at_end_via_position

    `insert_at` and `delete_at` are fully self-contained, so neither style
    depends on the other. `delete_list` (alias `clear`) empties the whole list.
    Positions are 0-based.

    Complexity (n = number of nodes; extra space is auxiliary space):

        Operation                          Time              Space
        ---------------------------------  ----------------  -----
        insert_at / delete_at              O(n)  [O(1) head] O(1)
        insert_at_beginning                O(1)              O(1)
        insert_at_end                      O(1)  (tail ptr)  O(1)
        delete_at_beginning                O(1)              O(1)
        delete_at_end                      O(n)  (needs the node before tail)
        *_via_position variants            same as the method they call*
        delete_list / clear                O(n)              O(1)
        len(list)                          O(1)              O(1)
        iteration / str(list)              O(n)              O(1) / O(n)

    * insert_at_end_via_position is O(n): insert_at must walk to the end,
      unlike the direct insert_at_end which jumps straight to the tail.
    Every insert allocates one new node, so the list itself grows by O(1)
    per insert; the "Space" column counts only extra working memory.
    """

    def __init__(self):
        self.tail = None
        self.size = 0

    @property
    def head(self):
        """First node (or None if empty). Time: O(1). Space: O(1)."""
        return self.tail.next if self.tail else None

    # ================= core positional operations =================

    def insert_at(self, position, data):
        """Insert `data` so it lands at index `position` (0-based).

        `position == size` appends at the tail. Raises IndexError if
        position is negative or greater than size.

        Time:  O(n) worst case (walks to the node before `position`);
               O(1) when inserting at the head.
        Space: O(1) - only one new node and a few pointers.
        """
        if position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size})")

        new_node = Node(data)

        if self.tail is None:  # empty list: node points to itself
            new_node.next = new_node
            self.tail = new_node
        elif position == 0:
            new_node.next = self.tail.next
            self.tail.next = new_node
        else:
            prev = self.tail.next  # start at head
            for _ in range(position - 1):
                prev = prev.next
            new_node.next = prev.next
            prev.next = new_node
            if prev is self.tail:  # inserted after the old tail
                self.tail = new_node

        self.size += 1

    def delete_at(self, position):
        """Remove and return the value at index `position` (0-based).

        Raises IndexError if the list is empty, or position is negative
        or greater than or equal to size.

        Time:  O(n) worst case (walks to the node before `position`);
               O(1) when deleting the head.
        Space: O(1).
        """
        if self.size == 0:
            raise IndexError(f"Position {position} out of range (list is empty)")

        if position < 0 or position >= self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size - 1})")

        if self.size == 1:  # only node: list becomes empty
            removed = self.tail
            self.tail = None
        elif position == 0:
            removed = self.tail.next
            self.tail.next = removed.next
        else:
            prev = self.tail.next  # start at head
            for _ in range(position - 1):
                prev = prev.next
            removed = prev.next
            prev.next = removed.next
            if removed is self.tail:  # deleted the tail
                self.tail = prev

        removed.next = None
        self.size -= 1
        return removed.data

    # ================= type 1: direct beginning / end =================

    def insert_at_beginning(self, data):
        """Insert `data` at the head.

        Time: O(1). Space: O(1).
        """
        new_node = Node(data)
        if self.tail is None:
            new_node.next = new_node
            self.tail = new_node
        else:
            new_node.next = self.tail.next
            self.tail.next = new_node
        self.size += 1

    def insert_at_end(self, data):
        """Insert `data` at the tail.

        Time: O(1) - the tail pointer avoids any traversal. Space: O(1).
        """
        self.insert_at_beginning(data)  # same link-in step...
        self.tail = self.tail.next  # ...then the new head becomes the tail

    def delete_at_beginning(self):
        """Remove and return the head value. Raises IndexError if empty.

        Time: O(1). Space: O(1).
        """
        if self.tail is None:
            raise IndexError("Cannot delete from an empty list")

        removed = self.tail.next
        if removed is self.tail:  # only one node
            self.tail = None
        else:
            self.tail.next = removed.next
        removed.next = None
        self.size -= 1
        return removed.data

    def delete_at_end(self):
        """Remove and return the tail value.

        Raises IndexError if the list is empty.

        Time: O(n) - must reach the node before the tail. Space: O(1).
        """
        if self.tail is None:
            raise IndexError("Cannot delete from an empty list")

        if self.tail.next is self.tail:  # only one node
            return self.delete_at_beginning()

        prev = self.tail.next  # start at head
        while prev.next is not self.tail:
            prev = prev.next
        removed = self.tail
        prev.next = removed.next  # prev now points back to the head
        self.tail = prev
        removed.next = None
        self.size -= 1
        return removed.data

    # ============ type 2: beginning / end built on insert_at / delete_at ============

    def insert_at_beginning_via_position(self, data):
        """Insert `data` at the head using insert_at(0, ...).

        Time: O(1). Space: O(1).
        """
        self.insert_at(0, data)

    def insert_at_end_via_position(self, data):
        """Insert `data` at the tail using insert_at(size, ...).

        Time: O(n). Space: O(1).
        """
        self.insert_at(self.size, data)

    def delete_at_beginning_via_position(self):
        """Remove and return the head value using delete_at(0).

        Time: O(1). Space: O(1).
        """
        return self.delete_at(0)

    def delete_at_end_via_position(self):
        """Remove and return the tail value using delete_at(size - 1).

        Time: O(n). Space: O(1).
        """
        return self.delete_at(self.size - 1)

    # ================= delete whole list =================

    def delete_list(self):
        """Remove every node and return how many were removed. O(n) time, O(1) space.

        The cycle is broken and the list is reset to empty *first*, so it is
        never left half-deleted and the loop below cannot run forever. Each
        node is then unlinked one at a time, which frees nodes immediately and
        avoids a deep recursive deallocation chain on very long lists.

        Time:  O(n) - every node is visited exactly once.
        Space: O(1) - no recursion and no extra data structures.
        """
        removed_count = self.size
        if self.tail is None:
            return 0

        current = self.tail.next  # head
        self.tail.next = None  # break the cycle so traversal terminates
        self.tail = None
        self.size = 0

        while current is not None:
            next_node = current.next
            current.next = None  # break the link so the node can be freed now
            current = next_node
        return removed_count

    clear = delete_list  # familiar alias, like list.clear()

    # ================= helpers =================

    def __len__(self):
        """Number of nodes. Time: O(1) (size is stored). Space: O(1)."""
        return self.size

    def __iter__(self):
        """Yield values head to tail, once around. Time: O(n) in total. Space: O(1)."""
        cur = self.head
        for _ in range(self.size):  # size bounds the loop: the list never ends
            yield cur.data
            cur = cur.next

    def __str__(self):
        """Readable form. Time: O(n). Space: O(n) for the output string."""
        if self.tail is None:
            return "None"
        return " -> ".join(map(str, self)) + f" -> (back to {self.head.data})"


if __name__ == "__main__":
    # --- type 1: direct methods ---
    a = CircularLinkedList()
    a.insert_at_end(2)
    a.insert_at_end(3)
    a.insert_at_beginning(1)
    a.insert_at(3, 4)
    print("direct     :", a)  # 1 -> 2 -> 3 -> 4 -> (back to 1)
    print(a.delete_at_beginning(), a.delete_at_end(), a.delete_at(1), a)  # 1 4 3 2 -> (back to 2)

    # --- type 2: positional wrappers ---
    b = CircularLinkedList()
    b.insert_at_end_via_position(2)
    b.insert_at_end_via_position(3)
    b.insert_at_beginning_via_position(1)
    b.insert_at(3, 4)
    print("positional :", b)  # 1 -> 2 -> 3 -> 4 -> (back to 1)
    print(
        b.delete_at_beginning_via_position(),
        b.delete_at_end_via_position(),
        b.delete_at(1),
        b,
    )  # 1 4 3 2 -> (back to 2)

    # --- the list really is circular ---
    c = CircularLinkedList()
    for i in range(3):
        c.insert_at_end(i)
    print("tail.next is head:", c.tail.next is c.head)  # True

    # --- delete the whole list ---
    print("delete_list:", c.delete_list(), "nodes removed ->", c)  # 3 nodes removed -> None
    print("clear on empty:", c.clear())  # 0

    # --- empty list: both styles raise IndexError (messages differ slightly) ---
    for name in ("delete_at_end", "delete_at_end_via_position"):
        try:
            getattr(CircularLinkedList(), name)()
        except IndexError as e:
            print(f"{name}: IndexError: {e}")
