# Chapter 4: Stacks

## Contents <!-- omit from toc -->

- [4.1 What is a Stack?](#41-what-is-a-stack)
- [4.2 How Stacks are used](#42-how-stacks-are-used)
- [4.3 Stack ADT](#43-stack-adt)
- [4.4 Applications](#44-applications)
- [4.5 Implementation](#45-implementation)
- [4.6 Comparison of Implementations](#46-comparison-of-implementations)
- [4.7 Stacks: Problems \& Solutions](#47-stacks-problems--solutions)

---

## 4.1 What is a Stack?

A **stack** is an ordered linear data structure in which insertions and deletions are restricted to only one end, known as the **top**. The element that is inserted last will be the first one to be removed, which defines the **Last-In-First-Out (LIFO)** or **First-In-Last-Out (FILO)** behavior. This structure is analogous to a pile of plates in a cafeteria where clean plates are added to the top and taken from the top.

![Stack show-in-dark](assets/stack_push_pop_dark.svg#gh-light-mode-only)
![Stack show-in-light](assets/stack_push_pop_light.svg#gh-dark-mode-only)

---

## 4.2 How Stacks are used

Stacks are widely utilized in scenarios where tasks must be temporarily suspended to complete a higher-priority task, and then resumed in the exact reverse order of suspension. A real-world office analogy is a developer pausing a long-term project to address a high-priority bug assigned by a manager, and then pausing that task to answer an urgent phone call. Once the call ends, the developer retrieves the interrupted bug-fixing task, completes it, and then retrieves the long-term project from their pending tray.

---

## 4.3 Stack ADT

The **Stack Abstract Data Type (ADT)** defines a collection of data elements paired with a set of operations that manipulate the data. The primary operations are **Push** (inserting an element) and **Pop** (removing and returning the top element), while secondary operations include **Top** (peeking at the topmost value), **Size** (obtaining the count of elements), and **IsEmpty** (verifying if elements exist). Executing a Pop or Top operation on an empty stack throws a **stack underflow** exception, whereas executing a Push on a full fixed-size stack throws a **stack overflow** exception.

---

## 4.4 Applications

Stacks play a vital role in both direct and indirect system applications.

**Direct Applications:**

- **Balancing of symbols** in compiler parsers to verify matching brackets.
- **Infix-to-postfix conversion** and postfix expression evaluation in math parsers.
- **Implementing function calls** and recursive activation records in stack-frame memory.
- **Page-visited history** in web browsers (the Back button) and Undo sequences in text editors.
- **Matching tags** in HTML and XML documents.

**Indirect Applications:**

- **Auxiliary data structure** for other algorithms, such as depth-first search (DFS) traversals in graphs or tree traversals.
- **Component of other data structures**, such as simulating queues or implementing heap-based heapsort partitions.

---

## 4.5 Implementation

There are three primary ways of implementing a stack ADT: Simple Array-based, Dynamic Array-based, and Linked List-based. All three are implemented in [`stack_implementations.py`](implementation/stack_implementations.py) behind a common `Stack` interface. As the ADT in section 4.3 requires, popping or peeking an empty stack raises `StackUnderflowError`, and pushing onto a full fixed-capacity stack raises `StackOverflowError`.

Every module in `implementation/` can be run directly (for example, `python stack_implementations.py`) to execute the examples embedded in its docstrings.

### Simple Array Implementation

This implementation uses a fixed-size array to store elements and tracks the index of the top element with a pointer. A push operation increments the top pointer and stores the element, while a pop operation retrieves the top element, removes it, and decrements the top pointer.

![stack_array show-in-dark](assets/stack_array_dark.svg#gh-light-mode-only)
![stack_array show-in-light](assets/stack_array_light.svg#gh-dark-mode-only)

```python
T = TypeVar("T")


class StackUnderflowError(IndexError):
    """Raised when popping or peeking an empty stack."""


class StackOverflowError(OverflowError):
    """Raised when pushing onto a full fixed-capacity stack."""


class Stack(ABC, Generic[T]):
    """Abstract base class defining the Stack ADT."""

    @abstractmethod
    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""

    @abstractmethod
    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            StackUnderflowError: If the stack is empty.
        """

    @abstractmethod
    def peek(self) -> T:
        """Return the top item without removing it.

        Raises:
            StackUnderflowError: If the stack is empty.
        """

    @abstractmethod
    def __len__(self) -> int:
        """Return the number of items in the stack."""

    def is_empty(self) -> bool:
        """Return ``True`` if the stack holds no items."""
        return len(self) == 0


class ArrayStack(Stack[T]):
    """Fixed-capacity stack backed by a pre-allocated array.

    Args:
        capacity: Maximum number of items the stack can hold.

    Raises:
        ValueError: If ``capacity`` is not a positive integer.
    """

    def __init__(self, capacity: int = 10) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._items: list[Optional[T]] = [None] * capacity
        self._top = -1  # index of the top item; -1 when empty

    @property
    def capacity(self) -> int:
        """Maximum number of items the stack can currently hold."""
        return self._capacity

    def is_full(self) -> bool:
        """Return ``True`` if the stack has reached its capacity."""
        return self._top == self._capacity - 1

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack.

        Raises:
            StackOverflowError: If the stack is full.
        """
        if self.is_full():
            raise StackOverflowError("stack is full")
        self._top += 1
        self._items[self._top] = item

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            StackUnderflowError: If the stack is empty.
        """
        item = self.peek()
        self._items[self._top] = None  # release the reference
        self._top -= 1
        return item

    def peek(self) -> T:
        """Return the top item without removing it.

        Raises:
            StackUnderflowError: If the stack is empty.
        """
        if self._top == -1:
            raise StackUnderflowError("stack is empty")
        return cast(T, self._items[self._top])

    def __len__(self) -> int:
        return self._top + 1
```

### Dynamic Array Implementation

This implementation solves the limitations of fixed-size arrays by scaling the stack capacity dynamically using the **repeated doubling** technique. When the array is full, a new array of twice the size is created, and all existing elements are copied over. `DynamicArrayStack` extends `ArrayStack` and overrides only `push`, which grows the array before delegating to the base implementation.

```python
class DynamicArrayStack(ArrayStack[T]):
    """Array-backed stack that doubles its capacity whenever it fills up.

    Args:
        initial_capacity: Starting capacity; must be a positive integer.
    """

    def __init__(self, initial_capacity: int = 1) -> None:
        super().__init__(initial_capacity)

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack, growing the array if needed."""
        if self.is_full():
            self._double_capacity()
        super().push(item)

    def _double_capacity(self) -> None:
        """Allocate an array twice as large and copy the items across."""
        new_capacity = self._capacity * 2
        new_items: list[Optional[T]] = [None] * new_capacity
        for index in range(self._top + 1):
            new_items[index] = self._items[index]
        self._items = new_items
        self._capacity = new_capacity
```

### Linked List Implementation

Using linked lists enables a stack to grow and shrink dynamically without expensive resizing/copying operations. Push insertions and pop deletions are both performed at the beginning of the list to ensure $O(1)$ performance.

![stack_linked_list show-in-dark](assets/stack_linked_list_dark.svg#gh-light-mode-only)
![stack_linked_list show-in-light](assets/stack_linked_list_light.svg#gh-dark-mode-only)

```python
class _Node(Generic[T]):
    """A singly linked list node."""

    __slots__ = ("data", "next")

    def __init__(self, data: T, next_node: Optional[_Node[T]] = None) -> None:
        self.data = data
        self.next = next_node


class LinkedListStack(Stack[T]):
    """Unbounded stack backed by a singly linked list.

    The top of the stack is the head of the list, so both ``push`` and
    ``pop`` run in O(1) time without any resizing.
    """

    def __init__(self) -> None:
        self._head: Optional[_Node[T]] = None
        self._size = 0

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        self._head = _Node(item, self._head)
        self._size += 1

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            StackUnderflowError: If the stack is empty.
        """
        if self._head is None:
            raise StackUnderflowError("stack is empty")
        node = self._head
        self._head = node.next
        self._size -= 1
        return node.data

    def peek(self) -> T:
        """Return the top item without removing it.

        Raises:
            StackUnderflowError: If the stack is empty.
        """
        if self._head is None:
            raise StackUnderflowError("stack is empty")
        return self._head.data

    def __len__(self) -> int:
        return self._size
```

---

## 4.6 Comparison of Implementations

### Comparing Incremental Strategy and Doubling Strategy

The choice of array-resizing strategy severely impacts the performance of push operations. An **incremental strategy** that increases the array size by a constant amount $K$ when full results in an overall cost of $O(n^2)$ for $n$ pushes, giving an amortized time of $O(n)$ per push. In contrast, the **repeated doubling strategy** results in a total of $2n$ copy operations across $n$ pushes, achieving an optimal $O(n)$ overall runtime and an amortized cost of $O(1)$ per push.

### Comparing Array Implementation and Linked List Implementation

An **array-based stack** offers extremely fast, direct index-based access with minimal overhead, but incurs expensive doubling operations once capacity limits are reached. A **linked list-based stack** grows and shrinks gracefully on an as-needed basis, ensuring constant time $O(1)$ bounds for all operations, but consumes extra space for storing forward node references.

---

## 4.7 Stacks: Problems & Solutions

The code for each problem lives in `implementation/`. Problems that are variants of the same task share a single module, which contains the problem statement, every solution, and runnable examples.

| Problems   | Module                                                                            |
| ---------- | --------------------------------------------------------------------------------- |
| 1          | [`balanced_symbols.py`](implementation/balanced_symbols.py)                       |
| 2, 3, 4    | [`expression_evaluation.py`](implementation/expression_evaluation.py)             |
| 5, 6       | [`min_stack.py`](implementation/min_stack.py)                                     |
| 8, 10      | [`marked_palindrome.py`](implementation/marked_palindrome.py)                     |
| 11         | [`reverse_stack.py`](implementation/reverse_stack.py)                             |
| 12, 13     | [`queue_stack_conversion.py`](implementation/queue_stack_conversion.py)           |
| 14, 15, 17 | [`multiple_stacks_in_array.py`](implementation/multiple_stacks_in_array.py)       |
| 20         | [`admissible_operations.py`](implementation/admissible_operations.py)             |
| 22, 23     | [`stock_span.py`](implementation/stock_span.py)                                   |
| 24, 25     | [`largest_rectangle_histogram.py`](implementation/largest_rectangle_histogram.py) |
| 27         | [`pairwise_consecutive.py`](implementation/pairwise_consecutive.py)               |
| 28         | [`remove_adjacent_duplicates.py`](implementation/remove_adjacent_duplicates.py)   |
| 29, 30     | [`nearest_greater_element.py`](implementation/nearest_greater_element.py)         |
| 31         | [`middle_stack.py`](implementation/middle_stack.py)                               |

Problems 7, 9, 16, 18, 19, 21 and 26 are conceptual and have no code.

### 1. Balancing of Symbols

To verify that an expression contains balanced braces, a stack is populated with open parentheses (`(`, `[`, `{`) as they are parsed. When a closing bracket is encountered, the stack is popped, and a check is performed to confirm that the popped opening delimiter corresponds with the closing symbol.

Source: [`balanced_symbols.py`](implementation/balanced_symbols.py)

```python
_CLOSING_TO_OPENING = {")": "(", "]": "[", "}": "{"}
_OPENING = frozenset(_CLOSING_TO_OPENING.values())


def is_balanced(expression: str) -> bool:
    """Return ``True`` if all brackets in ``expression`` are balanced.

    Args:
        expression: Text that may contain ``()``, ``[]`` and ``{}``.

    Returns:
        Whether every bracket is properly opened, closed and nested.
    """
    stack: list[str] = []
    for char in expression:
        if char in _OPENING:
            stack.append(char)
        elif char in _CLOSING_TO_OPENING:
            if not stack or stack.pop() != _CLOSING_TO_OPENING[char]:
                return False
    return not stack
```

---

### 2. Infix to Postfix Conversion

Infix expressions rely on implicit operator precedence and parentheses for evaluation. Converting to postfix (Reverse Polish Notation) maintains operand order but uses a stack to rearrange operator positions, entirely removing the need for parentheses. Operands are single alphanumeric characters. The operator `^` is right-associative, so `A^B^C` becomes `ABC^^`, while `+`, `-`, `*` and `/` are left-associative.

Source: [`expression_evaluation.py`](implementation/expression_evaluation.py)

```python
Number = Union[int, float]


@dataclass(frozen=True)
class _Operator:
    """Precedence, associativity and behaviour of a binary operator."""

    precedence: int
    right_associative: bool
    apply: Callable[[Number, Number], Number]


_OPERATORS: dict[str, _Operator] = {
    "+": _Operator(1, False, operator.add),
    "-": _Operator(1, False, operator.sub),
    "*": _Operator(2, False, operator.mul),
    "/": _Operator(2, False, operator.truediv),
    "^": _Operator(3, True, operator.pow),
}


def _should_pop(stacked: str, incoming: str) -> bool:
    """Return ``True`` if ``stacked`` must be applied before ``incoming``."""
    on_stack = _OPERATORS[stacked]
    arriving = _OPERATORS[incoming]
    if arriving.right_associative:
        return on_stack.precedence > arriving.precedence
    return on_stack.precedence >= arriving.precedence


def infix_to_postfix(expression: str) -> str:
    """Convert an infix expression to postfix notation.

    Args:
        expression: Infix expression whose operands are single alphanumeric
            characters, e.g. ``"A*B-(C+D)"``.

    Returns:
        The equivalent postfix expression, e.g. ``"AB*CD+-"``.

    Raises:
        ValueError: On unmatched parentheses or unexpected characters.
    """
    stack: list[str] = []
    output: list[str] = []
    for position, char in enumerate(expression):
        if char.isspace():
            continue
        if char.isalnum():
            output.append(char)
        elif char == "(":
            stack.append(char)
        elif char == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise ValueError(f"unmatched ')' at position {position}")
            stack.pop()  # discard the matching '('
        elif char in _OPERATORS:
            while stack and stack[-1] != "(" and _should_pop(stack[-1], char):
                output.append(stack.pop())
            stack.append(char)
        else:
            raise ValueError(f"unexpected character {char!r} at position {position}")
    while stack:
        top = stack.pop()
        if top == "(":
            raise ValueError("unmatched '('")
        output.append(top)
    return "".join(output)
```

---

### 3. Postfix Evaluation

Evaluating a postfix expression involves scanning the expression from left to right. When an operand is parsed, it is pushed onto the stack; when an operator is parsed, the top two operands are popped, the operator is applied to them, and the resulting value is pushed back. Operands are single digits, and a malformed expression raises `ValueError`.

Initially the stack is empty. Now, the first three characters scanned are $1, 2 \text{ and } 3$, which are operands. They will be pushed into the stack in that order.

![Stack_Expression show-in-dark](assets/stack_expr_1_dark.svg#gh-light-mode-only)
![Stack_Expression show-in-light](assets/stack_expr_1_light.svg#gh-dark-mode-only)

The next character scanned is “\*”, which is an operator. Thus, we pop the top two elements from the stack and perform the “\*” operation with the two operands. The second operand will be the first element that is popped.

![Stack_Expression show-in-dark](assets/stack_expr_2_dark.svg#gh-light-mode-only)
![Stack_Expression show-in-light](assets/stack_expr_2_light.svg#gh-dark-mode-only)

The value of the expression $(2\times3)$ that has been evaluated $(6)$ is pushed into the stack.

![Stack_Expression show-in-dark](assets/stack_expr_3_dark.svg#gh-light-mode-only)
![Stack_Expression show-in-light](assets/stack_expr_3_light.svg#gh-dark-mode-only)

The next character scanned is “+”, which is an operator. Thus, we pop the top two elements from

![Stack_Expression show-in-dark](assets/stack_expr_4_dark.svg#gh-light-mode-only)
![Stack_Expression show-in-light](assets/stack_expr_4_light.svg#gh-dark-mode-only)

The value of the expression $(1+6)$ that has been evaluated $(7)$ is pushed into the stack.

![Stack_Expression show-in-dark](assets/stack_expr_5_dark.svg#gh-light-mode-only)
![Stack_Expression show-in-light](assets/stack_expr_5_light.svg#gh-dark-mode-only)

The next character scanned is “5”, which is added to the stack.

![Stack_Expression show-in-dark](assets/stack_expr_6_dark.svg#gh-light-mode-only)
![Stack_Expression show-in-light](assets/stack_expr_6_light.svg#gh-dark-mode-only)

The next character scanned is “-”, which is an operator. Thus, we pop the top two elements from the stack and perform the “-” operation with the two operands. The second operand will be the first element that is popped.

![Stack_Expression show-in-dark](assets/stack_expr_7_dark.svg#gh-light-mode-only)
![Stack_Expression show-in-light](assets/stack_expr_7_light.svg#gh-dark-mode-only)

The value of the $expression(7-5)$ that has been $evaluated(23)$ is pushed into the stack.

![Stack_Expression show-in-dark](assets/stack_expr_8_dark.svg#gh-light-mode-only)
![Stack_Expression show-in-light](assets/stack_expr_8_light.svg#gh-dark-mode-only)

Now, since all the characters are scanned, the remaining element in the stack (there will be only one element in the stack) will be returned. End result:

- Postfix String : $123*+5$
- Result : $2$

Source: [`expression_evaluation.py`](implementation/expression_evaluation.py)

```python
def _apply_operator(symbol: str, values: list[Number]) -> None:
    """Pop two operands, apply ``symbol`` to them, and push the result."""
    if len(values) < 2:
        raise ValueError(f"operator {symbol!r} is missing an operand")
    right = values.pop()
    left = values.pop()
    values.append(_OPERATORS[symbol].apply(left, right))


def evaluate_postfix(expression: str) -> Number:
    """Evaluate a postfix expression of single-digit operands.

    Args:
        expression: Postfix expression, e.g. ``"123*+5-"``.

    Returns:
        The numeric value of the expression.

    Raises:
        ValueError: If the expression is malformed or contains an unexpected
            character.
        ZeroDivisionError: On division by zero.
    """
    stack: list[Number] = []
    for position, char in enumerate(expression):
        if char.isspace():
            continue
        if char in string.digits:
            stack.append(int(char))
        elif char in _OPERATORS:
            _apply_operator(char, stack)
        else:
            raise ValueError(f"unexpected character {char!r} at position {position}")
    if len(stack) != 1:
        raise ValueError("malformed postfix expression")
    return stack[0]
```

---

### 4. Evaluating Infix Expression in One Pass

Evaluating an infix expression in a single pass can be achieved by maintaining two separate stacks: one for numerical values and one for operators. This eliminates the necessity of a separate postfix conversion phase. Operands may have several digits, and when the scan ends the single value left on the value stack is the result.

Source: [`expression_evaluation.py`](implementation/expression_evaluation.py)

```python
def evaluate_infix(expression: str) -> Number:
    """Evaluate an infix expression in a single left-to-right pass.

    Args:
        expression: Infix expression of non-negative integers, the operators
            ``+ - * / ^``, parentheses and optional whitespace.

    Returns:
        The numeric value of the expression.

    Raises:
        ValueError: If the expression is malformed, has unmatched
            parentheses, or contains an unexpected character.
        ZeroDivisionError: On division by zero.
    """
    values: list[Number] = []
    operators: list[str] = []
    index = 0
    while index < len(expression):
        char = expression[index]
        if char.isspace():
            index += 1
        elif char in string.digits:
            start = index
            while index < len(expression) and expression[index] in string.digits:
                index += 1
            values.append(int(expression[start:index]))
        elif char == "(":
            operators.append(char)
            index += 1
        elif char == ")":
            while operators and operators[-1] != "(":
                _apply_operator(operators.pop(), values)
            if not operators:
                raise ValueError(f"unmatched ')' at position {index}")
            operators.pop()  # discard the matching '('
            index += 1
        elif char in _OPERATORS:
            while operators and operators[-1] != "(" and _should_pop(operators[-1], char):
                _apply_operator(operators.pop(), values)
            operators.append(char)
            index += 1
        else:
            raise ValueError(f"unexpected character {char!r} at position {index}")
    while operators:
        symbol = operators.pop()
        if symbol == "(":
            raise ValueError("unmatched '('")
        _apply_operator(symbol, values)
    if len(values) != 1:
        raise ValueError("malformed infix expression")
    return values[0]
```

---

### 5. GetMinimum() in O(1)

To support O(1) minimum retrieval, an auxiliary minimum stack (`minStack`) tracks the minimum value corresponding to each node in the main stack. During a push, the lesser of the new element or the current top of the minimum stack is duplicated on `minStack`.

Source: [`min_stack.py`](implementation/min_stack.py)

```python
class _SupportsLessOrEqual(Protocol):
    def __le__(self, other: Any) -> bool: ...


T = TypeVar("T", bound=_SupportsLessOrEqual)


class MinStack(Generic[T]):
    """Stack whose minimum is available in O(1) via an auxiliary stack."""

    def __init__(self) -> None:
        self._elements: list[T] = []
        self._minimums: list[T] = []

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        self._elements.append(item)
        if self._minimums and self._minimums[-1] <= item:
            self._minimums.append(self._minimums[-1])
        else:
            self._minimums.append(item)

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._elements:
            raise IndexError("pop from empty stack")
        self._minimums.pop()
        return self._elements.pop()

    def get_minimum(self) -> T:
        """Return the smallest item in the stack.

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._minimums:
            raise IndexError("get_minimum from empty stack")
        return self._minimums[-1]

    def __len__(self) -> int:
        return len(self._elements)
```

---

### 6. Space-Optimized GetMinimum()

The space usage of the auxiliary stack can be significantly optimized by only pushing new elements onto `minStack` when they are less than or equal to the current minimum. This avoids storing redundant duplicates of the minimum value. `CompactMinStack` extends `MinStack`, overriding `push` and `pop` and inheriting `get_minimum`.

Source: [`min_stack.py`](implementation/min_stack.py)

```python
class CompactMinStack(MinStack[T]):
    """``MinStack`` that avoids storing duplicate minimums."""

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        self._elements.append(item)
        if not self._minimums or item <= self._minimums[-1]:
            self._minimums.append(item)

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._elements:
            raise IndexError("pop from empty stack")
        item = self._elements.pop()
        if item == self._minimums[-1]:
            self._minimums.pop()
        return item
```

---

### 7. Stack Permutations Count

For an empty stack of $n$ unique elements, the number of distinct valid stack permutations that can be generated is characterized by the **Catalan Numbers**. The $n$-th Catalan number can be calculated using the direct equation:

$$C_n = \frac{(2n)!}{n!(n+1)!}$$

For 3 elements, there are exactly 5 valid permutations, whereas for 4 elements there are 14.

---

### 8. Palindrome Array with Middle Character

An array of characters centered around a specific middle character (such as 'X') can be checked for symmetry. Two pointers are initialized at both ends and advanced inward, verifying character equivalence at each position. This solution and the stack-based solution in problem 10 share one module; both require exactly one marker character and raise `ValueError` otherwise.

Source: [`marked_palindrome.py`](implementation/marked_palindrome.py)

```python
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
    """
    _require_single_marker(text, marker)
    left, right = 0, len(text) - 1
    while left < right and text[left] == text[right]:
        left += 1
        right -= 1
    return left >= right
```

---

### 9. Singly Linked List Palindrome

To check if a singly linked list forms a palindrome when moving backward is not permitted, we can either use a recursive stack traversal or leverage the fast and slow pointer technique. By using two pointers, we can find the midpoint, reverse the second half of the linked list, compare it side-by-side with the first half, and then restore the list.

---

### 10. Palindrome Check with Stack

Using a stack allows us to check for palindromes centered around a character (such as 'X') in a single pass. Characters are pushed onto the stack until 'X' is reached; thereafter, each succeeding character is popped from the stack and checked for match.

Source: [`marked_palindrome.py`](implementation/marked_palindrome.py)

```python
def is_marked_palindrome_stack(text: Sequence[str], marker: str = "X") -> bool:
    """Check the marked palindrome using a stack.

    Args:
        text: Sequence of characters containing exactly one ``marker``.
        marker: The character that denotes the middle.

    Returns:
        ``True`` if the characters after the marker mirror those before it.

    Raises:
        ValueError: If ``text`` does not contain exactly one ``marker``.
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
```

---

### 11. Reverse a Stack recursively

A stack can be reversed recursively using only the stack's base operations (`push` and `pop`). Elements are popped off the stack until it is empty; as the recursive stack frames unwind, each element is appended to the bottom of the stack. This takes $O(n^2)$ time and $O(n)$ recursion depth, so very deep stacks can reach Python's recursion limit.

Source: [`reverse_stack.py`](implementation/reverse_stack.py)

```python
T = TypeVar("T")


def _insert_at_bottom(stack: list[T], item: T) -> None:
    """Insert ``item`` at the bottom of ``stack``, preserving the other items."""
    if not stack:
        stack.append(item)
        return
    top = stack.pop()
    _insert_at_bottom(stack, item)
    stack.append(top)


def reverse_stack(stack: list[T]) -> None:
    """Reverse ``stack`` in place using recursion.

    Args:
        stack: A list used as a stack (the last element is the top).
    """
    if not stack:
        return
    top = stack.pop()
    reverse_stack(stack)
    _insert_at_bottom(stack, top)
```

---

### 12. Implement Queue with Two Stacks

A queue can be simulated using two stacks: an inbox stack `S1` and an outbox stack `S2` (`_inbox` and `_outbox` in the code). Enqueueing simply pushes the element onto `S1` in $O(1)$ time, while dequeueing transfers all elements from `S1` to `S2` (reversing their order) whenever `S2` is empty, achieving $O(1)$ amortized cost.

Source: [`queue_stack_conversion.py`](implementation/queue_stack_conversion.py)

```python
T = TypeVar("T")


class QueueUsingTwoStacks(Generic[T]):
    """FIFO queue built from two LIFO stacks."""

    def __init__(self) -> None:
        self._inbox: list[T] = []
        self._outbox: list[T] = []

    def enqueue(self, item: T) -> None:
        """Add ``item`` to the back of the queue."""
        self._inbox.append(item)

    def dequeue(self) -> T:
        """Remove and return the item at the front of the queue.

        Raises:
            IndexError: If the queue is empty.
        """
        if not self._outbox:
            while self._inbox:
                self._outbox.append(self._inbox.pop())
        if not self._outbox:
            raise IndexError("dequeue from empty queue")
        return self._outbox.pop()

    def __len__(self) -> int:
        return len(self._inbox) + len(self._outbox)
```

---

### 13. Implement Stack with Two Queues

A stack can be simulated using two queues: `Q1` and `Q2`. When popping an element, all but the last inserted element are dequeued and shifted into the auxiliary queue, allowing the last element to be isolated and discarded. The implementation keeps one _active_ queue that receives every push; after each pop the two queues swap roles.

Source: [`queue_stack_conversion.py`](implementation/queue_stack_conversion.py)

```python
class StackUsingTwoQueues(Generic[T]):
    """LIFO stack built from two FIFO queues."""

    def __init__(self) -> None:
        self._active: deque[T] = deque()
        self._spare: deque[T] = deque()

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        self._active.append(item)

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._active:
            raise IndexError("pop from empty stack")
        while len(self._active) > 1:
            self._spare.append(self._active.popleft())
        item = self._active.popleft()
        self._active, self._spare = self._spare, self._active
        return item

    def __len__(self) -> int:
        return len(self._active)
```

---

### 14. Two Stacks in One Array

Implementing two stacks within a single array can be done without overflow risks by letting them grow towards each other from opposite ends. Stack 1 starts at index 0 and grows right, while Stack 2 starts at the last index and grows left. In the code, stacks are numbered from 0, so these are stacks `0` and `1`, and overflow occurs only when the whole array is full.

![Two_Stacks_in_one_Array show-in-dark](assets/two_stacks_one_array_dark.svg#gh-light-mode-only)
![Two_Stacks_in_one_Array show-in-light](assets/two_stacks_one_array_light.svg#gh-dark-mode-only)

Source: [`multiple_stacks_in_array.py`](implementation/multiple_stacks_in_array.py)

```python
T = TypeVar("T")


class StackUnderflowError(IndexError):
    """Raised when popping or peeking an empty stack."""


class StackOverflowError(OverflowError):
    """Raised when pushing onto a stack that has no room left."""


class TwoStacksInOneArray(Generic[T]):
    """Two stacks growing toward each other from opposite ends of an array.

    Args:
        capacity: Total number of slots shared by both stacks.

    Raises:
        ValueError: If ``capacity`` is not a positive integer.
    """

    _STEPS = (1, -1)  # direction in which each stack grows

    def __init__(self, capacity: int = 10) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._items: list[Optional[T]] = [None] * capacity
        self._empty_tops = (-1, capacity)  # "top" index of an empty stack
        self._tops = list(self._empty_tops)

    def push(self, stack_id: int, item: T) -> None:
        """Push ``item`` onto stack ``stack_id`` (0 or 1).

        Raises:
            ValueError: If ``stack_id`` is not 0 or 1.
            StackOverflowError: If the array is full.
        """
        self._check_id(stack_id)
        if self._tops[0] + 1 == self._tops[1]:
            raise StackOverflowError("array is full")
        self._tops[stack_id] += self._STEPS[stack_id]
        self._items[self._tops[stack_id]] = item

    def pop(self, stack_id: int) -> T:
        """Remove and return the top item of stack ``stack_id``.

        Raises:
            ValueError: If ``stack_id`` is not 0 or 1.
            StackUnderflowError: If that stack is empty.
        """
        item = self.peek(stack_id)
        self._items[self._tops[stack_id]] = None  # release the reference
        self._tops[stack_id] -= self._STEPS[stack_id]
        return item

    def peek(self, stack_id: int) -> T:
        """Return the top item of stack ``stack_id`` without removing it.

        Raises:
            ValueError: If ``stack_id`` is not 0 or 1.
            StackUnderflowError: If that stack is empty.
        """
        self._check_id(stack_id)
        if self._tops[stack_id] == self._empty_tops[stack_id]:
            raise StackUnderflowError(f"stack {stack_id} is empty")
        return cast(T, self._items[self._tops[stack_id]])

    def size(self, stack_id: int) -> int:
        """Return the number of items in stack ``stack_id``."""
        self._check_id(stack_id)
        return abs(self._tops[stack_id] - self._empty_tops[stack_id])

    @staticmethod
    def _check_id(stack_id: int) -> None:
        if stack_id not in (0, 1):
            raise ValueError("stack_id must be 0 or 1")
```

---

### 15. Three Stacks in One Array

To fit three stacks inside a single array, one stack grows right from index 0, another grows left from the last index, and the third is positioned in the middle. When either outer stack collides with the middle stack, the middle stack is shifted dynamically left or right. In the code the stacks are numbered from 0: `LEFT` (0), `MIDDLE` (1) and `RIGHT` (2). All three support `push`, `pop` and `peek`, and overflow occurs only when the whole array is full.

![Three_Stacks_in_one_Array show-in-dark](assets/three_stacks_one_array_dark.svg#gh-light-mode-only)
![Three_Stacks_in_one_Array show-in-light](assets/three_stacks_one_array_light.svg#gh-dark-mode-only)

Source: [`multiple_stacks_in_array.py`](implementation/multiple_stacks_in_array.py)

```python
class ThreeStacksInOneArray(Generic[T]):
    """Three stacks sharing one array, with a movable middle stack.

    Stack ``LEFT`` (0) and stack ``RIGHT`` (2) grow inward from the array's
    edges; stack ``MIDDLE`` (1) occupies the block ``[_mid_start,
    _mid_start + _mid_size)`` between them and is shifted one slot at a time
    to make room for its neighbours.

    Args:
        capacity: Total number of slots shared by the three stacks.

    Raises:
        ValueError: If ``capacity`` is not a positive integer.
    """

    LEFT = 0
    MIDDLE = 1
    RIGHT = 2

    def __init__(self, capacity: int = 15) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._items: list[Optional[T]] = [None] * capacity
        self._left_top = -1  # index of the left stack's top; -1 when empty
        self._right_top = capacity  # index of the right stack's top; capacity when empty
        self._mid_start = capacity // 3
        self._mid_size = 0

    def push(self, stack_id: int, item: T) -> None:
        """Push ``item`` onto stack ``stack_id`` (0, 1 or 2).

        Raises:
            ValueError: If ``stack_id`` is not 0, 1 or 2.
            StackOverflowError: If the array is full.
        """
        self._check_id(stack_id)
        if self._free_slots() == 0:
            raise StackOverflowError("array is full")
        if stack_id == self.LEFT:
            if self._left_top + 1 == self._mid_start:
                self._shift_middle(1)  # no gap on the left: move the middle right
            self._left_top += 1
            self._items[self._left_top] = item
        elif stack_id == self.RIGHT:
            if self._mid_end == self._right_top:
                self._shift_middle(-1)  # no gap on the right: move the middle left
            self._right_top -= 1
            self._items[self._right_top] = item
        else:
            if self._mid_end == self._right_top:
                self._shift_middle(-1)
            self._items[self._mid_end] = item
            self._mid_size += 1

    def pop(self, stack_id: int) -> T:
        """Remove and return the top item of stack ``stack_id``.

        Raises:
            ValueError: If ``stack_id`` is not 0, 1 or 2.
            StackUnderflowError: If that stack is empty.
        """
        item = self.peek(stack_id)
        self._items[self._top_index(stack_id)] = None  # release the reference
        if stack_id == self.LEFT:
            self._left_top -= 1
        elif stack_id == self.RIGHT:
            self._right_top += 1
        else:
            self._mid_size -= 1
        return item

    def peek(self, stack_id: int) -> T:
        """Return the top item of stack ``stack_id`` without removing it.

        Raises:
            ValueError: If ``stack_id`` is not 0, 1 or 2.
            StackUnderflowError: If that stack is empty.
        """
        self._check_id(stack_id)
        if self.size(stack_id) == 0:
            raise StackUnderflowError(f"stack {stack_id} is empty")
        return cast(T, self._items[self._top_index(stack_id)])

    def size(self, stack_id: int) -> int:
        """Return the number of items in stack ``stack_id``."""
        self._check_id(stack_id)
        if stack_id == self.LEFT:
            return self._left_top + 1
        if stack_id == self.RIGHT:
            return self._capacity - self._right_top
        return self._mid_size

    @property
    def _mid_end(self) -> int:
        """Index one past the last item of the middle stack."""
        return self._mid_start + self._mid_size

    def _free_slots(self) -> int:
        return self._right_top - self._left_top - 1 - self._mid_size

    def _top_index(self, stack_id: int) -> int:
        """Return the array index of a non-empty stack's top item."""
        if stack_id == self.LEFT:
            return self._left_top
        if stack_id == self.RIGHT:
            return self._right_top
        return self._mid_end - 1

    def _shift_middle(self, step: int) -> None:
        """Move the middle block one slot right (``step=1``) or left (``-1``)."""
        start, end = self._mid_start, self._mid_end
        if step == 1:
            for index in range(end - 1, start - 1, -1):
                self._items[index + 1] = self._items[index]
            self._items[start] = None
        else:
            for index in range(start, end):
                self._items[index - 1] = self._items[index]
            self._items[end - 1] = None
        self._mid_start += step

    @staticmethod
    def _check_id(stack_id: int) -> None:
        if stack_id not in (0, 1, 2):
            raise ValueError("stack_id must be 0, 1 or 2")
```

---

### 16. Middle Stack Shifting Strategy

An alternative optimization to minimize the number of shift operations for Stack 3 is an alternating push strategy. By pushing even elements to the left and odd elements to the right of the middle stack, Stack 3 is kept balanced in the center of the array, postponing collisions with the boundary stacks.

---

### 17. Multiple (m) Stacks in One Array

To implement $m$ stacks within a single array, the array is partitioned into $m$ equal segments. Each segment is tracked using separate boundary base pointers (`Base[i]`) and top pointer indices (`Top[i]`), allowing each stack to grow independently. In the code these are `_bounds` and `_tops`; the last segment also takes any remainder when the capacity is not divisible by $m$.

![Multiple_Stacks_in_one_Array show-in-dark](assets/m_stacks_one_array_dark.svg#gh-light-mode-only)
![Multiple_Stacks_in_one_Array show-in-light](assets/m_stacks_one_array_light.svg#gh-dark-mode-only)

Source: [`multiple_stacks_in_array.py`](implementation/multiple_stacks_in_array.py)

```python
class MultipleStacksInOneArray(Generic[T]):
    """``m`` stacks, each confined to its own partition of a shared array.

    Args:
        num_stacks: Number of stacks, ``m``.
        capacity: Total number of slots; must be at least ``num_stacks``.

    Raises:
        ValueError: If ``num_stacks`` is not positive or ``capacity`` is
            smaller than ``num_stacks``.
    """

    def __init__(self, num_stacks: int, capacity: int) -> None:
        if num_stacks <= 0:
            raise ValueError("num_stacks must be a positive integer")
        if capacity < num_stacks:
            raise ValueError("capacity must be at least num_stacks")
        self._num_stacks = num_stacks
        self._items: list[Optional[T]] = [None] * capacity
        partition = capacity // num_stacks
        # Stack i owns the slots [_bounds[i], _bounds[i + 1]).
        self._bounds = [i * partition for i in range(num_stacks)] + [capacity]
        self._tops = self._bounds[:-1]  # next free slot of each stack

    def push(self, stack_id: int, item: T) -> None:
        """Push ``item`` onto stack ``stack_id``.

        Raises:
            ValueError: If ``stack_id`` is out of range.
            StackOverflowError: If that stack's partition is full.
        """
        self._check_id(stack_id)
        if self._tops[stack_id] == self._bounds[stack_id + 1]:
            raise StackOverflowError(f"stack {stack_id} is full")
        self._items[self._tops[stack_id]] = item
        self._tops[stack_id] += 1

    def pop(self, stack_id: int) -> T:
        """Remove and return the top item of stack ``stack_id``.

        Raises:
            ValueError: If ``stack_id`` is out of range.
            StackUnderflowError: If that stack is empty.
        """
        item = self.peek(stack_id)
        self._tops[stack_id] -= 1
        self._items[self._tops[stack_id]] = None  # release the reference
        return item

    def peek(self, stack_id: int) -> T:
        """Return the top item of stack ``stack_id`` without removing it.

        Raises:
            ValueError: If ``stack_id`` is out of range.
            StackUnderflowError: If that stack is empty.
        """
        self._check_id(stack_id)
        if self._tops[stack_id] == self._bounds[stack_id]:
            raise StackUnderflowError(f"stack {stack_id} is empty")
        return cast(T, self._items[self._tops[stack_id] - 1])

    def size(self, stack_id: int) -> int:
        """Return the number of items in stack ``stack_id``."""
        self._check_id(stack_id)
        return self._tops[stack_id] - self._bounds[stack_id]

    def _check_id(self, stack_id: int) -> None:
        if not 0 <= stack_id < self._num_stacks:
            raise ValueError(f"stack_id must be between 0 and {self._num_stacks - 1}")
```

---

### 18. Admissible Stack Permutations

Given an empty stack and elements $1, 2, 3, 4, 5, 6$, executing push (`S`) and pop (`X`) in the sequence `SSSXXSSXSXXX` yields the output sequence `325641`. Conversely, the sequence `154623` is impossible to produce because `2` is pushed before `3` and cannot be popped until `3` has been popped.

---

### 19. Incremental vs Doubling Complexity

Using an incremental strategy of adding $K$ spaces when full results in an average cost of $O(n)$ per push across $n$ operations, as shown by:

$$T(n) = \frac{n}{10} \log n \approx O(n \log n)$$

In contrast, the repeated doubling strategy achieves an amortized complexity of $O(1)$ per push by doubling capacity only $\log n$ times, reducing copy overhead.

---

### 20. Admissible S and X Operation String

For a string of $n$ push (`S`) and $n$ pop (`X`) operations to be admissible on an empty stack, the stack must never undergo underflow. This constraint means that when traversing the string from left to right, the running count of `S` must always be greater than or equal to the count of `X` at every position.

Source: [`admissible_operations.py`](implementation/admissible_operations.py)

```python
_VALID_OPERATIONS = frozenset("SX")


def is_admissible(operations: str) -> bool:
    """Return ``True`` if ``operations`` is an admissible push/pop string.

    Args:
        operations: A string consisting only of ``"S"`` (push) and ``"X"``
            (pop).

    Returns:
        Whether the operations never underflow and leave the stack empty.

    Raises:
        ValueError: If ``operations`` contains any character other than
            ``"S"`` or ``"X"``.
    """
    if not _VALID_OPERATIONS.issuperset(operations):
        raise ValueError("operations may only contain 'S' and 'X'")
    depth = 0
    for operation in operations:
        depth += 1 if operation == "S" else -1
        if depth < 0:
            return False
    return depth == 0
```

---

### 21. Find Merge Point of Two Linked Lists

Finding the intersection point of two merging linked lists of lengths $L_1$ and $L_2$ can be solved using a stack. By traversing both lists and pushing their node addresses onto two separate stacks, we can pop nodes simultaneously until they differ; the last matching address represents the merge node.

![Merging_Linked_Lists show-in-dark](assets/merging_linked_lists_dark.svg#gh-light-mode-only)
![Merging_Linked_Lists show-in-light](assets/merging_linked_lists_light.svg#gh-dark-mode-only)

---

### 22. Finding Spans Naive

The span $S[i]$ of a stock price $A[i]$ on day $i$ is the maximum number of consecutive days preceding $i$ where the price was less than or equal to $A[i]$. The naive approach checks each element by scanning backward, resulting in $O(n^2)$ time complexity.

![stock_span show-in-dark](assets/stock_span_dark.svg#gh-light-mode-only)
![stock_span show-in-light](assets/stock_span_light.svg#gh-dark-mode-only)

Source: [`stock_span.py`](implementation/stock_span.py)

```python
def stock_spans_naive(prices: Sequence[float]) -> list[int]:
    """Compute stock spans by scanning backwards from every day.

    Args:
        prices: Daily prices, oldest first.

    Returns:
        A list where element ``i`` is the span of day ``i``.
    """
    spans: list[int] = []
    for day, price in enumerate(prices):
        span = 1
        while span <= day and prices[day - span] <= price:
            span += 1
        spans.append(span)
    return spans
```

---

### 23. Finding Spans Stack

The span calculation can be optimized to $O(n)$ time using a stack to keep track of the closest day preceding $i$ with a higher stock price. We pop indices from the stack while their corresponding stock prices are less than or equal to the current price, then compute the span as $S[i] = i - P$.

Source: [`stock_span.py`](implementation/stock_span.py)

```python
def stock_spans_stack(prices: Sequence[float]) -> list[int]:
    """Compute stock spans in linear time using a stack of indices.

    Args:
        prices: Daily prices, oldest first.

    Returns:
        A list where element ``i`` is the span of day ``i``.
    """
    spans: list[int] = []
    higher_days: list[int] = []  # indices of days not yet exceeded by a later price
    for day, price in enumerate(prices):
        while higher_days and prices[higher_days[-1]] <= price:
            higher_days.pop()
        previous_higher = higher_days[-1] if higher_days else -1
        spans.append(day - previous_higher)
        higher_days.append(day)
    return spans
```

---

### 24. Largest Rectangle Under Histogram Naive

To find the largest rectangle possible under a histogram, we can evaluate each bar as a potential bottleneck height. The naive approach scans all possible starting and ending bars, resulting in $O(n^2)$ time.

![histogram show-in-dark](assets/histogram_dark.svg#gh-light-mode-only)
![histogram show-in-light](assets/histogram_light.svg#gh-dark-mode-only)

Source: [`largest_rectangle_histogram.py`](implementation/largest_rectangle_histogram.py)

```python
def _validate_heights(heights: Sequence[int]) -> None:
    if any(height < 0 for height in heights):
        raise ValueError("bar heights must be non-negative")


def largest_rectangle_naive(heights: Sequence[int]) -> int:
    """Find the largest rectangle area by trying every pair of bars.

    Args:
        heights: Non-negative bar heights.

    Returns:
        The largest rectangular area under the histogram (0 if it is empty).

    Raises:
        ValueError: If any height is negative.
    """
    _validate_heights(heights)
    max_area = 0
    for start in range(len(heights)):
        min_height = heights[start]
        for end in range(start, len(heights)):
            min_height = min(min_height, heights[end])
            max_area = max(max_area, min_height * (end - start + 1))
    return max_area
```

---

### 25. Largest Rectangle Under Histogram Stack

We can optimize the largest rectangle area calculation to $O(n)$ time using a stack to process yet-unfinished sub-histograms. When the current bar is shorter than the top of the stack, we pop the stack and calculate the area of the rectangle bounded by the popped bar as the height.

Source: [`largest_rectangle_histogram.py`](implementation/largest_rectangle_histogram.py)

```python
def largest_rectangle_stack(heights: Sequence[int]) -> int:
    """Find the largest rectangle area in linear time using a stack.

    Args:
        heights: Non-negative bar heights.

    Returns:
        The largest rectangular area under the histogram (0 if it is empty).

    Raises:
        ValueError: If any height is negative.
    """
    _validate_heights(heights)
    max_area = 0
    open_bars: list[int] = []  # indices of bars that can still be extended
    for index, current in enumerate(chain(heights, (0,))):  # trailing 0 flushes the stack
        while open_bars and heights[open_bars[-1]] > current:
            height = heights[open_bars.pop()]
            left_boundary = open_bars[-1] if open_bars else -1
            max_area = max(max_area, height * (index - left_boundary - 1))
        open_bars.append(index)
    return max_area
```

---

### 26. Stack Growth Direction

To determine if a machine's stack grows upwards (towards higher memory addresses) or downwards (towards lower memory addresses), we can compare the address of a local variable in a calling function with the address of a local variable declared in a nested function.

---

### 27. Pairwise Consecutive Stack Elements

To check if successive pairs of numbers on a stack are consecutive, we can transfer the elements to a queue and then restore them to the stack. This maintains the original order while allowing us to pop pairs and verify that their absolute difference is exactly 1. Pairs are formed starting from the bottom of the stack, and if the stack has an odd number of elements the top element is left unpaired.

Source: [`pairwise_consecutive.py`](implementation/pairwise_consecutive.py)

```python
def are_pairs_consecutive(stack: list[int]) -> bool:
    """Check that successive pairs from the bottom of ``stack`` are consecutive.

    The stack is restored to its original state before returning.

    Args:
        stack: A list used as a stack (the last element is the top).

    Returns:
        ``True`` if every pair of elements differs by exactly 1. An empty or
        single-element stack has no pairs and so returns ``True``.
    """
    queue: deque[int] = deque()
    all_consecutive = True

    # Reverse the stack through the queue so the bottom element is on top.
    while stack:
        queue.append(stack.pop())
    while queue:
        stack.append(queue.popleft())

    # Examine pairs from the (original) bottom, recording them in the queue.
    while stack:
        first = stack.pop()
        queue.append(first)
        if stack:
            second = stack.pop()
            queue.append(second)
            if abs(first - second) != 1:
                all_consecutive = False

    # The queue holds the original bottom-to-top order: restore the stack.
    while queue:
        stack.append(queue.popleft())
    return all_consecutive
```

---

### 28. Recursively Remove Adjacent Duplicates

Adjacent duplicate characters can be removed recursively from a string using a stack simulation. When the current character does not match the character at the top of the stack, we push it; otherwise, we skip all matching characters and pop the duplicate from the stack. Runs are removed from left to right, so removing a run can join its neighbors into a new run: `bccbb` reduces to the empty string.

Source: [`remove_adjacent_duplicates.py`](implementation/remove_adjacent_duplicates.py)

```python
def remove_adjacent_duplicates(text: str) -> str:
    """Remove adjacent duplicate characters from ``text``, recursively.

    Args:
        text: The input string.

    Returns:
        ``text`` with runs of identical adjacent characters removed, leftmost
        first, until no adjacent duplicates remain.
    """
    survivors: list[str] = []
    index = 0
    while index < len(text):
        char = text[index]
        if survivors and survivors[-1] == char:
            while index < len(text) and text[index] == char:
                index += 1
            survivors.pop()
        else:
            survivors.append(char)
            index += 1
    return "".join(survivors)
```

---

### 29. Replace with Nearest Greater Element Naive

To replace every element in an array with its nearest greater element on the right, we can scan the remaining elements for each position. The naive approach uses nested loops, resulting in $O(n^2)$ time complexity. Elements with no greater element to their right are replaced with `-1`.

Source: [`nearest_greater_element.py`](implementation/nearest_greater_element.py)

```python
NO_GREATER_ELEMENT = -1


def nearest_greater_naive(values: Sequence[int]) -> list[int]:
    """Find each element's nearest greater right neighbour by scanning.

    Args:
        values: The input sequence.

    Returns:
        A list where element ``i`` is the nearest value to the right of
        ``values[i]`` that is greater than it, or ``NO_GREATER_ELEMENT``.
    """
    result: list[int] = []
    for index, value in enumerate(values):
        greater = NO_GREATER_ELEMENT
        for later in range(index + 1, len(values)):
            if values[later] > value:
                greater = values[later]
                break
        result.append(greater)
    return result
```

---

### 30. Replace with Nearest Greater Element Stack

The replacement of elements with their nearest greater neighbor on the right can be optimized to $O(n)$ time using a stack. We traverse the array and push element indices onto the stack; when the current element is greater than the element at the top of the stack, we pop the index and update its result value.

Source: [`nearest_greater_element.py`](implementation/nearest_greater_element.py)

```python
def nearest_greater_stack(values: Sequence[int]) -> list[int]:
    """Find each element's nearest greater right neighbour using a stack.

    Args:
        values: The input sequence.

    Returns:
        A list where element ``i`` is the nearest value to the right of
        ``values[i]`` that is greater than it, or ``NO_GREATER_ELEMENT``.
    """
    result = [NO_GREATER_ELEMENT] * len(values)
    waiting: list[int] = []  # indices still waiting for a greater element
    for index, value in enumerate(values):
        while waiting and values[waiting[-1]] < value:
            result[waiting.pop()] = value
        waiting.append(index)
    return result
```

---

### 31. O(1) Stack with FindMiddle and DeleteMiddle

To support O(1) retrieval and deletion of the middle element of a stack, we can use a doubly linked list with an internal pointer (`mid`) that tracks the middle node. We adjust the `mid` pointer during each push and pop based on whether the total node count is odd or even. For a stack of $n$ items the middle is the item at position $\lfloor n/2 \rfloor$ counting from the top, starting at 0.

Source: [`middle_stack.py`](implementation/middle_stack.py)

```python
T = TypeVar("T")


class _Node(Generic[T]):
    """A doubly linked list node."""

    __slots__ = ("data", "prev", "next")

    def __init__(self, data: T, next_node: Optional[_Node[T]] = None) -> None:
        self.data = data
        self.prev: Optional[_Node[T]] = None
        self.next = next_node


class MiddleStack(Generic[T]):
    """Stack that can report and delete its middle item in O(1) time."""

    def __init__(self) -> None:
        self._head: Optional[_Node[T]] = None  # top of the stack
        self._mid: Optional[_Node[T]] = None
        self._size = 0

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        node = _Node(item, self._head)
        if self._head is not None:
            self._head.prev = node
        self._head = node
        self._size += 1
        if self._mid is None:
            self._mid = node
        elif self._size % 2 == 1:
            self._mid = self._mid.prev  # the middle moves toward the top

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if self._head is None:
            raise IndexError("pop from empty stack")
        node = self._head
        self._head = node.next
        if self._head is not None:
            self._head.prev = None
        self._size -= 1
        mid = self._mid
        if self._size == 0 or mid is None:
            self._mid = None
        elif self._size % 2 == 0:
            self._mid = mid.next  # the middle moves toward the bottom
        return node.data

    def peek(self) -> T:
        """Return the top item without removing it.

        Raises:
            IndexError: If the stack is empty.
        """
        if self._head is None:
            raise IndexError("peek from empty stack")
        return self._head.data

    def find_middle(self) -> T:
        """Return the middle item without removing it.

        Raises:
            IndexError: If the stack is empty.
        """
        if self._mid is None:
            raise IndexError("find_middle from empty stack")
        return self._mid.data

    def delete_middle(self) -> T:
        """Remove and return the middle item.

        Raises:
            IndexError: If the stack is empty.
        """
        middle = self._mid
        if middle is None:
            raise IndexError("delete_middle from empty stack")
        before, after = middle.prev, middle.next
        if before is not None:
            before.next = after
        else:
            self._head = after
        if after is not None:
            after.prev = before
        self._mid = after if self._size % 2 == 1 else before
        self._size -= 1
        return middle.data

    def __len__(self) -> int:
        return self._size
```

---

[[chapter-3-linked-lists.md|← Previous]] · [[chapter-5-queues.md|Next →]]
