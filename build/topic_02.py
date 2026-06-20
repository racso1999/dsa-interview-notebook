from nbhelp import md, code

CELLS = [
    # ------------------------------------------------------------------ #
    # 1. Intro / intuition
    # ------------------------------------------------------------------ #
    md("""\
## 2. Two Pointers

### Intuition

The **two pointers** technique uses *two indices* that walk through a sequence
instead of the single index you'd use in a plain loop. By coordinating how the
two indices move, you can often replace a nested `O(n²)` double loop with a
single `O(n)` sweep.

There are two common flavours:

1. **Converging (opposite ends).** Start one pointer at the far left
   (`left = 0`) and one at the far right (`right = len(s) - 1`), then move them
   *toward each other*. Great for checking palindromes, or finding a pair in a
   **sorted** array whose values satisfy some condition.
2. **In tandem (same direction).** Both pointers start near the front; a *slow*
   pointer trails a *fast* pointer. Great for in-place filtering, removing
   duplicates, or sliding-window-style scans.

**Why it works (the key idea).** On *sorted* or *paired* data, each comparison
tells you which pointer to move and lets you safely throw away possibilities.
For a sorted pair-sum: if `nums[left] + nums[right]` is **too small**, the only
way to grow the sum is to move `left` rightward (to a bigger value); if it is
**too big**, move `right` leftward. Every step eliminates a whole row/column of
the brute-force search space, so you never need to re-examine it.

**When to use it**
- The data is **sorted** (or you are allowed to sort it first).
- You're looking for a **pair / triplet** that meets a numeric condition.
- You need to **compare the two ends** of a sequence (palindrome, reverse).
- You want an **in-place** scan with no extra array.

**Recognition tell:** *"sorted array + find a pair/triplet"* or *"compare the
two ends"* → reach for two pointers.

**Tiny worked example.** Is `"abba"` a palindrome? Put `left=0` (`'a'`) and
`right=3` (`'a'`) — they match, so move inward. Now `left=1` (`'b'`),
`right=2` (`'b'`) — match again. The pointers have crossed, so every mirrored
pair matched → it's a palindrome. Two comparisons instead of building and
comparing a reversed copy.
"""),

    # ------------------------------------------------------------------ #
    # 2. Reference implementation
    # ------------------------------------------------------------------ #
    code('''\
def is_palindrome_simple(s):
    """Return True if string s reads the same forwards and backwards.

    Classic CONVERGING two-pointer pattern: one pointer starts at the
    beginning, one at the end, and they walk toward the middle.
    Time:  O(n) — each character is visited at most once.
    Space: O(1) — only two integer indices, no reversed copy.
    """
    # left starts at the first character, right at the last character.
    left = 0
    right = len(s) - 1

    # Loop while the pointers have not crossed. Once left >= right we have
    # checked every mirrored pair (the middle char of an odd-length string
    # is its own mirror and needs no comparison).
    while left < right:
        # Compare the two characters the pointers currently point at.
        if s[left] != s[right]:
            # A mismatch means it cannot be a palindrome — bail out early.
            return False
        # Characters matched: step both pointers inward by one.
        left += 1
        right -= 1

    # Pointers met/crossed with no mismatch → it's a palindrome.
    return True
'''),

    # ------------------------------------------------------------------ #
    # 3. Dry-run trace
    # ------------------------------------------------------------------ #
    code('''\
# DRY-RUN TRACE of is_palindrome_simple on "racecar".
# We re-implement the loop inline so we can print the pointer state at
# every step (the real function above stays clean/uncommented by prints).
s = "racecar"
left, right = 0, len(s) - 1
step = 1
print(f"Input: {s!r}  (length {len(s)})")
print("-" * 48)
while left < right:
    a, b = s[left], s[right]
    match = "match" if a == b else "MISMATCH"
    print(f"step {step}: left={left}({a!r})  right={right}({b!r})  -> {match}")
    if a != b:
        break
    left += 1
    right -= 1
    step += 1
print("-" * 48)
print("pointers crossed at left=%d, right=%d" % (left, right))
print("is_palindrome_simple(%r) = %s" % (s, is_palindrome_simple(s)))
'''),

    # ------------------------------------------------------------------ #
    # 4. Complexity & pitfalls
    # ------------------------------------------------------------------ #
    md("""\
### Complexity & pitfalls

| Operation                         | Time     | Space  |
|-----------------------------------|----------|--------|
| Palindrome / compare-ends scan    | `O(n)`   | `O(1)` |
| Pair-sum on **already sorted** data | `O(n)` | `O(1)` |
| Pair-sum requiring a sort first   | `O(n log n)` | `O(1)`–`O(n)` (sort) |
| 3Sum (sort + n converging scans)  | `O(n²)`  | `O(1)` extra (ignoring output) |

**Pitfalls**

1. **Forgetting the data must be sorted.** The converging pair-sum logic
   ("too small → move left, too big → move right") is *only* valid on sorted
   data. On unsorted input it silently returns wrong answers. Sort first (and
   pay `O(n log n)`), or use a hash set instead.
2. **Off-by-one on the bounds.** Use `right = len(s) - 1` (last valid index,
   not `len(s)`), and loop on `left < right`. Using `<=` would compare the
   middle element with itself — harmless for palindromes but a real bug when
   you must pick two *distinct* indices.
3. **Skipping duplicates wrong (or not at all).** When a problem wants
   *unique* results (like 3Sum), you must advance the pointers past repeated
   values *after* recording a hit — otherwise you emit the same triplet many
   times. Skip duplicates at the right moment, not before checking.
4. **Mutating while scanning / index drift.** When using two pointers to
   filter in place, only advance the slow pointer when you actually keep an
   element, or your output indices drift.
""")
]


