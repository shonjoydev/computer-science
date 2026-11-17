"""Infix-to-postfix conversion and expression evaluation.

Problems
--------
1. Convert an infix expression such as A*B-(C+D) to postfix (Reverse
   Polish) notation, which needs no parentheses.
2. Evaluate a postfix expression such as 123*+5-.
3. Evaluate an infix expression in a single pass, without first producing
   postfix.

The supported binary operators are +, -, *, / and ^ (exponentiation).
^ binds tightest and is right-associative; the others are left-associative.
Whitespace is ignored.

Solutions
---------
infix_to_postfix
    Operands go straight to the output; operators wait on a stack until an
    operator of lower precedence (or a closing parenthesis) releases them.
    Operands are single alphanumeric characters.

evaluate_postfix
    Push operands, and on an operator pop two operands, apply it, and push
    the result. Operands are single digits.

evaluate_infix
    Two stacks, one for values and one for operators, evaluate the
    expression in one pass. Operands are non-negative integers of any length.

Complexity: O(n) time and O(n) space for all three.
"""

from __future__ import annotations

import operator
import string
from collections.abc import Callable
from dataclasses import dataclass

__all__ = ["evaluate_infix", "evaluate_postfix", "infix_to_postfix"]

Number = int | float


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

_OPENING = "("


def _should_pop(stacked: str, incoming: str) -> bool:
    """Return True if stacked must be applied before incoming."""
    on_stack = _OPERATORS[stacked]
    arriving = _OPERATORS[incoming]

    if arriving.right_associative:
        return on_stack.precedence > arriving.precedence

    return on_stack.precedence >= arriving.precedence


def _apply_operator(symbol: str, values: list[Number]) -> None:
    """Pop two operands, apply symbol to them, and push the result."""
    if len(values) < 2:
        raise ValueError(f"operator {symbol!r} is missing an operand")

    right = values.pop()
    left = values.pop()

    values.append(_OPERATORS[symbol].apply(left, right))


def _pop_for_incoming_operator(
    incoming: str,
    operators: list[str],
    output: list[str],
) -> None:
    """Move higher-precedence or equal left-associative operators to output."""
    while operators and operators[-1] != _OPENING and _should_pop(operators[-1], incoming):
        output.append(operators.pop())


def _close_postfix_parenthesis(
    position: int,
    operators: list[str],
    output: list[str],
) -> None:
    """Pop operators until the matching opening parenthesis is found."""
    while operators and operators[-1] != _OPENING:
        output.append(operators.pop())

    if not operators:
        raise ValueError(f"unmatched ')' at position {position}")

    operators.pop()


def _process_postfix_character(
    char: str,
    position: int,
    operators: list[str],
    output: list[str],
) -> None:
    """Process one character during infix-to-postfix conversion."""
    if char.isalnum():
        output.append(char)
        return

    if char == _OPENING:
        operators.append(char)
        return

    if char == ")":
        _close_postfix_parenthesis(position, operators, output)
        return

    if char in _OPERATORS:
        _pop_for_incoming_operator(char, operators, output)
        operators.append(char)
        return

    raise ValueError(f"unexpected character {char!r} at position {position}")


def _drain_postfix_operators(operators: list[str], output: list[str]) -> None:
    """Move remaining operators to output, detecting unmatched parentheses."""
    while operators:
        top = operators.pop()

        if top == _OPENING:
            raise ValueError("unmatched '('")

        output.append(top)


def infix_to_postfix(expression: str) -> str:
    """Convert an infix expression to postfix notation.

    Args:
        expression: Infix expression whose operands are single alphanumeric
            characters, e.g. "A*B-(C+D)".

    Returns:
        The equivalent postfix expression, e.g. "AB*CD+-".

    Raises:
        ValueError: On unmatched parentheses or unexpected characters.

    Examples:
        >>> infix_to_postfix("A*B-(C+D)")
        'AB*CD+-'
        >>> infix_to_postfix("A-B-C")
        'AB-C-'
        >>> infix_to_postfix("A^B^C")
        'ABC^^'
        >>> infix_to_postfix("(A+B")  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        ValueError: unmatched '('
    """
    operators: list[str] = []
    output: list[str] = []

    for position, char in enumerate(expression):
        if not char.isspace():
            _process_postfix_character(
                char,
                position,
                operators,
                output,
            )

    _drain_postfix_operators(operators, output)

    return "".join(output)


