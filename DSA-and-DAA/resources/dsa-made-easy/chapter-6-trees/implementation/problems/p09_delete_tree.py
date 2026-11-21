"""Delete a binary tree (Problem 9).

Problem
-------
Delete every node of a binary tree. Children must be released before their
parent, otherwise the parent's links to them are lost first.

Solutions
---------
``delete_binary_tree``
    PostOrder traversal: delete both subtrees, then unlink the node. It needs
    no extra storage besides the recursion stack. O(n) time, O(h) stack.
``delete_binary_tree_iterative``
    Unlinks nodes with an explicit stack, so a degenerate (list-shaped) tree
    cannot exceed the recursion limit. O(n) time, O(h) extra space on a
    balanced tree.

Python reclaims memory automatically once no references remain; "deleting"
therefore means dropping every link so that the nodes become unreachable.
"""

from __future__ import annotations

from typing import Generic, TypeVar

__all__ = [
    "BinaryTreeNode",
    "delete_binary_tree",
    "delete_binary_tree_iterative",
]


T = TypeVar("T")


class BinaryTreeNode(Generic[T]):
    """A binary tree node with ``data`` and optional ``left`` and ``right`` children."""

    __slots__ = ("data", "left", "right")

    def __init__(
        self,
        data: T,
        left: BinaryTreeNode[T] | None = None,
        right: BinaryTreeNode[T] | None = None,
    ) -> None:
        self.data = data
        self.left = left
        self.right = right


def delete_binary_tree(root: BinaryTreeNode[T] | None) -> None:
    """Delete the whole tree recursively.

    First delete both subtrees, then release the current node. Python has no
    ``free``, so "release" means detaching the node's child links; once the
    caller drops its own reference to the root (``root = None``), the garbage
    collector reclaims every node.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> delete_binary_tree(tree)
        >>> tree.left is None, tree.right is None
        (True, True)
        >>> delete_binary_tree(None)
    """
    if root is None:
        return
    # first delete both subtrees
    delete_binary_tree(root.left)
    delete_binary_tree(root.right)
    # release the current node only after its subtrees are gone
    root.left = None
    root.right = None


def delete_binary_tree_iterative(root: BinaryTreeNode[T] | None) -> None:
    """Delete the whole tree by detaching every node from its children.

    The caller should drop its own reference to the root afterwards, for
    example ``root = None``; after that nothing refers to the nodes and they
    are garbage collected. The root node object itself is left as an empty
    single node, so it is safe to keep using it.

    Examples:
        >>> tree = BinaryTreeNode(1, BinaryTreeNode(2, BinaryTreeNode(4)), BinaryTreeNode(3))
        >>> delete_binary_tree_iterative(tree)
        >>> tree.left is None, tree.right is None
        (True, True)
        >>> delete_binary_tree_iterative(None)
    """
    if root is None:
        return
    stack: list[BinaryTreeNode[T]] = [root]
    while stack:
        node = stack.pop()
        if node.left is not None:
            stack.append(node.left)
            node.left = None
        if node.right is not None:
            stack.append(node.right)
            node.right = None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
