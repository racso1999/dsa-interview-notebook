from nbhelp import md, code

CELLS = [
    md("""## 5. Stacks & Queues

**Intuition**

A **stack** is a LIFO ("last in, first out") pile: you only ever touch the
*top*. Think of a stack of plates — you push a plate on top and pop the top
plate off. In Python a plain `list` is a perfect stack: `append()` pushes and
`pop()` pops, both O(1).

A **queue** is FIFO ("first in, first out"): the first person in line is the
first served. Use `collections.deque` for this — `append()` to add at the back
and `popleft()` to remove from the front are both **O(1)**. (Never use a plain
list as a queue: `list.pop(0)` is O(n) because it shifts every element.)

**The MONOTONIC STACK pattern** is the star of this topic. It answers questions
like "for each element, what is the next greater (or smaller) element to its
right?" You keep a stack whose contents are kept *monotonic* (always increasing
or always decreasing). When a new element breaks the order, you pop the
offenders off — and the new element is precisely the answer for each one you
pop. Each element is pushed and popped at most once, so the whole sweep is
**O(n)** instead of the naive O(n²) pairwise comparison.

**When to use**
- *Stack*: matching/nesting (parentheses, HTML tags), undo history,
  depth-first traversal, expression evaluation.
- *Monotonic stack*: "next greater/smaller", "days until warmer", "largest
  rectangle in histogram", "stock span".
- *Queue (deque)*: level-by-level / breadth-first traversal (BFS), sliding
  windows, scheduling.

**Recognition tell**
> matching / nesting / undo → **stack**
> next-greater / next-warmer / span → **monotonic stack**
> level-by-level / shortest path in unweighted graph / BFS → **queue**

**Tiny worked example** — next greater element of `[2, 1, 2]`:
- `2`: nothing to its right is greater → `-1`
- `1`: the `2` after it is greater → `2`
- `2`: nothing to its right → `-1`

Result: `[-1, 2, -1]`. A monotonic stack lets us compute this in one pass.
"""),

    code('''import collections  # for deque, used by the queue-based questions later

def next_greater(nums):
    """For each element, return the next greater element to its RIGHT,
    or -1 if there is none. Solved with a DECREASING monotonic stack in O(n).

    Idea: walk left to right. The stack holds INDICES of elements that are
    still "waiting" for a greater element. The values at those indices are
    kept in decreasing order from bottom to top. When the current value is
    greater than the value on top of the stack, the current value is the
    answer for that top index, so we pop and record it.
    """
    n = len(nums)
    result = [-1] * n          # default answer is -1 (no greater element)
    stack = []                 # holds INDICES, values strictly decreasing

    for i in range(n):
        # While the current value beats the value at the index on top,
        # the current value IS that index's "next greater" element.
        while stack and nums[i] > nums[stack[-1]]:
            top_index = stack.pop()      # this index has been answered
            result[top_index] = nums[i]  # store the VALUE that beat it
        # Current index now waits for ITS own next greater element.
        stack.append(i)

    # Any indices left on the stack never found a greater element → stay -1.
    return result
'''),

    code('''# DRY-RUN TRACE: watch the stack and result fill in step by step.
trace_nums = [2, 1, 2, 4, 3]
print("input:", trace_nums)
print()

n = len(trace_nums)
result = [-1] * n
stack = []   # holds indices

for i in range(n):
    print(f"step i={i}, value={trace_nums[i]}")
    # Pop every index whose value is beaten by the current value.
    while stack and trace_nums[i] > trace_nums[stack[-1]]:
        top_index = stack.pop()
        result[top_index] = trace_nums[i]
        print(f"   {trace_nums[i]} > nums[{top_index}]={trace_nums[top_index]}"
              f" -> result[{top_index}] = {trace_nums[i]}")
    stack.append(i)
    # Show the stack as (index: value) pairs, plus the result so far.
    stack_view = [f"{idx}:{trace_nums[idx]}" for idx in stack]
    print(f"   stack (idx:val) = {stack_view}")
    print(f"   result so far    = {result}")
    print()

print("final result:", result)
print("matches next_greater():", result == next_greater(trace_nums))
'''),

    md("""### Complexity & pitfalls

| Operation | Structure | Time | Notes |
|---|---|---|---|
| push / pop / peek | stack (`list`) | O(1) | `append`, `pop()`, `lst[-1]` |
| enqueue / dequeue | queue (`deque`) | O(1) | `append`, `popleft` |
| `list.pop(0)` | list-as-queue | **O(n)** | shifts every element — avoid! |
| `next_greater` | monotonic stack | O(n) total | each index pushed & popped once |
| space | stack / queue | O(n) | worst case holds all elements |

**Pitfalls**
1. **`list.pop(0)` for a queue is O(n)** — every dequeue degrades the loop to
   O(n²). Use `collections.deque` and `popleft()` for O(1) front removal.
2. **Peeking/popping an empty stack** raises `IndexError`. Always guard with
   `while stack and ...` or `if stack:` *before* touching `stack[-1]`.
3. **Storing indices vs values.** A monotonic stack often needs *indices* (so
   you can compute distances, e.g. "days to wait") not raw values. Pushing the
   wrong one is the classic bug — decide up front what each frame represents.
4. **Forgetting leftover frames.** Elements still on the stack at the end never
   found their answer; pre-fill the result (with `-1`, `0`, etc.) so they keep
   the correct default.
"""),

    # ---------- Q1: Valid Parentheses (easy) ----------
    md("""### Question: Valid Parentheses  *(easy)*

Given a string `s` containing only the characters `'('`, `')'`, `'{'`, `'}'`,
`'['` and `']'`, determine if the input string is **valid**. A string is valid
when every open bracket is closed by the *same type* of bracket, and brackets
close in the correct order (proper nesting).

**Example**
```
is_valid_parentheses("()[]{}")  -> True
is_valid_parentheses("([)]")    -> False   # wrong order
is_valid_parentheses("(]")      -> False   # mismatched type
is_valid_parentheses("")        -> True    # empty is trivially valid
```

**Constraints**
- `0 <= len(s) <= 10^4`
- `s` consists only of the six bracket characters above.
"""),

    code('''def is_valid_parentheses(s):
    """Return True if every bracket in s is properly matched and nested.

    Use a stack: push each opener, and on each closer check it matches the
    most recent unmatched opener (the top of the stack).
    """
    # Your code here
    return False
'''),

    code('''def is_valid_parentheses(s):
    """Return True if every bracket in s is properly matched and nested.

    Classic stack problem. Scan left to right:
      - an OPENING bracket is pushed onto the stack (it's now "waiting");
      - a CLOSING bracket must match the bracket on TOP of the stack
        (the most recently opened, unclosed bracket).
    If the top doesn't match — or the stack is empty when we see a closer —
    the string is invalid. At the end the stack must be empty (everything
    closed). O(n) time, O(n) space.
    """
    # Map each closing bracket to its required opening bracket.
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []

    for ch in s:
        if ch in pairs:                 # ch is a CLOSING bracket
            # Guard the empty stack first (pitfall #2), then compare.
            if not stack or stack[-1] != pairs[ch]:
                return False            # nothing to match, or wrong type
            stack.pop()                 # matched — discard the opener
        else:                           # ch is an OPENING bracket
            stack.append(ch)

    # Valid only if nothing is left unclosed.
    return not stack
'''),

    code('''# TESTS — Valid Parentheses
assert is_valid_parentheses("()[]{}") is True       # all simple pairs
assert is_valid_parentheses("([])") is True         # proper nesting
assert is_valid_parentheses("([)]") is False        # interleaved / wrong order
assert is_valid_parentheses("(]") is False          # mismatched type
assert is_valid_parentheses("") is True             # EDGE: empty -> valid
assert is_valid_parentheses("(") is False           # EDGE: single opener
assert is_valid_parentheses(")") is False           # EDGE: single closer
assert is_valid_parentheses("(((") is False         # EDGE: all openers
assert is_valid_parentheses(")))") is False         # EDGE: all closers
assert is_valid_parentheses("{[()]}") is True       # deep nesting
print("✅ Valid Parentheses passed")
'''),

    # ---------- Q2: Min Stack (medium) ----------
    md("""### Question: Min Stack  *(medium)*

Design a stack that supports `push`, `pop`, `top`, and retrieving the minimum
element — **all in O(1) time**.

Implement the class `MinStack`:
- `push(x)` — push `x` onto the stack.
- `pop()` — remove the element on top of the stack.
- `top()` — return the element on top of the stack.
- `getMin()` — return the minimum element currently in the stack.

**Example**
```
ms = MinStack()
ms.push(-2); ms.push(0); ms.push(-3)
ms.getMin()   -> -3
ms.pop()
ms.top()      -> 0
ms.getMin()   -> -2
```

**Constraints**
- `pop`, `top`, and `getMin` are always called on a non-empty stack.
- Every operation must run in O(1) time.
"""),

    code('''class MinStack:
    """Stack with O(1) push, pop, top, and getMin."""

    def __init__(self):
        # Your code here
        pass

    def push(self, x):
        # Your code here
        pass

    def pop(self):
        # Your code here
        pass

    def top(self):
        # Your code here
        pass

    def getMin(self):
        # Your code here
        pass
'''),

    code('''class MinStack:
    """Stack with O(1) push, pop, top, and getMin.

    Trick: keep a SECOND stack of running minimums alongside the main stack.
    The naive approach (scan the whole stack on every getMin) would be O(n);
    instead, each main-stack frame remembers the minimum of everything at or
    below it. We store that minimum in a parallel `_mins` stack, so the
    current minimum is always just `_mins[-1]` — O(1).
    """

    def __init__(self):
        self._stack = []   # the actual values
        self._mins = []    # _mins[i] = min of _stack[0 .. i]

    def push(self, x):
        self._stack.append(x)
        # New running minimum = smaller of x and the previous minimum.
        if self._mins:
            self._mins.append(min(x, self._mins[-1]))
        else:
            self._mins.append(x)

    def pop(self):
        # Pop both stacks so they stay in lock-step.
        self._mins.pop()
        return self._stack.pop()

    def top(self):
        return self._stack[-1]

    def getMin(self):
        # The minimum of the entire current stack sits on top of _mins.
        return self._mins[-1]
'''),

    code('''# TESTS — Min Stack (exercise push/pop/top/getMin in sequence)
ms = MinStack()
ms.push(-2)
ms.push(0)
ms.push(-3)
assert ms.getMin() == -3        # min is the most recent push
assert ms.top() == -3
ms.pop()                        # remove -3
assert ms.top() == 0            # top is now 0
assert ms.getMin() == -2        # min recovers to -2 after popping -3

# EDGE: single element
single = MinStack()
single.push(42)
assert single.top() == 42
assert single.getMin() == 42
single.pop()                    # stack now empty again

# EDGE: duplicates and decreasing then increasing sequence
dup = MinStack()
for v in [5, 5, 3, 3, 1]:
    dup.push(v)
assert dup.getMin() == 1
dup.pop()                       # remove 1
assert dup.getMin() == 3        # two 3's remain; min still 3
dup.pop()                       # remove one 3
assert dup.getMin() == 3        # still a 3 left
dup.pop()                       # remove last 3
assert dup.getMin() == 5        # only the two 5's remain
print("✅ Min Stack passed")
'''),

    # ---------- Q3: Daily Temperatures (harder) ----------
    md("""### Question: Daily Temperatures  *(harder)*

Given a list `temps` of daily temperatures, return a list `answer` such that
`answer[i]` is the **number of days you have to wait** after day `i` to get a
warmer temperature. If there is no future day with a warmer temperature, set
`answer[i] = 0`.

**Example**
```
daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73])
  -> [1, 1, 4, 2, 1, 1, 0, 0]
```
(Day 0 is 73; the next warmer day is day 1 → wait 1. Day 2 is 75; the next
warmer is day 6 → wait 4. The last two days never get warmer → 0.)

**Constraints**
- `1 <= len(temps) <= 10^5`
- `30 <= temps[i] <= 100`

This is the "next greater element" pattern, but instead of the value we want
the **distance** to it — so the monotonic stack must store **indices**.
"""),

    code('''def daily_temperatures(temps):
    """Return, for each day, how many days until a warmer temperature (0 if
    none). Use a monotonic stack of INDICES.
    """
    # Your code here
    return [0] * len(temps)
'''),

    code('''def daily_temperatures(temps):
    """For each day, days to wait until a warmer temperature (0 if none).

    NAIVE: for each i, scan forward until temps[j] > temps[i] — O(n^2), too
    slow for n = 10^5.

    MONOTONIC STACK (O(n)): keep a stack of INDICES whose temperatures are in
    DECREASING order. For each new day i, while the current temperature is
    warmer than the temperature at the index on top of the stack, that top day
    has just found its warmer day — and the wait is the index DIFFERENCE
    (i - top_index). Storing indices (not values) is what lets us compute the
    distance. Each index is pushed and popped at most once → O(n).
    """
    n = len(temps)
    answer = [0] * n     # default 0 = "no warmer day ahead"
    stack = []           # holds INDICES, temperatures decreasing top->bottom

    for i in range(n):
        # Resolve every earlier day that is now beaten by today's temperature.
        while stack and temps[i] > temps[stack[-1]]:
            prev = stack.pop()
            answer[prev] = i - prev   # distance in days to the warmer day
        stack.append(i)

    # Indices left on the stack never warmed up → already 0.
    return answer
'''),

    code('''# TESTS — Daily Temperatures
assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]   # strictly increasing
assert daily_temperatures([60, 50, 40, 30]) == [0, 0, 0, 0]   # strictly decreasing
assert daily_temperatures([90]) == [0]                        # EDGE: single day
assert daily_temperatures([70, 70, 70]) == [0, 0, 0]          # EDGE: all equal -> never warmer
assert daily_temperatures([70, 71, 70]) == [1, 0, 0]          # warms then never again
assert daily_temperatures([30, 60, 90, 60, 30]) == [1, 1, 0, 0, 0]  # peak in middle
print("✅ Daily Temperatures passed")
'''),
]