# ====================================================================== #
# Q1 (easy): Valid Palindrome
# ====================================================================== #
CELLS += [
    md("""\
### Question: Valid Palindrome  *(easy)*

A phrase is a **palindrome** if, after converting all uppercase letters to
lowercase and **removing every non-alphanumeric character**, it reads the same
forwards and backwards. Letters *and digits* count as alphanumeric.

Implement `valid_palindrome(s)` returning `True`/`False`.

**Example**
```
Input:  s = "A man, a plan, a canal: Panal"   # note: not actually a palindrome
Output: False

Input:  s = "A man, a plan, a canal: Panama"
Output: True   # cleaned -> "amanaplanacanalpanama"

Input:  s = "race a car"
Output: False  # cleaned -> "raceacar"
```

**Constraints note:** `s` may be empty; treat the empty string (and a string
with no alphanumeric characters, e.g. `",.;"`) as a palindrome. `s` may contain
spaces, punctuation, mixed case, and digits.
"""),

    code('''\
def valid_palindrome(s):
    """Return True if s is a palindrome ignoring case and non-alphanumerics.

    Args:
        s: input string (may contain spaces, punctuation, mixed case, digits).
    Returns:
        bool
    """
    # Your code here
    return False  # runnable placeholder
'''),

    code('''\
def valid_palindrome(s):
    """Two-pointer palindrome check that ignores case and punctuation."""
    # ---- NAIVE approach (clean, then compare to its reverse) -------------
    # cleaned = [c.lower() for c in s if c.isalnum()]
    # return cleaned == cleaned[::-1]
    # Correct and easy to read, but builds an O(n) filtered list AND an O(n)
    # reversed copy -> O(n) extra space. The two-pointer version below does it
    # in O(1) extra space by skipping junk on the fly.

    # ---- EFFICIENT converging two-pointer version (canonical) -----------
    left = 0
    right = len(s) - 1
    while left < right:
        # Advance left past any non-alphanumeric character.
        while left < right and not s[left].isalnum():
            left += 1
        # Retreat right past any non-alphanumeric character.
        while left < right and not s[right].isalnum():
            right -= 1
        # Now both point at alphanumerics — compare case-insensitively.
        if s[left].lower() != s[right].lower():
            return False
        # Matched: step both inward.
        left += 1
        right -= 1
    return True
'''),

    code('''\
# TESTS for valid_palindrome
assert valid_palindrome("A man, a plan, a canal: Panama") is True
assert valid_palindrome("race a car") is False
assert valid_palindrome("") is True                 # edge: empty string
assert valid_palindrome(" ") is True                # edge: no alphanumerics
assert valid_palindrome(",.;:!") is True            # edge: only punctuation
assert valid_palindrome("a") is True                # edge: single char
assert valid_palindrome("ab") is False              # two distinct chars
assert valid_palindrome("aa") is True               # duplicates
assert valid_palindrome("0P") is False              # digit vs letter, mixed
assert valid_palindrome("0_0") is True              # digits + ignored '_'
assert valid_palindrome("Madam") is True            # case folding
print("✅ Valid Palindrome passed")
'''),
]


