from nbhelp import md, code

CELLS = [
    # ------------------------------------------------------------------ 1
    md(
        """## 6. Linked Lists

**Intuition.** A linked list is a chain of *nodes*. Each node holds a value
and a `next` pointer to the following node. Unlike an array, the elements are
not stored contiguously in memory — you can only reach a node by walking the
pointers from the head.

Mental model: a paper-chain or a treasure hunt. Each clue (node) tells you
where the next clue is. To find clue #7 you must follow clues 1→2→…→7; there
is no random access.

Key properties:
- **O(1) insert / delete given a node** — to splice a node in or out you only
  rewire a couple of `next` pointers; nothing has to shift.
- **O(n) access** — to reach the k-th element you must walk k links.

Two tricks that show up constantly:
- **Dummy-head trick.** Allocate a throwaway node *before* the real head so the
  head is no longer a special case. You rewire `dummy.next` and return it at the
  end. This kills a whole class of null-on-head bugs.
- **Fast / slow pointers.** Advance one pointer two steps for every one step of
  another. When the fast one runs off the end, the slow one sits at the middle.
  The same idea (Floyd's algorithm) detects cycles.

**When to use.** Reach for a linked list (or linked-list *thinking*) when you
need cheap insertion/deletion in the middle of a sequence, when you must rewire
structure in place, or when the problem is about *relative position* (middle,
n-th from the end) rather than indexing.

**Recognition tell.** "In-place pointer rewiring", "detect a cycle", or
"find the middle / n-th from the end" → **linked list, usually with a
two-pointer (fast/slow) technique.**

**Tiny worked example.** List `1 → 2 → 3`. The fast pointer visits 1, 3, then
falls off the end (after two double-steps); the slow pointer visits 1, 2. So
slow stops at `2`, the middle. For an even list `1 → 2 → 3 → 4`, slow lands on
`3` (the second of the two middles)."""
    ),
    # ------------------------------------------------------------------ 2
    code(
        '''# === Reference cell: core linked-list building blocks ===========
# Everything below is DEFINED here and reused by later cells in this
# shared namespace. No top-level prints.


class ListNode:
    """A single node in a singly linked list."""

    def __init__(self, val=0, next=None):
        self.val = val      # the payload stored at this node
        self.next = next    # pointer to the next node (or None at the tail)

    def __repr__(self):
        # Handy for debugging / dry-run traces.
        return f"ListNode({self.val})"


def build_list(values):
    """Build a linked list from a Python list and return its head.

    build_list([1, 2, 3]) -> 1 -> 2 -> 3 -> None
    build_list([])        -> None  (empty list)
    """
    head = None
    # Walk the values in reverse so each new node points at what we built so far.
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_pylist(head):
    """Convert a linked list back into a Python list (for easy comparison)."""
    out = []
    node = head
    while node is not None:   # stop at the tail's None pointer
        out.append(node.val)
        node = node.next
    return out


def middle_node(head):
    """Return the middle node using the fast/slow two-pointer technique.

    For an even-length list this returns the *second* of the two middle nodes,
    because `fast` must take a full double-step to keep going.
    """
    slow = head    # advances 1 step per iteration
    fast = head    # advances 2 steps per iteration
    # When fast (or the node after it) hits None, fast has covered the whole
    # list and slow is exactly halfway.
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow
'''
    ),
    # ------------------------------------------------------------------ 3
    code(
        '''# === Dry-run trace: watch fast/slow march down [1, 2, 3, 4, 5] ===
trace_head = build_list([1, 2, 3, 4, 5])

slow = trace_head
fast = trace_head
step = 0
print(f"start: slow={slow.val}, fast={fast.val}")
while fast is not None and fast.next is not None:
    slow = slow.next
    fast = fast.next.next
    step += 1
    fast_repr = fast.val if fast is not None else None
    print(f"step {step}: slow={slow.val}, fast={fast_repr}")

print("middle is:", middle_node(trace_head).val)   # -> 3
'''
    ),
    # ------------------------------------------------------------------ 4
    md(
        """### Complexity & pitfalls

| Operation                        | Time   | Space |
|----------------------------------|--------|-------|
| Access / search by position      | O(n)   | O(1)  |
| Insert / delete **given a node** | O(1)   | O(1)  |
| Insert / delete at head          | O(1)   | O(1)  |
| Find middle (fast/slow)          | O(n)   | O(1)  |
| Reverse                          | O(n)   | O(1)  |
| Cycle detection (Floyd)          | O(n)   | O(1)  |

**Pitfalls.**
- **Losing the `next` pointer before rewiring.** When reversing, you overwrite
  `node.next`; save `nxt = node.next` *first*, or you lose the rest of the list.
- **Null dereference on `head` / `None`.** Always handle the empty list
  (`head is None`) and guard `fast.next` before reading `fast.next.next`.
- **Off-by-one in fast/slow.** Whether the slow pointer lands on the first or
  second middle depends on where `fast` starts and the loop condition — decide
  deliberately and test both even and odd lengths.
- **Forgetting to terminate the new tail.** After in-place surgery, make sure
  the final node's `next` is `None`, or you create an accidental cycle."""
    ),
    # ------------------------------------------------------------------ Q1 a
    md(
        """### Question: Reverse Linked List  *(easy)*

Given the `head` of a singly linked list, reverse the list and return the new
head.

**Example**

```python
Input:  [1, 2, 3, 4, 5]
Output: [5, 4, 3, 2, 1]
```

**Constraints**
- The number of nodes is in the range `[0, 5000]`.
- `-5000 <= Node.val <= 5000`.
- Must run in O(n) time; aim for O(1) extra space."""
    ),
    # ------------------------------------------------------------------ Q1 b
    code(
        '''# --- STUB: Reverse Linked List -----------------------------------
def reverse_list(head):
    """Reverse a singly linked list and return the new head.

    Args:
        head (ListNode | None): head of the list.
    Returns:
        ListNode | None: head of the reversed list.
    """
    # Your code here
    return head   # placeholder so the cell runs
'''
    ),
    # ------------------------------------------------------------------ Q1 c
    code(
        '''# --- SOLUTION: Reverse Linked List -------------------------------
def reverse_list(head):
    """Iteratively reverse the list by flipping each next-pointer.

    We carry a `prev` pointer (the part already reversed). For each node we:
      1. remember the next node (so we don't lose the rest of the list),
      2. point the current node back at `prev`,
      3. advance prev and curr forward.
    """
    prev = None        # reversed portion starts empty
    curr = head
    while curr is not None:
        nxt = curr.next    # 1. save the rest BEFORE we overwrite the pointer
        curr.next = prev   # 2. flip this node's pointer backwards
        prev = curr        # 3. prev moves up to the node we just handled
        curr = nxt         #    curr moves on to the saved next node
    # When curr is None, prev is the old tail = the new head.
    return prev
'''
    ),
    # ------------------------------------------------------------------ Q1 d
    code(
        '''# --- TESTS: Reverse Linked List ----------------------------------
assert to_pylist(reverse_list(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
assert to_pylist(reverse_list(build_list([]))) == []          # empty / None head
assert to_pylist(reverse_list(build_list([7]))) == [7]        # single node
assert to_pylist(reverse_list(build_list([1, 2]))) == [2, 1]  # two nodes
print("✅ Reverse Linked List passed")
'''
    ),
    # ------------------------------------------------------------------ Q2 a
    md(
        """### Question: Linked List Cycle  *(medium)*

Given the `head` of a linked list, determine whether the list has a cycle —
i.e. some node's `next` pointer points back to an earlier node. Return `True`
if there is a cycle and `False` otherwise.

**Example**

```python
# 3 -> 2 -> 0 -> -4
#      ^---------/      (last node points back to the node with value 2)
Input:  [3, 2, 0, -4], tail connects to index 1
Output: True

Input:  [1, 2]         (no cycle)
Output: False
```

**Constraints**
- The number of nodes is in the range `[0, 10^4]`.
- Use O(1) extra space (Floyd's tortoise and hare)."""
    ),
    # ------------------------------------------------------------------ Q2 b
    code(
        '''# --- STUB: Linked List Cycle -------------------------------------
def has_cycle(head):
    """Return True if the linked list contains a cycle.

    Args:
        head (ListNode | None): head of the list.
    Returns:
        bool
    """
    # Your code here
    return False   # placeholder so the cell runs
'''
    ),
    # ------------------------------------------------------------------ Q2 c
    code(
        '''# --- SOLUTION: Linked List Cycle ---------------------------------
def has_cycle(head):
    """Floyd's tortoise & hare cycle detection.

    Move `slow` one step and `fast` two steps each iteration. If there is a
    cycle, fast eventually laps slow and they meet (like runners on a track).
    If there is no cycle, fast simply runs off the end (hits None).
    """
    slow = head
    fast = head
    # Guard fast and fast.next before the double-step to avoid null deref.
    while fast is not None and fast.next is not None:
        slow = slow.next        # 1 step
        fast = fast.next.next   # 2 steps
        if slow is fast:        # identity check: same node object => cycle
            return True
    return False                # fast reached the end => no cycle
'''
    ),
    # ------------------------------------------------------------------ Q2 d
    code(
        '''# --- TESTS: Linked List Cycle ------------------------------------
# No cycle cases.
assert has_cycle(build_list([])) is False          # empty / None head
assert has_cycle(build_list([1])) is False         # single node, no cycle
assert has_cycle(build_list([1, 2])) is False      # two nodes, no cycle
assert has_cycle(build_list([3, 2, 0, -4])) is False

# Cycle cases: manually wire the tail back to an earlier node.
cyc = build_list([3, 2, 0, -4])
tail = cyc
while tail.next is not None:        # walk to the last node
    tail = tail.next
tail.next = cyc.next                # -4.next -> node with value 2  => cycle
assert has_cycle(cyc) is True

# Single node that points to itself.
self_loop = ListNode(1)
self_loop.next = self_loop
assert has_cycle(self_loop) is True

# Two nodes forming a cycle.
a = ListNode(1)
b = ListNode(2)
a.next = b
b.next = a
assert has_cycle(a) is True

print("✅ Linked List Cycle passed")
'''
    ),
    # ------------------------------------------------------------------ Q3 a
    md(
        """### Question: Reorder List  *(harder)*

You are given the `head` of a singly linked list `L0 → L1 → … → Ln-1 → Ln`.
Reorder it **in place** to:

```
L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → …
```

You may not change node *values* — only rearrange the nodes themselves. The
function returns `None` (it mutates the list in place).

**Example**

```python
Input:  [1, 2, 3, 4]
Output: [1, 4, 2, 3]

Input:  [1, 2, 3, 4, 5]
Output: [1, 5, 2, 4, 3]
```

**Constraints**
- The number of nodes is in the range `[0, 5 * 10^4]`.
- Approach: find the middle (fast/slow), reverse the second half, then merge
  the two halves alternately. O(n) time, O(1) extra space."""
    ),
    # ------------------------------------------------------------------ Q3 b
    code(
        '''# --- STUB: Reorder List ------------------------------------------
def reorder_list(head):
    """Reorder L0->Ln->L1->Ln-1->... in place. Returns None.

    Args:
        head (ListNode | None): head of the list (mutated in place).
    Returns:
        None
    """
    # Your code here
    return None   # placeholder so the cell runs
'''
    ),
    # ------------------------------------------------------------------ Q3 c
    code(
        '''# --- SOLUTION: Reorder List --------------------------------------
def reorder_list(head):
    """Three-phase in-place reorder: find middle, reverse tail, merge.

    Phase 1 - find the middle with fast/slow. For even lengths slow lands on
              the second middle, which cleanly splits the list into a first
              half no longer than the second.
    Phase 2 - reverse the second half (from slow onward).
    Phase 3 - weave the first half and the reversed second half together.
    """
    if head is None or head.next is None:
        return None   # 0 or 1 node: nothing to reorder

    # --- Phase 1: locate the middle node -------------------------------
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    # `slow` is now the head of the second half.

    # --- Phase 2: reverse the second half ------------------------------
    prev = None
    curr = slow
    while curr is not None:
        nxt = curr.next     # save before overwriting
        curr.next = prev    # flip pointer
        prev = curr
        curr = nxt
    second = prev           # head of the reversed second half
    first = head            # head of the (untouched) first half

    # --- Phase 3: merge the two halves alternately ---------------------
    # The second half is the same length or one shorter, so we stop weaving
    # once `second` advances past its tail. We splice one node from each side.
    while second.next is not None:
        # save the next targets on both sides
        first_next = first.next
        second_next = second.next
        # weave: first -> second -> (rest of first)
        first.next = second
        second.next = first_next
        # advance into the rest of each half
        first = first_next
        second = second_next
    # When the halves are equal length the middle node is shared/overlaps;
    # the loop above terminates with a correctly NULL-terminated list.
    return None
'''
    ),
    # ------------------------------------------------------------------ Q3 d
    code(
        '''# --- TESTS: Reorder List -----------------------------------------
def _reorder_to_pylist(values):
    """Helper: build, reorder in place, return the resulting Python list."""
    h = build_list(values)
    ret = reorder_list(h)
    assert ret is None, "reorder_list must mutate in place and return None"
    return to_pylist(h)

# Edge cases.
empty = build_list([])
assert reorder_list(empty) is None
assert to_pylist(empty) == []                 # empty / None head unchanged

assert _reorder_to_pylist([7]) == [7]         # single node
assert _reorder_to_pylist([1, 2]) == [1, 2]   # two nodes (already correct)

# General cases (odd and even lengths).
assert _reorder_to_pylist([1, 2, 3]) == [1, 3, 2]
assert _reorder_to_pylist([1, 2, 3, 4]) == [1, 4, 2, 3]
assert _reorder_to_pylist([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]
assert _reorder_to_pylist([1, 2, 3, 4, 5, 6]) == [1, 6, 2, 5, 3, 4]

print("✅ Reorder List passed")
'''
    ),
]
