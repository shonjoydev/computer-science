class Node:
    """A single node in a singly linked list."""

    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class SinglyLinkedList:
    """A singly linked list with two ways to insert/delete at the ends.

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
        insert_at_end                      O(n)              O(1)
        delete_at_beginning                O(1)              O(1)
        delete_at_end                      O(n)              O(1)
        *_via_position variants            same as the method they call
        delete_list / clear                O(n)              O(1)
        len(list)                          O(1)              O(1)
        iteration / str(list)              O(n)              O(1) / O(n)

    Every insert allocates one new node, so the list itself grows by O(1)
    per insert; the "Space" column counts only extra working memory.
    """

    def __init__(self):
        self.head = None
        self.size = 0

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

        if position == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            prev = self.head
            for _ in range(position - 1):
                prev = prev.next
            new_node.next = prev.next
            prev.next = new_node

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

        if position == 0:
            removed = self.head
            self.head = self.head.next
        else:
            prev = self.head
            for _ in range(position - 1):
                prev = prev.next
            removed = prev.next
            prev.next = removed.next

        self.size -= 1
        return removed.data

    # ================= type 1: direct beginning / end =================

    def insert_at_beginning(self, data):
        """Insert `data` at the head.

        Time: O(1). Space: O(1).
        """
        self.head = Node(data, self.head)
        self.size += 1

    def insert_at_end(self, data):
        """Insert `data` at the tail.

        Time: O(n) - walks to the last node. Space: O(1).
        """
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node
        self.size += 1

    def delete_at_beginning(self):
        """Remove and return the head value. Raises IndexError if empty.

        Time: O(1). Space: O(1).
        """
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.head
        self.head = removed.next
        self.size -= 1
        return removed.data

    def delete_at_end(self):
        """Remove and return the tail value.

        Raises IndexError if the list is empty.

        Time: O(n) - must reach the second-to-last node. Space: O(1).
        """
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")

        if self.head.next is None:  # only one node
            return self.delete_at_beginning()

        prev = self.head
        while prev.next.next:
            prev = prev.next
        removed = prev.next
        prev.next = None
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

        The list is reset to empty *first*, so it is never left half-deleted.
        Each node is then unlinked one at a time: this frees nodes immediately
        and avoids a deep recursive deallocation chain on very long lists.

        Time:  O(n) - every node is visited exactly once.
        Space: O(1) - no recursion and no extra data structures.
        """
        current = self.head
        removed_count = self.size
        self.head = None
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
        """Yield values head to tail. Time: O(n) in total. Space: O(1)."""
        cur = self.head
        while cur:
            yield cur.data
            cur = cur.next

    def __str__(self):
        """Readable form. Time: O(n). Space: O(n) for the output string."""
        return " -> ".join(map(str, self)) + " -> None" if self.head else "None"


if __name__ == "__main__":
    # --- type 1: direct methods ---
    a = SinglyLinkedList()
    a.insert_at_end(2)
    a.insert_at_end(3)
    a.insert_at_beginning(1)
    a.insert_at(3, 4)
    print("direct     :", a)  # 1 -> 2 -> 3 -> 4 -> None
    print(a.delete_at_beginning(), a.delete_at_end(), a.delete_at(1), a)  # 1 4 3 2 -> None

    # --- type 2: positional wrappers ---
    b = SinglyLinkedList()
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

    # --- delete the whole list ---
    c = SinglyLinkedList()
    for i in range(5):
        c.insert_at_end(i)
    print("delete_list:", c.delete_list(), "nodes removed ->", c)  # 5 nodes removed -> None
    print("clear on empty:", c.clear())  # 0

    # --- empty list: both styles raise IndexError (messages differ slightly) ---
    for name in ("delete_at_end", "delete_at_end_via_position"):
        try:
            getattr(SinglyLinkedList(), name)()
        except IndexError as e:
            print(f"{name}: IndexError: {e}")