# ====================================================================== #
# Q2 (medium): Two Sum II - Sorted Input
# ====================================================================== #
CELLS += [
    md("""\
### Question: Two Sum II - Sorted Input  *(medium)*

Given a **1-indexed** array of integers `numbers` that is sorted in
**non-decreasing** order, find two numbers that add up to `target`. Return the
**1-based** positions `[i, j]` with `i < j`. You may assume exactly one
solution exists, and you may **not** use the same element twice.

Implement `two_sum_sorted(numbers, target)`.

**Example**
```
Input:  numbers = [2, 7, 11, 15], target = 9
Output: [1, 2]            # numbers[0] + numbers[1] = 2 + 7 = 9

Input:  numbers = [2, 3, 4], target = 6
Output: [1, 3]            # 2 + 4 = 6

Input:  numbers = [-1, 0], target = -1
Output: [1, 2]
```

**Constraints note:** `numbers` is sorted ascending and has at least two
elements; values may be negative; exactly one valid pair exists. Because the
input is **sorted**, this is a textbook converging two-pointer problem — no hash
map needed and `O(1)` extra space.
"""),

    code('''\
def two_sum_sorted(numbers, target):
    """Find two numbers in sorted `numbers` adding to target.

    Args:
        numbers: list[int], sorted non-decreasing, length >= 2.
        target:  int.
    Returns:
        [i, j] 1-based indices with i < j.
    """
    # Your code here
    return [1, 2]  # runnable placeholder
'''),

    code('''\
def two_sum_sorted(numbers, target):
    """Converging two-pointer pair-sum on a sorted array. O(n) time, O(1) space."""
    # ---- NAIVE approach (brute-force every pair) ------------------------
    # for i in range(len(numbers)):
    #     for j in range(i + 1, len(numbers)):
    #         if numbers[i] + numbers[j] == target:
    #             return [i + 1, j + 1]
    # Correct but O(n^2): it ignores the fact that the array is SORTED.

    # ---- EFFICIENT two-pointer version (canonical) ----------------------
    left = 0
    right = len(numbers) - 1
    while left < right:
        s = numbers[left] + numbers[right]
        if s == target:
            # Found it — convert 0-based indices to 1-based.
            return [left + 1, right + 1]
        elif s < target:
            # Sum too small: only a larger left value can help -> move left up.
            left += 1
        else:
            # Sum too big: only a smaller right value can help -> move right down.
            right -= 1
    # Per the problem a solution always exists, so we never reach here.
    return [-1, -1]
'''),

    code('''\
# TESTS for two_sum_sorted
assert two_sum_sorted([2, 7, 11, 15], 9) == [1, 2]
assert two_sum_sorted([2, 3, 4], 6) == [1, 3]
assert two_sum_sorted([-1, 0], -1) == [1, 2]        # edge: negatives, 2 elems
assert two_sum_sorted([5, 25, 75], 100) == [2, 3]
assert two_sum_sorted([1, 1], 2) == [1, 2]          # edge: duplicates
assert two_sum_sorted([0, 0, 3, 4], 0) == [1, 2]    # duplicate zeros pair
assert two_sum_sorted([-3, -1, 2, 4], 1) == [1, 4]  # mixed signs (-3 + 4)
print("✅ Two Sum II - Sorted Input passed")
'''),
]


