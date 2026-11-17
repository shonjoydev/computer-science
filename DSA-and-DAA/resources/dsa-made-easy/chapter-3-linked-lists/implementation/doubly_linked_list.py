class Node:
    """A single node in a doubly linked list."""

    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


class DoublyLinkedList:
    """A doubly linked list with two ways to insert/delete at the ends.

    1. Direct methods   - dedicated pointer logic for the head/tail:
         insert_at_beginning, insert_at_end,
         delete_at_beginning, delete_at_end
    2. Positional methods - thin wrappers over insert_at / delete_at:
         insert_at_beginning_via_position, insert_at_end_via_position,
         delete_at_beginning_via_position, delete_at_end_via_position

    The list keeps both a `head` and a `tail` pointer, so BOTH ends are O(1)
    (unlike a singly linked list, where touching the tail costs O(n)).
    `insert_at` and `delete_at` are fully self-contained, so neither style
    depends on the other. `delete_list` (alias `clear`) empties the whole list.
    Positions are 0-based.

    Complexity (n = number of nodes; extra space is auxiliary space):

        Operation                          Time                   Space
        ---------------------------------  ---------------------  -----
        insert_at / delete_at              O(n) [O(1) at ends]    O(1)
        insert_at_beginning / _end         O(1)                   O(1)
        delete_at_beginning / _end         O(1)                   O(1)
        *_via_position variants            same as the method they call
        delete_list / clear                O(n)                   O(1)
        len(list)                          O(1)                   O(1)
        iteration / reversed()             O(n)                   O(1)
        str(list)                          O(n)                   O(n)

    Every insert allocates one new node, so the list itself grows by O(1)
    per insert; the "Space" column counts only extra working memory.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # ================= internal helper =================

    def _get_node(self, position):
        """Return the node at `position`, walking from the nearer end.

        Assumes 0 <= position < size (callers validate).
        Time: O(min(position, size - position)) -> O(n) worst, O(1) at the ends.
        Space: O(1).
        """
        if position <= self.size // 2:
            current = self.head
            for _ in range(position):
                current = current.next
        else:
            current = self.tail
            for _ in range(self.size - 1 - position):
                current = current.prev
        return current

    # ================= core positional operations =================

    def insert_at(self, position, data):
        """Insert `data` so it lands at index `position` (0-based).

        `position == size` appends at the tail. Raises IndexError if
        position is negative or greater than size.

        Time:  O(n) worst case (walks from the nearer end);
               O(1) when inserting at the head or the tail.
        Space: O(1) - only one new node and a few pointers.
        """
        if position < 0 or position > self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size})")

        if position == self.size:  # append (also covers the empty list)
            new_node = Node(data, prev=self.tail)
            if self.tail is None:
                self.head = new_node
            else:
                self.tail.next = new_node
            self.tail = new_node
        elif position == 0:  # new head (list is non-empty here)
            new_node = Node(data, next=self.head)
            self.head.prev = new_node
            self.head = new_node
        else:  # middle: place the new node before the current occupant
            after = self._get_node(position)
            before = after.prev
            new_node = Node(data, prev=before, next=after)
            before.next = new_node
            after.prev = new_node

        self.size += 1

    def delete_at(self, position):
        """Remove and return the value at index `position` (0-based).

        Raises IndexError if the list is empty, or position is negative
        or greater than or equal to size.

        Time:  O(n) worst case (walks from the nearer end);
               O(1) when deleting the head or the tail.
        Space: O(1).
        """
        if self.size == 0:
            raise IndexError(f"Position {position} out of range (list is empty)")

        if position < 0 or position >= self.size:
            raise IndexError(f"Position {position} out of range (valid: 0..{self.size - 1})")

        node = self._get_node(position)

        if node.prev is None:  # removing the head
            self.head = node.next
        else:
            node.prev.next = node.next

        if node.next is None:  # removing the tail
            self.tail = node.prev
        else:
            node.next.prev = node.prev

        node.prev = node.next = None  # detach the removed node completely
        self.size -= 1
        return node.data

    # ================= type 1: direct beginning / end =================

    def insert_at_beginning(self, data):
        """Insert `data` at the head.

        Time: O(1). Space: O(1).
        """
        new_node = Node(data, next=self.head)
        if self.head is None:
            self.tail = new_node
        else:
            self.head.prev = new_node
        self.head = new_node
        self.size += 1

    def insert_at_end(self, data):
        """Insert `data` at the tail.

        Time: O(1) - the tail pointer avoids any traversal. Space: O(1).
        """
        new_node = Node(data, prev=self.tail)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node
        self.size += 1

    def delete_at_beginning(self):
        """Remove and return the head value. Raises IndexError if empty.

        Time: O(1). Space: O(1).
        """
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.head
        self.head = removed.next
        if self.head is None:  # list became empty
            self.tail = None
        else:
            self.head.prev = None
        removed.next = None
        self.size -= 1
        return removed.data

    def delete_at_end(self):
        """Remove and return the tail value. Raises IndexError if empty.

        Time: O(1) - `tail.prev` gives the new last node directly. Space: O(1).
        """
        if self.tail is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.tail
        self.tail = removed.prev
        if self.tail is None:  # list became empty
            self.head = None
        else:
            self.tail.next = None
        removed.prev = None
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

        Time: O(1). Space: O(1).
        """
        return self.delete_at(self.size - 1)

    # ================= delete whole list =================

    def delete_list(self):
        """Remove every node and return how many were removed. O(n) time, O(1) space.

        The list is reset to empty *first*, so it is never left half-deleted.
        Each node is then detached (both `prev` and `next` links are cut),
        which breaks the reference cycles a doubly linked list contains so
        nodes are freed immediately instead of waiting for the cycle collector.

        Time:  O(n) - every node is visited exactly once.
        Space: O(1) - no recursion and no extra data structures.
        """
        current = self.head
        removed_count = self.size
        self.head = self.tail = None
        self.size = 0

        while current is not None:
            next_node = current.next
            current.prev = current.next = None
            current = next_node
        return removed_count

    clear = delete_list  # familiar alias, like list.clear()

    # ================= helpers =================

    def __len__(self):
        """Number of nodes. Time: O(1) (size is stored). Space: O(1)."""
        return self.size

    def __iter__(self):
        """Yield values head to tail. Time: O(n) in total. Space: O(1)."""
        current = self.head
        while current:
            yield current.data
            current = current.next

    def __reversed__(self):
        """Yield values tail to head. Time: O(n) in total. Space: O(1)."""
        current = self.tail
        while current:
            yield current.data
            current = current.prev

    def __str__(self):
        """Readable form. Time: O(n). Space: O(n) for the output string."""
        if self.head is None:
            return "None"
        return "None <-> " + " <-> ".join(map(str, self)) + " <-> None"


if __name__ == "__main__":
    # --- type 1: direct methods ---
    a = DoublyLinkedList()
    a.insert_at_end(2)
    a.insert_at_end(3)
    a.insert_at_beginning(1)
    a.insert_at(3, 4)
    print("direct     :", a)  # None <-> 1 <-> 2 <-> 3 <-> 4 <-> None
    print("reversed   :", list(reversed(a)))  # [4, 3, 2, 1]
    print(a.delete_at_beginning(), a.delete_at_end(), a.delete_at(1), a)  # 1 4 3 ... 2

    # --- type 2: positional wrappers ---
    b = DoublyLinkedList()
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
    )  # 1 4 3 ... 2

    # --- delete the whole list ---
    c = DoublyLinkedList()
    for i in range(5):
        c.insert_at_end(i)
    print("delete_list:", c.delete_list(), "nodes removed ->", c)  # 5 nodes removed -> None
    print("clear on empty:", c.clear())  # 0

    # --- empty list: both styles raise IndexError (messages differ slightly) ---
    for name in ("delete_at_end", "delete_at_end_via_position"):
        try:
            getattr(DoublyLinkedList(), name)()
        except IndexError as e:
            print(f"{name}: IndexError: {e}")
