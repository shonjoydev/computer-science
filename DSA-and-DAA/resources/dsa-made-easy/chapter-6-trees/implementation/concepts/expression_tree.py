"""Expression trees: build from postfix, evaluate, print as infix.

Problem
-------
An *expression tree* is a binary tree whose leaves are operands and whose
internal nodes are operators; each operator's children are its operands. Build
the tree for a postfix (Reverse Polish) expression, then use it.

Solutions
---------
``build_expression_tree``
    Scan the postfix expression with a stack of subtrees. An operand becomes a
    leaf that is pushed. An operator pops two subtrees (the first popped is the
    *right* operand), becomes their parent, and is pushed back. A valid
    expression leaves exactly one tree on the stack. Operands are single
    alphanumeric characters and the operators are ``+ - * / ^``; whitespace is
    ignored. O(n) time and space.
``evaluate``
    PostOrder evaluation: digits are numbers, letters are looked up in a
    ``variables`` mapping, ``^`` is exponentiation. O(n) time, O(h) stack.
``to_infix``
    InOrder rendering with parentheses around every operator node, which makes
    the structure of the tree explicit. O(n) time.
"""

from __future__ import annotations

__all__ = [
    "BinaryTreeNode",
    "build_expression_tree",
    "evaluate",
    "to_infix",
]


class BinaryTreeNode:
    """A node of an expression tree holding an operand or an operator."""

    __slots__ = ("data", "left", "right")

    def __init__(
        self,
        data: str,
        left: BinaryTreeNode | None = None,
        right: BinaryTreeNode | None = None,
    ) -> None:
        self.data = data
        self.left = left
        self.right = right


_OPERATORS = frozenset("+-*/^")


def build_expression_tree(postfix: str) -> BinaryTreeNode:
    """Build the expression tree of a postfix expression and return its root.

    Raises:
        ValueError: If the expression is empty, malformed, or contains an
            unexpected character.

    Examples:
        >>> root = build_expression_tree("ab+c*")
        >>> root.data, root.left.data, root.right.data
        ('*', '+', 'c')
        >>> root.left.left.data, root.left.right.data
        ('a', 'b')
        >>> build_expression_tree("ab+c")  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        ValueError: malformed postfix expression
    """
    stack: list[BinaryTreeNode] = []
    for position, char in enumerate(postfix):
        if char.isspace():
            continue
        if char.isalnum():
            stack.append(BinaryTreeNode(char))
        elif char in _OPERATORS:
            if len(stack) < 2:
                raise ValueError(f"operator {char!r} is missing an operand")
            right = stack.pop()
            left = stack.pop()
            stack.append(BinaryTreeNode(char, left, right))
        else:
            raise ValueError(f"unexpected character {char!r} at position {position}")
    if len(stack) != 1:
        raise ValueError("malformed postfix expression")
    return stack[0]


def evaluate(root: BinaryTreeNode, variables: dict[str, float] | None = None) -> float:
    """Evaluate the tree; letters are looked up in ``variables``.

    Raises:
        KeyError: If a letter has no value.
        ZeroDivisionError: On division by zero.

    Examples:
        >>> tree = build_expression_tree("ABC*+D/")  # (A + B * C) / D
        >>> evaluate(tree, {"A": 2, "B": 3, "C": 4, "D": 7})
        2.0
        >>> evaluate(build_expression_tree("23*4+"))  # 2 * 3 + 4
        10
        >>> evaluate(build_expression_tree("23^"))
        8
    """
    values = variables or {}
    operations = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b,
        "^": lambda a, b: a**b,
    }

    def visit(node: BinaryTreeNode) -> float:
        if node.data in operations:
            return operations[node.data](visit(node.left), visit(node.right))
        return int(node.data) if node.data.isdigit() else values[node.data]

    return visit(root)


def to_infix(root: BinaryTreeNode) -> str:
    """Return the fully parenthesised infix form of the tree.

    Examples:
        >>> to_infix(build_expression_tree("ABC*+D/"))
        '((A+(B*C))/D)'
        >>> to_infix(build_expression_tree("A"))
        'A'
    """
    if root.left is None and root.right is None:
        return root.data
    return f"({to_infix(root.left)}{root.data}{to_infix(root.right)})"


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