def evaluate_postfix(expression: str) -> Number:
    """Evaluate a postfix expression of single-digit operands.

    Args:
        expression: Postfix expression, e.g. "123*+5-".

    Returns:
        The numeric value of the expression.

    Raises:
        ValueError: If the expression is malformed or contains an unexpected
            character.
        ZeroDivisionError: On division by zero.

    Examples:
        >>> evaluate_postfix("123*+5-")
        2
        >>> evaluate_postfix("82/")
        4.0
        >>> evaluate_postfix("+")  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        ValueError: operator '+' is missing an operand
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


def _read_integer(expression: str, start: int) -> tuple[int, int]:
    """Read a non-negative integer and return its value and ending index."""
    end = start

    while end < len(expression) and expression[end] in string.digits:
        end += 1

    return int(expression[start:end]), end


def _close_infix_parenthesis(
    position: int,
    operators: list[str],
    values: list[Number],
) -> None:
    """Evaluate operators inside parentheses."""
    while operators and operators[-1] != _OPENING:
        _apply_operator(operators.pop(), values)

    if not operators:
        raise ValueError(f"unmatched ')' at position {position}")

    operators.pop()


def _process_infix_operator(
    symbol: str,
    operators: list[str],
    values: list[Number],
) -> None:
    """Apply pending operators before pushing a new operator."""
    while operators and operators[-1] != _OPENING and _should_pop(operators[-1], symbol):
        _apply_operator(operators.pop(), values)

    operators.append(symbol)


def _process_infix_character(
    expression: str,
    index: int,
    operators: list[str],
    values: list[Number],
) -> int:
    """Process one character and return the next expression index."""
    char = expression[index]

    if char.isspace():
        return index + 1

    if char in string.digits:
        value, next_index = _read_integer(expression, index)
        values.append(value)
        return next_index

    if char == _OPENING:
        operators.append(char)
        return index + 1

    if char == ")":
        _close_infix_parenthesis(index, operators, values)
        return index + 1

    if char in _OPERATORS:
        _process_infix_operator(char, operators, values)
        return index + 1

    raise ValueError(f"unexpected character {char!r} at position {index}")


def _evaluate_remaining_operators(
    operators: list[str],
    values: list[Number],
) -> None:
    """Apply remaining operators and detect unmatched opening parentheses."""
    while operators:
        symbol = operators.pop()

        if symbol == _OPENING:
            raise ValueError("unmatched '('")

        _apply_operator(symbol, values)


def evaluate_infix(expression: str) -> Number:
    """Evaluate an infix expression in a single left-to-right pass.

    Args:
        expression: Infix expression of non-negative integers, the operators
            + - * / ^, parentheses and optional whitespace.

    Returns:
        The numeric value of the expression.

    Raises:
        ValueError: If the expression is malformed, has unmatched
            parentheses, or contains an unexpected character.
        ZeroDivisionError: On division by zero.

    Examples:
        >>> evaluate_infix("2 * 3 + 4")
        10
        >>> evaluate_infix("(1 + 2) * 3")
        9
        >>> evaluate_infix("2 ^ 3 ^ 2")
        512
        >>> evaluate_infix("12 / 4 - 1")
        2.0
    """
    values: list[Number] = []
    operators: list[str] = []
    index = 0

    while index < len(expression):
        index = _process_infix_character(
            expression,
            index,
            operators,
            values,
        )

    _evaluate_remaining_operators(operators, values)

    if len(values) != 1:
        raise ValueError("malformed infix expression")

    return values[0]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
