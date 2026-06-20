from nbhelp import md, code

CELLS = [
    # 1. Intuition
    md(
        """## 7. Trees & BSTs

**Intuition**

A *tree* is hierarchical data: a root node, each node pointing to children. A
*binary tree* gives each node at most two children (`left`, `right`).

The mental model that unlocks trees is **recursion mirrors structure**: a tree
is "a node, plus a left subtree, plus a right subtree" — and a subtree is just
a smaller tree. So most tree algorithms read as *"solve the children, then
combine"*. You rarely loop; you recurse, and the call stack tracks where you
are in the tree.

Two ways to walk a tree:

- **DFS (depth-first)** — go as deep as possible before backing up. Natural via
  recursion (or an explicit stack). Variants: *inorder* (left, node, right),
  *preorder* (node, left, right), *postorder* (left, right, node).
- **BFS (breadth-first)** — visit level by level. Done with a **queue** (a
  `collections.deque`): pop a node, enqueue its children, repeat.

A **Binary Search Tree (BST)** adds an ordering invariant: for every node,
`left subtree values < node.val < right subtree values`. This makes search
O(h) — at each node you discard half the tree, like binary search. An
*inorder* traversal of a BST yields values in **sorted order**.

**When to use:** hierarchical / nested data, or when you need ordered data with
fast insert/search/delete (a balanced BST gives O(log n) for all three).

**Recognition tell:** "hierarchical data", "depth", "path", "ancestor",
"subtree" → think **DFS / recursion**. "level by level", "shortest path in an
unweighted graph", "nearest" → think **BFS / queue**. "search ordered data",
"kth smallest", "range" → think **BST**.

**Tiny worked example** — the BST

```
    2
   / \\
  1   3
```

Inorder visits: go left (1), then node (2), then right (3) → `[1, 2, 3]`,
which is sorted. That sorted-output property is the heart of BST reasoning.
"""
    ),

    # 2. Reference definitions
    code(
        '''# ---- Reference definitions: reuse these throughout the topic ----
from collections import deque


class TreeNode:
    """A single binary-tree node: a value plus up to two children."""

    def __init__(self, val=0, left=None, right=None):
        self.val = val        # the payload stored at this node
        self.left = left      # left child (a TreeNode) or None
        self.right = right    # right child (a TreeNode) or None


def build_tree(level_order):
    """Build a binary tree from a level-order list (BFS layout).

    `level_order` lists node values top-to-bottom, left-to-right, using
    None for a missing child. Crucially, we only reserve child slots for
    nodes that actually exist — a None placeholder has no children of its
    own. Returns the root TreeNode (or None for an empty list).

    Example: [2, 1, 3] ->     2
                             / \\
                            1   3
    """
    if not level_order:                     # empty input -> empty tree
        return None

    # First value is the root. We pull values off the list with an index.
    root = TreeNode(level_order[0])
    queue = deque([root])                   # parents waiting for children
    i = 1                                   # next value to consume

    while queue and i < len(level_order):
        node = queue.popleft()              # the parent we are filling in

        # Attach the left child if a value is present (and not None).
        if i < len(level_order) and level_order[i] is not None:
            node.left = TreeNode(level_order[i])
            queue.append(node.left)         # it may have children too
        i += 1

        # Attach the right child the same way.
        if i < len(level_order) and level_order[i] is not None:
            node.right = TreeNode(level_order[i])
            queue.append(node.right)
        i += 1

    return root


def inorder(root):
    """Return the inorder traversal (left -> node -> right) as a list.

    Recursive: solve the left subtree, visit this node, solve the right
    subtree, then combine. For a BST this yields values in sorted order.
    """
    if root is None:                        # base case: empty subtree
        return []
    # Combine: everything on the left, then me, then everything on the right.
    return inorder(root.left) + [root.val] + inorder(root.right)
'''
    ),

    # 3. Dry-run trace
    code(
        '''# ---- DRY-RUN TRACE: watch inorder produce sorted output on a BST ----
#
#         4
#        / \\
#       2   6
#      / \\ / \\
#     1  3 5  7
bst = build_tree([4, 2, 6, 1, 3, 5, 7])

print("Tree (level-order): [4, 2, 6, 1, 3, 5, 7]")
print()
print("inorder recursion does: left subtree -> node -> right subtree")
print("  visit 4's left subtree (rooted at 2)...")
print("    visit 2's left subtree (rooted at 1) -> 1")
print("    visit node 2 -> 2")
print("    visit 2's right subtree (rooted at 3) -> 3")
print("  visit node 4 -> 4")
print("  visit 4's right subtree (rooted at 6)...")
print("    visit 6's left subtree (rooted at 5) -> 5")
print("    visit node 6 -> 6")
print("    visit 6's right subtree (rooted at 7) -> 7")
print()
print("inorder result:", inorder(bst), "  <- sorted, as a BST guarantees")
'''
    ),

    # 4. Complexity & pitfalls
    md(
        """### Complexity & pitfalls

For a tree with **n** nodes and height **h**:

| Operation                          | Time   | Space            | Notes |
|------------------------------------|--------|------------------|-------|
| DFS / BFS full traversal           | O(n)   | O(h) DFS, O(w) BFS | visit every node once; w = max width |
| BST search / insert / delete       | O(h)   | O(h) recursion   | h = log n if balanced, n if skewed |
| Recursion call-stack depth         | —      | O(h)             | a skewed tree can blow the stack |

The key number is **h**, the height. A **balanced** tree has `h = log n`, so
BST operations are O(log n). A **skewed** tree (every node has one child) has
`h = n`, degrading everything to O(n) — a BST can be as slow as a linked list.

**Pitfalls**

1. **Forgetting the `None` base case.** Every recursion must handle `root is
   None` (empty subtree). Skip it and you crash on a leaf's missing child.
2. **Mutating shared state in recursion.** When accumulating results (e.g. a
   list passed down), be deliberate: append to one shared list, or return and
   combine — don't half-do both. Default mutable arguments are a classic trap.
3. **Validating a BST with only a parent check.** Comparing each node to its
   parent is *not enough*: a deep descendant can violate the invariant against
   an ancestor. You must carry down `(low, high)` bounds that tighten as you
   descend.
4. **Confusing "complete level-order list" with "DFS shape".** `None` in a
   level-order list means a missing child at that position, not "skip to the
   next value" — getting this wrong silently builds the wrong tree.
"""
    ),

    # ----- Q1: Maximum Depth of Binary Tree -----
    md(
        """### Question: Maximum Depth of Binary Tree  *(easy)*

Given the root of a binary tree, return its **maximum depth**: the number of
nodes along the longest path from the root down to the farthest leaf.

**Example**

- Input (level-order): `[3, 9, 20, None, None, 15, 7]`

  ```
      3
     / \\
    9  20
       / \\
      15  7
  ```
- Output: `3`  (path 3 -> 20 -> 15)

**Constraints**

- The number of nodes is in `[0, 10^4]`.
- An empty tree (`root is None`) has depth `0`.
"""
    ),
    code(
        '''def max_depth(root):
    """Return the maximum depth of a binary tree.

    Depth = number of nodes on the longest root-to-leaf path.
    An empty tree has depth 0.
    """
    # Your code here
    return 0
'''
    ),
    code(
        '''def max_depth(root):
    """Return the maximum depth (longest root-to-leaf node count)."""
    # Base case: an empty subtree contributes no depth.
    if root is None:
        return 0
    # Recurse: depth of each child subtree, solved independently.
    left = max_depth(root.left)
    right = max_depth(root.right)
    # Combine: this node adds 1 on top of whichever child is deeper.
    return 1 + max(left, right)
'''
    ),
    code(
        '''# ---- TESTS: Maximum Depth of Binary Tree ----
assert max_depth(build_tree([3, 9, 20, None, None, 15, 7])) == 3
assert max_depth(build_tree([])) == 0          # edge: empty tree / None root
assert max_depth(None) == 0                    # edge: explicit None
assert max_depth(build_tree([42])) == 1        # edge: single node
assert max_depth(build_tree([1, 2, None, 3, None, 4])) == 4  # edge: skewed left
assert max_depth(build_tree([1, 2, 3, 4, 5, 6, 7])) == 3     # balanced
print("✅ Maximum Depth of Binary Tree passed")
'''
    ),

    # ----- Q2: Validate Binary Search Tree -----
    md(
        """### Question: Validate Binary Search Tree  *(medium)*

Given the root of a binary tree, determine whether it is a **valid BST**. A
valid BST requires that for *every* node, **all** values in its left subtree are
strictly less than the node, and **all** values in its right subtree are
strictly greater — not just its immediate children.

**Example**

- Input: `[2, 1, 3]` → `True`

  ```
      2
     / \\
    1   3
  ```
- Input: `[5, 1, 4, None, None, 3, 6]` → `False`  (4 is in 5's right subtree but
  4 < 5; and 3 sits under 5 on the right yet 3 < 5)

**Constraints**

- The number of nodes is in `[0, 10^4]`.
- An empty tree is a valid BST.
- Solve it by carrying down `(low, high)` bounds.
"""
    ),
    code(
        '''def is_valid_bst(root):
    """Return True if the tree is a valid binary search tree.

    Every node must satisfy left-subtree < node < right-subtree, for the
    whole subtree (not just direct children).
    """
    # Your code here
    return True
'''
    ),
    code(
        '''def is_valid_bst(root):
    """Validate a BST by passing down an open interval (low, high).

    Each node must lie strictly inside (low, high). As we descend:
      - going left tightens the *upper* bound to the current node's value,
      - going right tightens the *lower* bound to the current node's value.
    Using None for "no bound yet" lets the root accept any value.
    """

    def check(node, low, high):
        # An empty subtree never violates the invariant.
        if node is None:
            return True
        # This node must be strictly within the allowed open interval.
        if low is not None and node.val <= low:
            return False
        if high is not None and node.val >= high:
            return False
        # Left subtree: values must stay below node.val (upper bound = node.val).
        # Right subtree: values must stay above node.val (lower bound = node.val).
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    return check(root, None, None)
'''
    ),
    code(
        '''# ---- TESTS: Validate Binary Search Tree ----
assert is_valid_bst(build_tree([2, 1, 3])) is True
assert is_valid_bst(build_tree([5, 1, 4, None, None, 3, 6])) is False  # bound violation
assert is_valid_bst(build_tree([])) is True            # edge: empty tree
assert is_valid_bst(None) is True                      # edge: explicit None
assert is_valid_bst(build_tree([1])) is True           # edge: single node
# edge: skewed but still valid (strictly increasing chain to the right)
assert is_valid_bst(build_tree([1, None, 2, None, 3])) is True
# edge: equal values are NOT allowed (strict inequality)
assert is_valid_bst(build_tree([2, 2])) is False
# classic trap: passes parent-only check, fails ancestor bound
assert is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7])) is False
print("✅ Validate Binary Search Tree passed")
'''
    ),

    # ----- Q3: Binary Tree Level Order Traversal -----
    md(
        """### Question: Binary Tree Level Order Traversal  *(harder)*

Given the root of a binary tree, return its **level-order traversal** as a list
of lists: the values of the nodes at each depth, top to bottom, left to right.

**Example**

- Input: `[3, 9, 20, None, None, 15, 7]`

  ```
      3
     / \\
    9  20
       / \\
      15  7
  ```
- Output: `[[3], [9, 20], [15, 7]]`

**Constraints**

- The number of nodes is in `[0, 2000]`.
- An empty tree returns `[]`.
- Use BFS with a `collections.deque` (process the tree one level at a time).
"""
    ),
    code(
        '''def level_order(root):
    """Return level-order traversal as a list of lists (top to bottom).

    Each inner list holds one level's values, left to right.
    """
    # Your code here
    return []
'''
    ),
    code(
        '''def level_order(root):
    """BFS level-order traversal using a queue (collections.deque).

    The trick is to snapshot the queue's size at the start of each loop:
    that count is exactly how many nodes are on the current level. We pop
    that many, collect their values, and enqueue their children for the
    next level.
    """
    if root is None:                 # empty tree -> no levels
        return []

    result = []
    queue = deque([root])            # holds all nodes of the current frontier

    while queue:
        level_size = len(queue)      # nodes on THIS level, fixed before popping
        level_vals = []
        for _ in range(level_size):
            node = queue.popleft()   # next node, left to right
            level_vals.append(node.val)
            # Enqueue children -> they form the next level, in order.
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        result.append(level_vals)    # one complete level done

    return result
'''
    ),
    code(
        '''# ---- TESTS: Binary Tree Level Order Traversal ----
assert level_order(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
assert level_order(build_tree([])) == []               # edge: empty tree
assert level_order(None) == []                         # edge: explicit None
assert level_order(build_tree([1])) == [[1]]           # edge: single node
# edge: skewed tree -> one node per level
assert level_order(build_tree([1, 2, None, 3])) == [[1], [2], [3]]
assert level_order(build_tree([1, 2, 3, 4, 5, 6, 7])) == [[1], [2, 3], [4, 5, 6, 7]]
print("✅ Binary Tree Level Order Traversal passed")
'''
    ),
]
