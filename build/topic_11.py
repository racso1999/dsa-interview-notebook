from nbhelp import md, code

CELLS = [
    md("""## 11. Backtracking

**Intuition.** Backtracking explores a **tree of decisions** depth-first. At
each node you face a set of **choices**; you make one, recurse to explore where
it leads, then **undo** it and try the next. The skeleton is three beats:

- **CHOOSE** — commit to one option (append to the running `path`).
- **EXPLORE** — recurse to make the *next* decision, given that choice.
- **UN-CHOOSE** — undo the choice (pop it back off `path`) so the next sibling
  branch starts from a clean slate.

The "un-choose" is what makes it *back*-tracking: after walking down one branch
you step back up and reuse the same `path` buffer for the next branch instead of
copying state everywhere.

**Pruning.** A branch you can prove can never reach a valid answer is **cut
early** — you simply don't recurse into it. Good pruning is the difference
between a fast solver and one that enumerates the whole tree blindly.

**When to use it.** When you must *construct* every solution by a sequence of
choices and there is no clever formula — typically **enumeration under
constraints**.

**Recognition tell.**
> "Generate **all** combinations / permutations / subsets", or
> "find **all ways / paths / arrangements** that satisfy some constraint"
> → backtracking.

**Tiny worked example — subsets of `[1, 2]`.** Walk index by index; at each
index *choose* whether to include the element. Including 1 then including 2
gives `[1,2]`; un-choosing 2 and stopping gives `[1]`; back up, un-choose 1,
and the right branch yields `[2]` and `[]`. The four leaves of the decision
tree are exactly the four subsets.

**Universal template.**
```
def backtrack(path, choices):
    if <goal reached>:          # base case: record a copy of path
        results.append(path[:])
        return
    for choice in choices:
        if <invalid>: continue  # PRUNE
        path.append(choice)     # CHOOSE
        backtrack(path, ...)    # EXPLORE (recurse on the rest)
        path.pop()              # UN-CHOOSE (undo)
```
"""),

    code('''# ---- Reference: generate all well-formed parentheses with n pairs --------

def generate_parentheses(n):
    """All well-formed strings of `n` pairs of parentheses.

    n: int, the number of pairs.
    Returns: list[str] of every valid arrangement.
    """
    results = []

    # `path` is the partial string built so far; `open_` and `close` count how
    # many '(' and ')' it already contains. Two pruning rules keep every branch
    # legal so we never build a string we'd have to throw away:
    #   - add '(' only while open_ < n         (don't exceed n opens)
    #   - add ')' only while close < open_      (never close more than is open)
    def backtrack(path, open_, close):
        # BASE CASE: used all n opens and closes -> a complete valid string.
        if len(path) == 2 * n:
            results.append("".join(path))
            return

        if open_ < n:                  # PRUNE: only if an open is still allowed
            path.append("(")           # CHOOSE '('
            backtrack(path, open_ + 1, close)   # EXPLORE
            path.pop()                 # UN-CHOOSE (undo the '(')

        if close < open_:              # PRUNE: only if a ')' can legally match
            path.append(")")           # CHOOSE ')'
            backtrack(path, open_, close + 1)   # EXPLORE
            path.pop()                 # UN-CHOOSE (undo the ')')

    backtrack([], 0, 0)
    return results


print("n=3 ->", generate_parentheses(3))
'''),

    code('''# ---- Dry-run trace: watch the decision tree get walked -------------------
# Re-implement the same logic, but PRINT every choice, completion, and prune
# so you can see the depth-first walk and the back-tracking.

def trace_parens(n):
    results = []

    def backtrack(path, open_, close, depth):
        indent = "  " * depth          # indentation = recursion depth
        s = "".join(path)
        if len(path) == 2 * n:
            print(f"{indent}RECORD  '{s}'   <- complete valid string")
            results.append(s)
            return

        # Try adding '(' ...
        if open_ < n:
            print(f"{indent}'{s}' + '('   (choose, open={open_+1})")
            path.append("(")
            backtrack(path, open_ + 1, close, depth + 1)
            path.pop()                 # un-choose
        else:
            print(f"{indent}'{s}' x '('   PRUNED (open == n)")

        # Try adding ')' ...
        if close < open_:
            print(f"{indent}'{s}' + ')'   (choose, close={close+1})")
            path.append(")")
            backtrack(path, open_, close + 1, depth + 1)
            path.pop()                 # un-choose
        else:
            print(f"{indent}'{s}' x ')'   PRUNED (close == open)")

    print(f"=== walking the tree for n={n} ===")
    backtrack([], 0, 0, 0)
    print("results:", results)


trace_parens(2)
'''),

    md("""### Complexity & pitfalls

Backtracking is usually **exponential**: the work is proportional to the number
of nodes in the decision tree, which grows multiplicatively with depth. The
`results[:]` copy you make at each leaf also costs the length of a solution.

| Problem (in this topic) | Solutions produced | Time            | Space (excl. output) |
|-------------------------|--------------------|-----------------|----------------------|
| Subsets                 | `2^n`              | `O(n · 2^n)`    | `O(n)` recursion     |
| Permutations            | `n!`               | `O(n · n!)`     | `O(n)` recursion     |
| Combination Sum         | exponential        | `O(branches^depth)` | `O(target/min)` depth |
| Generate Parentheses    | n-th Catalan number | `O(4^n / √n)`  | `O(n)` recursion     |

**Why exponential?** There are `2^n` subsets and `n!` permutations to emit, so
*any* algorithm that lists them all is at least that big. Pruning shrinks the
constant and avoids dead branches, but cannot beat the size of the output.

**Common bugs.**
- **Forgetting to UN-CHOOSE.** If you `append` but never `pop`, the `path`
  buffer leaks state into sibling branches and every result comes out wrong.
- **Recording a shared list without copying.** `results.append(path)` stores a
  *reference*; later `pop`s mutate it in place, so all your results end up
  identical (usually empty). Append a **copy**: `path[:]` / `list(path)`.
- **Missing or wrong base case.** Without a correct stopping condition you
  recurse forever, or record partial / over-long solutions.
- **No pruning.** Skipping the "is this branch still viable?" check still gives
  correct answers for small inputs but explores far more of the tree than
  necessary — and can blow up on larger ones.
"""),

    # ===================== Q1: Subsets =====================================
    md("""### Question: Subsets  *(medium)*

Given a list `nums` of **distinct** integers, return **all** `2^n` subsets (the
power set). The subsets may be returned in any order.

**Example.**
```
nums = [1, 2, 3]
->  [[], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]]   (any order)
```

**Constraints.** `0 <= len(nums) <= 16`, all elements distinct.

**Approach.** Walk the indices left to right. At each index `i` you make a
binary choice: **include** `nums[i]` or **skip** it. Recording `path` at every
node (not only the leaves) yields all `2^n` subsets.
"""),

    code('''def subsets(nums):
    """All 2**n subsets (the power set) of a list of distinct integers.

    nums: list[int], distinct.
    Returns: list[list[int]] of every subset.
    """
    # Your code here
    return []
'''),

    code('''def subsets(nums):
    """All 2**n subsets (the power set) of a list of distinct integers."""
    results = []

    # `start` is the next index we are allowed to consider. Iterating from
    # `start` (not 0) prevents revisiting earlier elements, so each subset is
    # generated once and elements keep their original order.
    def backtrack(start, path):
        # BASE CASE / record point: every node IS a valid subset, so record a
        # COPY of path on entry (copy, or later pops would corrupt it).
        results.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])       # CHOOSE nums[i]
            backtrack(i + 1, path)     # EXPLORE choices to the right of i
            path.pop()                 # UN-CHOOSE (undo)

    backtrack(0, [])
    return results
'''),

    code('''# Tests — Subsets
def _norm(list_of_lists):
    # Order-independent comparison: sort each subset, then sort the collection.
    return sorted(sorted(x) for x in list_of_lists)

assert _norm(subsets([1, 2, 3])) == _norm(
    [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
assert _norm(subsets([])) == [[]]            # edge: empty -> just the empty set
assert _norm(subsets([7])) == [[], [7]]      # edge: single element -> 2 subsets
assert len(subsets([1, 2, 3, 4])) == 16      # 2**4 subsets, no duplicates
assert len(subsets(list(range(10)))) == 1024 # 2**10
print("✅ Subsets passed")
'''),

    # ===================== Q2: Permutations ================================
    md("""### Question: Permutations  *(medium)*

Given a list `nums` of **distinct** integers, return **all** `n!` possible
orderings (permutations). They may be returned in any order.

**Example.**
```
nums = [1, 2, 3]
->  [[1,2,3], [1,3,2], [2,1,3], [2,3,1], [3,1,2], [3,2,1]]   (any order)
```

**Constraints.** `0 <= len(nums) <= 8`, all elements distinct.

**Approach.** Build a permutation position by position. At each step choose any
element **not yet used**, mark it used, recurse to fill the remaining
positions, then un-mark it. A `used` boolean array tracks which elements are
already in the current `path`.
"""),

    code('''def permute(nums):
    """All n! orderings (permutations) of a list of distinct integers.

    nums: list[int], distinct.
    Returns: list[list[int]] of every permutation.
    """
    # Your code here
    return []
'''),

    code('''def permute(nums):
    """All n! orderings (permutations) of a list of distinct integers."""
    results = []
    used = [False] * len(nums)         # used[i] == True if nums[i] is in path

    def backtrack(path):
        # BASE CASE: path uses every element -> a full permutation. Record a
        # COPY (later pops mutate path in place).
        if len(path) == len(nums):
            results.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:                # PRUNE: skip elements already placed
                continue
            used[i] = True             # CHOOSE nums[i]
            path.append(nums[i])
            backtrack(path)            # EXPLORE the remaining positions
            path.pop()                 # UN-CHOOSE (undo) ...
            used[i] = False            # ... including the used-marker

    backtrack([])
    return results
'''),

    code('''# Tests — Permutations
import math

def _norm(list_of_lists):
    # Order of permutations is unspecified, but each permutation's internal
    # order matters, so compare as a sorted list of tuples.
    return sorted(tuple(x) for x in list_of_lists)

assert _norm(permute([1, 2, 3])) == _norm(
    [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])
assert _norm(permute([])) == [()]            # edge: empty -> one empty perm
assert _norm(permute([9])) == [(9,)]         # edge: single element
assert len(permute([1, 2, 3, 4])) == 24      # 4! permutations
# All permutations are distinct and each is a rearrangement of the input.
perms = permute([1, 2, 3, 4])
assert len({tuple(p) for p in perms}) == 24                 # no duplicates
assert all(sorted(p) == [1, 2, 3, 4] for p in perms)        # same multiset
assert len(permute(list(range(6)))) == math.factorial(6)    # 6! = 720
print("✅ Permutations passed")
'''),

    # ===================== Q3: Combination Sum =============================
    md("""### Question: Combination Sum  *(harder)*

Given a list `candidates` of **distinct** positive integers and a `target`,
return all **unique** combinations of candidates that sum to `target`. The
**same candidate may be reused unlimited times**. Two combinations are the same
if they use the same numbers the same number of times (order doesn't matter).

**Example.**
```
candidates = [2, 3, 6, 7], target = 7
->  [[2, 2, 3], [7]]
candidates = [2, 3, 5], target = 8
->  [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
```

**Constraints.** `1 <= candidates[i]`, distinct; `1 <= target <= 500`.

**Approach.** Backtrack over a running `remaining = target - sum(path)`. To
avoid duplicate combinations like `[2,3]` and `[3,2]`, pass a `start` index and
only ever pick candidates from `start` onward — but allow picking the *same*
index again (so reuse is permitted) by recursing with `i`, not `i+1`. **Prune**
any branch where the candidate already exceeds `remaining`.
"""),

    code('''def combination_sum(candidates, target):
    """All unique combinations of `candidates` (reusable) summing to `target`.

    candidates: list[int] of distinct positive integers.
    target: int, the target sum.
    Returns: list[list[int]] of unique combinations.
    """
    # Your code here
    return []
'''),

    code('''def combination_sum(candidates, target):
    """All unique combinations of `candidates` (reusable) summing to `target`."""
    results = []
    # Sorting lets us PRUNE: once a candidate exceeds `remaining`, every later
    # (larger) candidate does too, so we can break out of the loop immediately.
    candidates = sorted(candidates)

    def backtrack(start, remaining, path):
        # BASE CASE: exact hit -> record a COPY of the current combination.
        if remaining == 0:
            results.append(path[:])
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remaining:          # PRUNE: c (and all after it) overshoot
                break
            path.append(c)             # CHOOSE c
            # EXPLORE with `i` (not i+1) so c can be reused; never go below `i`,
            # which keeps combinations sorted and prevents permutation dupes.
            backtrack(i, remaining - c, path)
            path.pop()                 # UN-CHOOSE (undo)

    backtrack(0, target, [])
    return results
'''),

    code('''# Tests — Combination Sum
def _norm(list_of_lists):
    # Order-independent: sort within each combination, then sort the collection.
    return sorted(sorted(x) for x in list_of_lists)

assert _norm(combination_sum([2, 3, 6, 7], 7)) == _norm([[2, 2, 3], [7]])
assert _norm(combination_sum([2, 3, 5], 8)) == _norm(
    [[2, 2, 2, 2], [2, 3, 3], [3, 5]])
assert combination_sum([2], 1) == []         # edge: target unreachable
assert _norm(combination_sum([1], 3)) == [[1, 1, 1]]   # single candidate reused
assert _norm(combination_sum([7], 7)) == [[7]]         # exact single hit
assert combination_sum([3, 5], 1) == []      # edge: nothing fits
# No duplicate combinations and every result truly sums to target.
res = combination_sum([2, 3, 5], 8)
assert all(sum(c) == 8 for c in res)
assert len({tuple(sorted(c)) for c in res}) == len(res)
print("✅ Combination Sum passed")
'''),
]
