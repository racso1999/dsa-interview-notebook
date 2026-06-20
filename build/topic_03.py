from nbhelp import md, code

CELLS = [
    md("""## 3. Sliding Window

**Intuition.** Imagine a *window* `[left, right]` sitting over a sequence
(array or string). Instead of recomputing some quantity (a sum, a count, a
set of seen characters) from scratch for every possible subarray, you keep
**running state** for the current window and update it incrementally:

- **Expand** by moving `right` forward and *adding* the entering element.
- **Contract** by moving `left` forward and *removing* the leaving element.

Because each index enters the window once and leaves at most once, every
element is touched O(1) **amortized** times. This collapses the brute-force
`O(n · k)` (re-scan every window) down to a single `O(n)` pass.

**When to use it.** Reach for a sliding window when the problem asks about a
**contiguous** subarray or substring and wants an optimum — the *longest*,
*shortest*, *maximum sum*, *minimum window*, "contains all of ...", etc.
Contiguity is the key: the window is one unbroken run of the sequence.

**Recognition tell.**
> "longest / shortest / max / contains-all over a **contiguous** subarray or
> substring" → think sliding window.

Two flavors:
- **Fixed-size window** — the width `k` is given; slide it across in lockstep
  (one in, one out). *Example below.*
- **Variable-size window** — grow `right` greedily, then shrink `left` while a
  constraint is violated. *Used in Q2 and Q3.*

**Tiny worked example (fixed window, sum of size 3).**
For `nums = [2, 1, 5, 1, 3, 2]`, `k = 3`:

```
window [2,1,5]      sum = 8
window   [1,5,1]    sum = 7   (subtract 2, add 1)
window     [5,1,3]  sum = 9   (subtract 1, add 3)  <- best
window       [1,3,2] sum = 6  (subtract 5, add 2)
answer = 9
```
Notice we never re-add the whole window: each slide is one subtract + one add.
"""),

    code('''def max_subarray_sum_k(nums, k):
    """Maximum sum of any contiguous subarray of size exactly k.

    Fixed-size sliding window: build the first window, then slide it one
    step at a time, ADDING the element that enters on the right and
    SUBTRACTING the element that leaves on the left.
    """
    n = len(nums)
    # Guard: no window of size k exists.
    if k <= 0 or k > n:
        return None

    # 1) Build the very first window [0 .. k-1] explicitly.
    window_sum = sum(nums[:k])
    best = window_sum  # best seen so far is the first window

    # 2) Slide the window across the rest of the array.
    #    `right` is the index of the element ENTERING the window.
    for right in range(k, n):
        # The element LEAVING is k positions back from `right`.
        left = right - k
        # Incremental update: one add, one subtract -> O(1) per slide.
        window_sum += nums[right]   # element entering on the right
        window_sum -= nums[left]    # element leaving on the left
        # Update the answer AFTER the window is fully formed.
        if window_sum > best:
            best = window_sum

    return best
'''),

    code('''# DRY-RUN TRACE: watch the window slide and the running sum update.
def _trace_max_subarray_sum_k(nums, k):
    n = len(nums)
    window_sum = sum(nums[:k])
    best = window_sum
    print(f"input nums = {nums}, k = {k}")
    print(f"initial window {nums[0:k]}  sum = {window_sum}  best = {best}")
    for right in range(k, n):
        left = right - k
        window_sum += nums[right]
        window_sum -= nums[left]
        best = max(best, window_sum)
        print(f"slide: -{nums[left]} +{nums[right]} -> window {nums[left+1:right+1]}"
              f"  sum = {window_sum}  best = {best}")
    print(f"RESULT best = {best}")
    return best


_trace_max_subarray_sum_k([2, 1, 5, 1, 3, 2], 3)
# Sanity-check the trace agrees with the reference implementation.
assert _trace_max_subarray_sum_k([2, 1, 5, 1, 3, 2], 3) == max_subarray_sum_k([2, 1, 5, 1, 3, 2], 3)
'''),

    md("""### Complexity & pitfalls

| Approach | Time | Space | Notes |
|---|---|---|---|
| Brute force (re-sum every window) | O(n · k) | O(1) | Re-scans each window from scratch |
| Fixed sliding window | O(n) | O(1) | One add + one subtract per slide |
| Variable sliding window | O(n) | O(k) | `left` only moves forward; amortized O(n) |
| Variable window with counts (e.g. min window) | O(n + m) | O(alphabet) | `m = len(t)`; hash map of needed/have counts |

**Pitfalls.**
1. **Update `best` in the right place.** For a fixed window, only record the
   answer *after* the window reaches full size `k`; recording mid-build counts
   short windows. For a variable window, update at the moment the window is
   *valid* (which side depends on whether you want longest or shortest).
2. **Knowing when to shrink (variable windows).** Shrink (`left += 1`) *while*
   the window violates the constraint — e.g. a duplicate appeared, or the count
   exceeded a limit. Use `while`, not `if`: one expansion may force several
   contractions.
3. **Fixed vs variable confusion.** If `k` is given, the width is constant —
   never shrink. If you're optimizing the width itself, it's a variable window.
4. **Forgetting to remove leaving elements from state.** When `left` advances,
   you must undo that element's contribution (subtract its value, decrement its
   count, discard it from the seen-set) or the window state goes stale.
"""),

    # ---------------- Q1 ----------------
    md("""### Question: Best Time to Buy and Sell Stock  *(easy)*

You are given an array `prices` where `prices[i]` is the price of a stock on
day `i`. Choose **one** day to buy and a **later** day to sell. Return the
maximum profit. If no profit is possible, return `0`.

**Example**
```
Input:  prices = [7, 1, 5, 3, 6, 4]
Output: 5          # buy at 1 (day 1), sell at 6 (day 4) -> 6 - 1 = 5
```

**Constraints**
- `0 <= len(prices) <= 10^5`
- `0 <= prices[i] <= 10^4`
- You must buy before you sell (sell day strictly after buy day).
"""),

    code('''def max_profit(prices):
    """Maximum profit from one buy followed by one later sell.

    Return 0 if no profitable transaction exists.
    """
    # Your code here
    return 0
'''),

    code('''# NAIVE: try every (buy, sell) pair -> O(n^2). Fine for tiny inputs only.
def max_profit_naive(prices):
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            best = max(best, prices[j] - prices[i])
    return best


# EFFICIENT (canonical): a one-element-wide "window" view of the past.
# Sweep left to right tracking the cheapest price seen so far (the best buy
# day). At each day, the best profit ending today is today's price minus that
# running minimum. This is a single O(n) pass with O(1) state.
def max_profit(prices):
    if not prices:                 # edge case: no days at all
        return 0
    min_price = prices[0]          # cheapest buy price seen so far
    best = 0                       # best profit found so far
    for price in prices[1:]:
        # Could we sell today for more than any past buy? Update best.
        best = max(best, price - min_price)
        # Would today be an even cheaper future buy? Update the min.
        min_price = min(min_price, price)
    return best
'''),

    code('''# TESTS
assert max_profit([7, 1, 5, 3, 6, 4]) == 5      # canonical
assert max_profit([7, 6, 4, 3, 1]) == 0         # only decreasing -> no profit
assert max_profit([]) == 0                       # edge: empty
assert max_profit([5]) == 0                       # edge: single day, can't sell
assert max_profit([3, 3, 3, 3]) == 0             # edge: all same -> 0
assert max_profit([1, 2]) == 1                    # smallest profitable case
assert max_profit([2, 4, 1]) == 2                 # best is early, not at the dip
# Cross-check efficient against naive on a few inputs.
for case in ([7, 1, 5, 3, 6, 4], [7, 6, 4, 3, 1], [3, 3, 3], [1, 2, 3, 4]):
    assert max_profit(case) == max_profit_naive(case)
print("\\u2705 Best Time to Buy and Sell Stock passed")
'''),

    # ---------------- Q2 ----------------
    md("""### Question: Longest Substring Without Repeating Characters  *(medium)*

Given a string `s`, return the **length** of the longest substring that
contains no repeating characters.

**Example**
```
Input:  s = "abcabcbb"
Output: 3          # "abc" has length 3
```
```
Input:  s = "bbbbb"
Output: 1          # "b"
```

**Constraints**
- `0 <= len(s) <= 5 * 10^4`
- `s` may contain letters, digits, symbols, and spaces.
"""),

    code('''def length_of_longest_substring(s):
    """Length of the longest substring of s with all-distinct characters."""
    # Your code here
    return 0
'''),

    code('''# NAIVE: check every substring for uniqueness -> O(n^2) substrings,
# O(n) to test each -> O(n^3) worst case. Educational, not for large n.
def length_of_longest_substring_naive(s):
    best = 0
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen.add(s[j])
            best = max(best, j - i + 1)
    return best


# EFFICIENT (canonical): variable-size sliding window.
# Grow `right`; whenever the entering char duplicates one already in the
# window, shrink from `left` until the duplicate is gone. The set always
# holds exactly the window's characters, so the window stays duplicate-free.
def length_of_longest_substring(s):
    seen = set()       # characters currently inside the window
    left = 0           # left edge of the window
    best = 0
    for right, ch in enumerate(s):
        # Shrink while the entering char would create a duplicate.
        while ch in seen:
            seen.discard(s[left])  # drop the leaving char from window state
            left += 1
        seen.add(ch)               # now safe to add the entering char
        # Window [left..right] is valid; its length is a candidate.
        best = max(best, right - left + 1)
    return best
'''),

    code('''# TESTS
assert length_of_longest_substring("abcabcbb") == 3   # "abc"
assert length_of_longest_substring("bbbbb") == 1      # all-same
assert length_of_longest_substring("pwwkew") == 3     # "wke"
assert length_of_longest_substring("") == 0           # edge: empty
assert length_of_longest_substring("a") == 1          # edge: single char
assert length_of_longest_substring("abcdef") == 6     # already all-distinct
assert length_of_longest_substring("dvdf") == 3       # "vdf": left must jump past first d
assert length_of_longest_substring("   ") == 1        # spaces count as chars
# Cross-check against the naive reference.
for case in ("abcabcbb", "bbbbb", "pwwkew", "", "a", "dvdf", "tmmzuxt"):
    assert length_of_longest_substring(case) == length_of_longest_substring_naive(case)
print("\\u2705 Longest Substring Without Repeating Characters passed")
'''),

    # ---------------- Q3 ----------------
    md("""### Question: Minimum Window Substring  *(harder)*

Given strings `s` and `t`, return the **smallest** substring of `s` that
contains every character of `t`, counting **multiplicity** (if `t` has two
`'a'`s, the window must too). If no such substring exists, return `""`.
If multiple windows tie for smallest, any one is acceptable — the canonical
answer here returns the leftmost shortest.

**Example**
```
Input:  s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
```
```
Input:  s = "a", t = "aa"
Output: ""         # s lacks a second 'a'
```

**Constraints**
- `0 <= len(s), len(t) <= 10^5`
- `s` and `t` consist of any characters.
"""),

    code('''def min_window(s, t):
    """Smallest substring of s containing all chars of t (with multiplicity).

    Return "" if no such window exists.
    """
    # Your code here
    return ""
'''),

    code('''from collections import Counter


# NAIVE: try every substring, keep the shortest that covers t.
# O(n^2) substrings, each compared against t's counts -> too slow for large n,
# but a clear correctness reference.
def min_window_naive(s, t):
    if not t or len(t) > len(s):
        return ""
    need = Counter(t)
    best = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            window = s[i:j]
            wc = Counter(window)
            if all(wc[c] >= need[c] for c in need):
                if best == "" or len(window) < len(best):
                    best = window
                break  # any longer window starting at i can't be smaller
    return best


# EFFICIENT (canonical): variable sliding window with a "have/need" counter.
# Expand `right` to satisfy the requirement; once every required char is
# covered, contract `left` as far as possible while still valid, recording
# the smallest valid window seen.
def min_window(s, t):
    if not s or not t or len(t) > len(s):
        return ""

    need = Counter(t)          # required count of each char
    missing = len(t)           # total chars still needed (with multiplicity)
    left = 0
    best_left, best_len = 0, float("inf")

    for right, ch in enumerate(s):
        # If this char is still needed (count > 0), it reduces what's missing.
        if need[ch] > 0:
            missing -= 1
        # Record the char as consumed; surplus chars go negative.
        need[ch] -= 1

        # Once the window covers all of t, try to shrink it from the left.
        while missing == 0:
            # Record this valid window if it's the smallest so far.
            if right - left + 1 < best_len:
                best_left, best_len = left, right - left + 1
            # Attempt to drop the leftmost char and tighten the window.
            left_ch = s[left]
            need[left_ch] += 1            # we are removing it from the window
            # If removing it makes a required char count positive, the window
            # is now missing that char -> stop shrinking.
            if need[left_ch] > 0:
                missing += 1
            left += 1

    return "" if best_len == float("inf") else s[best_left:best_left + best_len]
'''),

    code('''# TESTS
assert min_window("ADOBECODEBANC", "ABC") == "BANC"   # canonical
assert min_window("a", "a") == "a"                     # edge: single match
assert min_window("a", "aa") == ""                     # edge: not enough multiplicity
assert min_window("", "a") == ""                       # edge: empty s
assert min_window("a", "") == ""                       # edge: empty t
assert min_window("", "") == ""                        # edge: both empty
assert min_window("aa", "aa") == "aa"                  # all-same, exact
assert min_window("bba", "ab") == "ba"                 # smallest valid window at the end
assert min_window("abc", "xyz") == ""                  # no valid window
assert min_window("cabwefgewcwaefgcf", "cae") == "cwae"  # tighter shrink case
# Cross-check efficient against naive on several inputs.
for s_case, t_case in [("ADOBECODEBANC", "ABC"), ("a", "a"), ("a", "aa"),
                       ("bba", "ab"), ("aa", "aa"), ("xyzzy", "zy"), ("", "a")]:
    assert min_window(s_case, t_case) == min_window_naive(s_case, t_case)
print("\\u2705 Minimum Window Substring passed")
'''),
]