# ====================================================================== #
# Q3 (harder): 3Sum
# ====================================================================== #
CELLS += [
    md("""\
### Question: 3Sum  *(harder)*

Given an integer array `nums`, return **all unique triplets**
`[nums[i], nums[j], nums[k]]` such that `i`, `j`, `k` are distinct indices and
`nums[i] + nums[j] + nums[k] == 0`. The solution set must **not contain
duplicate triplets**. Order of triplets and of numbers within a triplet does
not matter for correctness, but this implementation returns each triplet sorted
ascending.

Implement `three_sum(nums)`.

**Example**
```
Input:  nums = [-1, 0, 1, 2, -1, -4]
Output: [[-1, -1, 2], [-1, 0, 1]]

Input:  nums = [0, 1, 1]
Output: []          # no triplet sums to 0

Input:  nums = [0, 0, 0]
Output: [[0, 0, 0]]
```

**Constraints note:** handle empty/short arrays (fewer than 3 elements → `[]`)
and arrays full of duplicates. The standard approach: **sort**, fix one element,
then run a **converging two-pointer** scan on the rest, carefully **skipping
duplicates** to keep triplets unique → `O(n²)` time.
"""),

    code('''\
def three_sum(nums):
    """Return all unique triplets in nums that sum to zero.

    Args:
        nums: list[int].
    Returns:
        list[list[int]] — each inner list is one unique triplet (sorted asc).
    """
    # Your code here
    return []  # runnable placeholder
'''),

    code('''\
def three_sum(nums):
    """Sort + converging two-pointer 3Sum. O(n^2) time, O(1) extra space."""
    # ---- NAIVE approach (three nested loops + a set for de-dup) ----------
    # result = set()
    # n = len(nums)
    # for i in range(n):
    #     for j in range(i + 1, n):
    #         for k in range(j + 1, n):
    #             if nums[i] + nums[j] + nums[k] == 0:
    #                 result.add(tuple(sorted((nums[i], nums[j], nums[k]))))
    # return [list(t) for t in result]
    # Correct but O(n^3). The sort + two-pointer version below is O(n^2).

    # ---- EFFICIENT version (canonical) ----------------------------------
    nums = sorted(nums)            # sort so two pointers + dup-skipping work
    n = len(nums)
    result = []

    for i in range(n - 2):         # fix the first element; need 2 more after it
        # Skip duplicate values for the fixed element to avoid duplicate triplets.
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        # Small optimization: smallest possible sum already positive -> done.
        if nums[i] > 0:
            break

        left = i + 1
        right = n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                # Move BOTH pointers past their duplicates so we don't re-add.
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
            elif total < 0:
                left += 1          # need a bigger sum -> move left up
            else:
                right -= 1         # need a smaller sum -> move right down

    return result
'''),

    code('''\
# TESTS for three_sum
def _norm(triplets):
    # Normalize for order-independent comparison: sort each triplet, then sort all.
    return sorted(sorted(t) for t in triplets)

assert _norm(three_sum([-1, 0, 1, 2, -1, -4])) == _norm([[-1, -1, 2], [-1, 0, 1]])
assert three_sum([]) == []                      # edge: empty
assert three_sum([0]) == []                     # edge: single element
assert three_sum([1, 2]) == []                  # edge: too short for a triplet
assert three_sum([0, 1, 1]) == []               # edge: no triplet sums to 0
assert _norm(three_sum([0, 0, 0])) == _norm([[0, 0, 0]])     # all-duplicate
assert _norm(three_sum([0, 0, 0, 0])) == _norm([[0, 0, 0]])  # dup-skip -> one triplet
assert _norm(three_sum([-2, 0, 1, 1, 2])) == _norm([[-2, 0, 2], [-2, 1, 1]])
# No accidental duplicate triplets in the output:
res = three_sum([-1, -1, 0, 1, 1, 2, -1])
assert len(res) == len({tuple(t) for t in res})
print("✅ 3Sum passed")
'''),
]
