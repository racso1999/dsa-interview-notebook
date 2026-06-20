from nbhelp import md, code

CELLS = [
    md("""## 10. Dynamic Programming

**Intuition.** Dynamic programming (DP) solves a big problem by breaking it
into **overlapping subproblems**, solving each subproblem *once*, and reusing
its stored answer instead of recomputing it. Two ingredients define every DP:

- **STATE** — what describes a subproblem? (e.g. "the answer for the first `i`
  items", or "the fewest coins to make amount `a`"). The state is the set of
  parameters you'd pass to a recursive function.
- **RECURRENCE / transition** — how does a state's answer combine the answers
  of *smaller* states? (e.g. `dp[i] = dp[i-1] + dp[i-2]`).

Two equivalent styles:

- **Top-down memoization.** Write the natural recursion, but cache each result
  in a dict/array. The cache turns an exponential tree of repeated calls into a
  linear walk. Natural to write; uses the call stack.
- **Bottom-up tabulation.** Fill a table starting from the base cases, in an
  order such that every state you need has already been computed. No recursion;
  often easier to space-optimize.

**When to use it.** When a problem has (1) **optimal substructure** — the best
answer is built from best answers to subproblems — and (2) **overlapping
subproblems** — the same subproblem appears many times in the naive recursion.

**Recognition tell.**
> "**count the ways** / **min or max cost** / **can you reach** a target,
> where at each step you make a **choice**, and the subproblems **overlap**"
> → think DP.

**Tiny worked example — Fibonacci.** `fib(n) = fib(n-1) + fib(n-2)`. Naive
recursion recomputes `fib(3)` many times for `fib(6)` (exponential). Memoizing
or tabulating computes each `fib(k)` exactly once → `O(n)`:

```
dp:  [0, 1, 1, 2, 3, 5, 8]
idx:  0  1  2  3  4  5  6     dp[i] = dp[i-1] + dp[i-2]
```

**Contrast with greedy.** Greedy commits to the locally-best choice at each
step and never looks back — fast, but only correct when a local optimum is
guaranteed to be globally optimal. DP instead *explores all choices* for a
state and keeps the best, so it works when greedy's assumption fails (e.g.
Coin Change with coins `[1, 3, 4]` and amount `6`: greedy takes `4+1+1=3`
coins, DP finds `3+3=2`).
"""),

    code('''# ---- Reference: fib() computed BOTH ways ----------------------------------

# (A) Top-down MEMOIZATION: the natural recursion + a cache.
def fib_memo(n, cache=None):
    if cache is None:
        cache = {}
    if n < 2:                    # base cases: fib(0)=0, fib(1)=1
        return n
    if n in cache:               # SUBPROBLEM REUSE: already solved -> return it
        return cache[n]
    # RECURRENCE: combine the two smaller subproblems.
    cache[n] = fib_memo(n - 1, cache) + fib_memo(n - 2, cache)
    return cache[n]


# (B) Bottom-up TABULATION (this is the default `fib`).
def fib(n):
    """Return the n-th Fibonacci number (fib(0)=0, fib(1)=1)."""
    if n < 2:                    # base cases handled directly
        return n
    dp = [0] * (n + 1)           # dp[i] will hold fib(i)
    dp[0], dp[1] = 0, 1          # seed the base cases
    for i in range(2, n + 1):
        # Every state we read (i-1, i-2) was filled on earlier iterations,
        # so each subproblem is computed exactly ONCE.
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


# Both styles agree:
print("fib_memo(10) =", fib_memo(10), " fib(10) =", fib(10))
'''),

    code('''# ---- Dry-run trace: watch the dp table fill left to right ----------------
n = 8
dp = [0] * (n + 1)
dp[0], dp[1] = 0, 1
print(f"start: dp = {dp}")
for i in range(2, n + 1):
    dp[i] = dp[i - 1] + dp[i - 2]
    # Show how the new cell combines the two previous subproblems.
    print(f"i={i}: dp[{i}] = dp[{i-1}] + dp[{i-2}] = "
          f"{dp[i-1]} + {dp[i-2]} = {dp[i]:>3}   ->  {dp}")
print(f"\\nfib({n}) = {dp[n]}")
'''),

    md("""### Complexity & pitfalls

For a DP, a useful rule of thumb:
**time ≈ (number of states) × (work per transition)**, and
**space ≈ (number of states)**, often reducible.

| Problem (in this topic)        | States      | Time        | Space (table) | Space (optimized) |
|--------------------------------|-------------|-------------|---------------|-------------------|
| Fibonacci / Climbing Stairs    | `n`         | `O(n)`      | `O(n)`        | `O(1)`            |
| Coin Change                    | `amount`    | `O(amount·k)` | `O(amount)` | `O(amount)`       |
| Longest Increasing Subsequence | `n`         | `O(n²)`     | `O(n)`        | `O(n)` (or `O(n log n)` time w/ patience) |

(`k` = number of coin denominations.)

**Pitfalls.**
- **Wrong base cases.** `dp[0]` must encode the true smallest answer (e.g.
  `coin_change` amount `0` needs `0` coins; LIS of a single element is `1`).
  An off base case quietly corrupts everything built on top of it.
- **Iterating states in the wrong order.** A bottom-up loop must visit a state
  *after* all states it depends on. Reverse the loop and you read cells that
  are still empty/stale.
- **Recomputation without a memo.** Forgetting to cache turns top-down DP back
  into exponential blow-up — the whole point is to solve each subproblem once.
- **Space-optimization off-by-one.** When you collapse a full table down to a
  couple of rolling variables, it's easy to mis-shift them; keep the variable
  meaning ("value of `dp[i-1]`") explicit until it's correct.
"""),

    # ===================== Q1: Climbing Stairs =============================
    md("""### Question: Climbing Stairs  *(easy)*

You are climbing a staircase with `n` steps. Each time you can climb either
**1** or **2** steps. In how many **distinct ways** can you reach the top?

**Example.**
```
n = 3  ->  3   ways: (1,1,1), (1,2), (2,1)
n = 4  ->  5
```

**Constraints.** `1 <= n <= 45`.

**STATE & TRANSITION.** Let `dp[i]` = number of distinct ways to reach step `i`.
You arrive at `i` either from `i-1` (a 1-step) or from `i-2` (a 2-step), so
`dp[i] = dp[i-1] + dp[i-2]` — Fibonacci in disguise, with `dp[0]=1`, `dp[1]=1`.
"""),

    code('''def climb_stairs(n):
    """Number of distinct ways to climb n stairs taking 1 or 2 steps.

    n: int, the number of stairs (n >= 1).
    Returns: int, the count of distinct ways.
    """
    # Your code here
    return 0
'''),

    code('''def climb_stairs(n):
    """Number of distinct ways to climb n stairs taking 1 or 2 steps."""
    # RECURRENCE: dp[i] = dp[i-1] + dp[i-2]
    #   - dp[i-1]: take a single 1-step from step i-1
    #   - dp[i-2]: take a 2-step from step i-2
    # BASE CASES: dp[0] = 1 (one way to "stand" at the ground, the empty climb),
    #             dp[1] = 1 (a single 1-step).
    if n <= 1:
        return 1
    # Space-optimized: only the last two states matter, so keep two variables.
    # (Top-down alternative: memoize ways(i) = ways(i-1) + ways(i-2).)
    prev2, prev1 = 1, 1          # dp[0], dp[1]
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev1 + prev2   # shift the window forward
    return prev1                 # holds dp[n]
'''),

    code('''# Tests — Climbing Stairs
assert climb_stairs(1) == 1          # edge: single stair
assert climb_stairs(2) == 2          # (1,1), (2)
assert climb_stairs(3) == 3          # example
assert climb_stairs(4) == 5
assert climb_stairs(5) == 8          # Fibonacci sequence
assert climb_stairs(10) == 89
print("✅ Climbing Stairs passed")
'''),

    # ===================== Q2: Coin Change ==================================
    md("""### Question: Coin Change  *(medium)*

Given a list of coin denominations `coins` and a target `amount`, return the
**fewest** number of coins needed to make up `amount`. Each coin may be used
**unlimited** times. If the amount **cannot** be made, return `-1`.

**Example.**
```
coins = [1, 3, 4], amount = 6  ->  2     (3 + 3)
coins = [2], amount = 3        ->  -1    (impossible)
coins = [1, 2, 5], amount = 11 ->  3     (5 + 5 + 1)
```

**Constraints.** `0 <= amount <= 10^4`, `1 <= coins[i]`, coins are positive.

**STATE & TRANSITION.** Let `dp[a]` = fewest coins to make amount `a`.
For each coin `c <= a`, using `c` leaves subproblem `a-c`, so
`dp[a] = min(dp[a - c] + 1  for every coin c <= a)`, with `dp[0] = 0`.
Unreachable amounts stay at "infinity" and map to `-1` at the end.
"""),

    code('''def coin_change(coins, amount):
    """Fewest coins to make `amount`, or -1 if impossible.

    coins: list[int] of positive denominations (unlimited supply each).
    amount: int target (amount >= 0).
    Returns: int fewest coin count, or -1 if amount cannot be made.
    """
    # Your code here
    return -1
'''),

    code('''def coin_change(coins, amount):
    """Fewest coins to make `amount`, or -1 if impossible."""
    # RECURRENCE: dp[a] = min over coins c<=a of dp[a-c] + 1
    # BASE CASE:  dp[0] = 0  (zero coins make amount 0).
    # Use amount+1 as "infinity": it can never be a valid coin count for a
    # reachable amount, so it cleanly marks "unreachable".
    INF = amount + 1
    dp = [INF] * (amount + 1)
    dp[0] = 0
    # Fill amounts in increasing order so every dp[a-c] we read is already final.
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                # Taking coin c once reduces the problem to amount a-c.
                dp[a] = min(dp[a], dp[a - c] + 1)
    # If still INF, the amount was never reachable.
    return dp[amount] if dp[amount] != INF else -1
    # Top-down alternative: memoize best(a) = min(best(a-c)+1), best(0)=0,
    # returning INF for negative amounts.
'''),

    code('''# Tests — Coin Change
assert coin_change([1, 3, 4], 6) == 2        # 3 + 3 (greedy 4+1+1 would be 3)
assert coin_change([1, 2, 5], 11) == 3       # 5 + 5 + 1
assert coin_change([2], 3) == -1             # edge: impossible
assert coin_change([1, 2, 5], 0) == 0        # edge: amount 0 needs 0 coins
assert coin_change([], 0) == 0               # edge: no coins, amount 0
assert coin_change([], 7) == -1              # edge: no coins, positive amount
assert coin_change([2, 5, 10, 1], 27) == 4   # 10+10+5+2
assert coin_change([186, 419, 83, 408], 6249) == 20
print("✅ Coin Change passed")
'''),

    # ============= Q3: Longest Increasing Subsequence ======================
    md("""### Question: Longest Increasing Subsequence  *(harder)*

Given an integer array `nums`, return the length of the **longest strictly
increasing subsequence**. A subsequence keeps original order but need not be
contiguous; *strictly* increasing means each element is greater than the last.

**Example.**
```
nums = [10, 9, 2, 5, 3, 7, 101, 18]  ->  4    (2, 3, 7, 101 or 2,5,7,18 ...)
nums = [0, 1, 0, 3, 2, 3]            ->  4    (0, 1, 2, 3)
nums = [7, 7, 7, 7]                  ->  1    (no strict increase)
```

**Constraints.** `0 <= len(nums) <= 2500`.

**STATE & TRANSITION.** Let `dp[i]` = length of the longest increasing
subsequence **ending at index `i`**. Then
`dp[i] = 1 + max(dp[j] for j < i if nums[j] < nums[i])`, defaulting to `1` when
no smaller earlier element exists. The answer is `max(dp)`. This is `O(n²)`.
"""),

    code('''def length_of_lis(nums):
    """Length of the longest strictly increasing subsequence of `nums`.

    nums: list[int].
    Returns: int length of the LIS (0 for an empty list).
    """
    # Your code here
    return 0
'''),

    code('''def length_of_lis(nums):
    """Length of the longest strictly increasing subsequence of `nums`."""
    # RECURRENCE: dp[i] = 1 + max(dp[j] for j < i if nums[j] < nums[i]),
    #             or 1 if no such j exists (the subsequence is just nums[i]).
    # BASE CASE:  empty array -> length 0.
    if not nums:
        return 0
    n = len(nums)
    dp = [1] * n                 # every element alone is an LIS of length 1
    for i in range(n):
        for j in range(i):       # look at all earlier indices
            if nums[j] < nums[i]:           # can extend that subsequence?
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)               # best ending point over all i
    # O(n log n) alternative (patience sorting): keep `tails`, where tails[k]
    # is the smallest possible tail of an increasing subsequence of length k+1.
    # For each x, binary-search (bisect_left) the first tail >= x and overwrite
    # it (or append if x exceeds all tails); the answer is len(tails).
'''),

    code('''# Tests — Longest Increasing Subsequence
assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
assert length_of_lis([7, 7, 7, 7]) == 1       # strict: no increase
assert length_of_lis([]) == 0                 # edge: empty input
assert length_of_lis([5]) == 1                # edge: single element
assert length_of_lis([1, 2, 3, 4, 5]) == 5    # already increasing
assert length_of_lis([5, 4, 3, 2, 1]) == 1    # strictly decreasing
print("✅ Longest Increasing Subsequence passed")
'''),
]
