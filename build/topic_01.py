from nbhelp import md, code

CELLS = [
    # ------------------------------------------------------------------ #
    # 1. Intro + Intuition
    # ------------------------------------------------------------------ #
    md(r"""## 1. Arrays & Hashing

### Intuition

A **hash map** (Python `dict`) and a **hash set** (Python `set`) are the workhorses
of array problems. The mental model:

> A hash map is a magic filing cabinet. You hand it a *key*, and it instantly
> jumps to the right drawer — no flipping through every folder. That jump is
> **O(1) on average**, regardless of how many items are stored.

How does it do this? It runs the key through a **hash function** that turns it into
a number, and that number tells it which "bucket" the value lives in. You don't
search; you *compute the address*.

**The trade-off: space for time.** A list lets you ask "what's at index 5?" in
O(1), but asking "is the value 5 anywhere in here?" costs O(n) — you must scan.
A hash set answers "is 5 in here?" in O(1) by spending extra memory on the bucket
structure. You pay memory to buy speed.

**When to reach for it — the recognition tells:**

- *"Have I seen this before?"* → put things in a **set**, check membership in O(1).
- *"How many times does X appear?"* / *"count of ..."* → a **`Counter`** (a dict
  of value → frequency).
- *"Find a pair / complement that sums/matches to something"* → a **dict** mapping
  value → index, so the partner is a single O(1) lookup away.
- *"Group things that share a property"* → a dict keyed by that property.

**Tiny worked example.** To find the first non-repeating character in `"aabbc"`:
brute force would, for each character, rescan the whole string to count it — that's
O(n²). Instead, walk once building a frequency map `{a:2, b:2, c:1}` (O(n)), then
walk again and return the first character whose count is 1 — here `c`. Two linear
passes, **O(n) total**, because each "how many times?" lookup is O(1).

Whenever a naive solution has a nested loop that re-scans data to *recognise*,
*count*, or *match* something, a hash structure usually collapses it to one pass.
"""),

    # ------------------------------------------------------------------ #
    # 2. Reference implementation
    # ------------------------------------------------------------------ #
    code(r'''from collections import Counter


def first_unique_char(s):
    """Return the index of the first non-repeating character in s,
    or -1 if every character repeats.

    Strategy: count everything once, then scan once for the first count==1.
    """
    # STEP 1 — Build a frequency map in a single O(n) pass.
    # Counter is a dict subclass: Counter("leetcode") -> {'l':1,'e':3,...}.
    # Each lookup/update into this map is O(1) on average.
    freq = Counter(s)

    # STEP 2 — Scan the string left-to-right (preserving original order).
    # The FIRST character whose stored count is exactly 1 is our answer.
    # Because step 1 already counted occurrences, this check is O(1) per char,
    # so the whole scan is O(n) instead of the O(n^2) "re-count each time".
    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i

    # STEP 3 — Fell through the loop: no character was unique.
    return -1
'''),

    # ------------------------------------------------------------------ #
    # 3. Dry-run trace
    # ------------------------------------------------------------------ #
    code(r'''# DRY RUN — watch the mechanism on the tiny input "leetcode".
demo = "leetcode"

# Step 1: the frequency map built in one pass.
freq_demo = Counter(demo)
print("input         :", demo)
print("frequency map :", dict(freq_demo))   # {'l':1,'e':3,'t':1,'c':1,'o':1,'d':1}
print()

# Step 2: scan left-to-right, printing each decision until we find count == 1.
print("scanning for the first character with count == 1:")
for i, ch in enumerate(demo):
    unique = freq_demo[ch] == 1
    print(f"  index {i}: '{ch}' has count {freq_demo[ch]} -> "
          f"{'UNIQUE, return ' + str(i) if unique else 'repeats, keep going'}")
    if unique:
        break

print()
print("first_unique_char('leetcode') =", first_unique_char(demo),
      "  (the 'l' at index 0)")
'''),

    # ------------------------------------------------------------------ #
    # 4. Complexity & pitfalls
    # ------------------------------------------------------------------ #
    md(r"""### Complexity & pitfalls

For the two-pass `first_unique_char` (n = length of input):

| Operation                     | Time (avg) | Space |
|-------------------------------|------------|-------|
| Build the frequency `Counter` | O(n)       | O(k)  |
| Scan for the first unique     | O(n)       | O(1)  |
| **Total**                     | **O(n)**   | **O(k)** |

(k = number of *distinct* keys; for lowercase ASCII, k ≤ 26, so space is O(1).)
Single `dict`/`set` membership, insertion, and lookup are **O(1) average**.

**Common bugs & edge cases:**

1. **O(1) is only *average*.** Adversarial keys that all collide into one bucket
   degrade to O(n) per op. Standard library types are fine in practice, but never
   *rely* on worst-case O(1).
2. **Unhashable / mutable keys.** `list`, `dict`, and `set` are unhashable —
   `{[1,2]: "x"}` raises `TypeError`. Use a `tuple` (or `frozenset`) as the key.
   A mutable key that you mutate *after* inserting it silently "loses" its slot.
3. **Custom objects need `__hash__` and `__eq__` to agree.** If two objects are
   `==` they MUST hash equal, or sets/dicts will store duplicates and miss lookups.
   Defining `__eq__` without `__hash__` makes a class unhashable by default.
4. **Empty input.** `first_unique_char("")` returns `-1` — make sure your loops and
   "no answer" sentinel handle the empty case rather than crashing or returning `0`.
"""),

    # ================================================================== #
    # Q1 — Two Sum (easy)
    # ================================================================== #
    md(r"""### Question: Two Sum  *(easy)*

Given an array of integers `nums` and an integer `target`, return the **indices**
of the two numbers that add up to `target`. Exactly one valid answer exists, and
you may not use the same element twice.

**Example**

```
Input : nums = [2, 7, 11, 15], target = 9
Output: [0, 1]            # because nums[0] + nums[1] == 2 + 7 == 9
```

**Constraints / notes:** `2 <= len(nums)`. The answer is guaranteed unique.
Return the indices in any order. Values may be negative.
"""),

    code(r'''def two_sum(nums, target):
    """Return indices [i, j] such that nums[i] + nums[j] == target.

    Args:
        nums: list of integers.
        target: the desired sum.
    Returns:
        A list of two indices, or [] if (hypothetically) none exist.
    """
    # Your code here
    return []  # runnable placeholder so this cell executes without error
'''),

    code(r'''def two_sum(nums, target):
    # ---- NAIVE (brute force), O(n^2) time, O(1) space -----------------
    # Check every pair (i, j); return the first that sums to target.
    #   for i in range(len(nums)):
    #       for j in range(i + 1, len(nums)):
    #           if nums[i] + nums[j] == target:
    #               return [i, j]
    # Correct, but the nested loop re-scans for each i.

    # ---- EFFICIENT (canonical), O(n) time, O(n) space ----------------
    # Insight: as we walk the array, for each number x we need its
    # COMPLEMENT (target - x). If we've already seen that complement,
    # we have our pair. A dict mapping value -> index makes "have I seen
    # the complement?" an O(1) lookup, so one pass suffices.
    seen = {}  # value -> index at which we saw it
    for i, x in enumerate(nums):
        complement = target - x
        if complement in seen:          # O(1) membership test
            return [seen[complement], i]
        seen[x] = i                     # record x for future complements
    return []  # no pair found (won't happen given the problem's guarantee)
'''),

    code(r'''# TESTS — two_sum
assert two_sum([2, 7, 11, 15], 9) == [0, 1]          # basic case
assert two_sum([3, 2, 4], 6) == [1, 2]               # answer not at the start
assert two_sum([3, 3], 6) == [0, 1]                  # duplicate values
assert two_sum([-1, -2, -3, -4], -6) == [1, 3]       # negatives
assert sorted(two_sum([0, 4, 3, 0], 0)) == [0, 3]    # two zeros sum to target
# Edge: minimal length input (exactly two elements that match).
assert two_sum([1, 5], 6) == [0, 1]
# Edge: no valid pair -> placeholder empty list.
assert two_sum([1, 2, 3], 100) == []
print("✅ Two Sum passed")
'''),

    # ================================================================== #
    # Q2 — Group Anagrams (medium)
    # ================================================================== #
    md(r"""### Question: Group Anagrams  *(medium)*

Given a list of strings `strs`, group the **anagrams** together. Two strings are
anagrams if one is a rearrangement of the other's letters. Return a list of the
groups (each group is a list of strings). Order of groups and within groups does
not matter.

**Example**

```
Input : strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
Output: [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
```

**Constraints / notes:** strings contain lowercase letters; `strs` may be empty
or contain empty strings. All anagrams share a *canonical signature* — find a key
that's identical for every member of a group.
"""),

    code(r'''def group_anagrams(strs):
    """Group anagrams together.

    Args:
        strs: list of strings.
    Returns:
        A list of groups, where each group is a list of mutually-anagram strings.
    """
    # Your code here
    return []  # runnable placeholder so this cell executes without error
'''),

    code(r'''from collections import defaultdict


def group_anagrams(strs):
    # ---- NAIVE, O(n^2 * k) ------------------------------------------
    # For each string, compare against every existing group's representative
    # by sorting/counting both — quadratic in the number of strings.
    # Works, but redundantly recomputes signatures over and over.

    # ---- EFFICIENT (canonical), O(n * k log k) ----------------------
    # Insight: anagrams are exactly the strings with the same multiset of
    # letters. If we map each string to a CANONICAL KEY that is identical
    # for all its anagrams, we can bucket them in one pass with a dict.
    # Here the key is the sorted-letters tuple: sorted("eat") == sorted("tea").
    # (k = string length; sorting costs k log k per string.)
    groups = defaultdict(list)          # signature -> list of original strings
    for s in strs:
        key = tuple(sorted(s))          # canonical, hashable signature
        groups[key].append(s)           # O(1) average bucket append
    return list(groups.values())
'''),

    code(r'''# TESTS — group_anagrams
def _norm(groups):
    # Normalise for order-insensitive comparison: sort within each group,
    # then sort the list of groups.
    return sorted(sorted(g) for g in groups)


assert _norm(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == \
    _norm([["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])
# Edge: empty input -> no groups.
assert group_anagrams([]) == []
# Edge: single element.
assert group_anagrams(["abc"]) == [["abc"]]
# Edge: empty strings are anagrams of each other.
assert _norm(group_anagrams(["", ""])) == [["", ""]]
# Edge: no two strings are anagrams -> every group has size 1.
assert _norm(group_anagrams(["a", "b", "c"])) == [["a"], ["b"], ["c"]]
print("✅ Group Anagrams passed")
'''),

    # ================================================================== #
    # Q3 — Longest Consecutive Sequence (harder)
    # ================================================================== #
    md(r"""### Question: Longest Consecutive Sequence  *(harder)*

Given an unsorted array `nums`, return the length of the longest run of
**consecutive integers** (e.g. 1,2,3,4). The elements need not be adjacent in the
array. Your algorithm must run in **O(n)** time.

**Example**

```
Input : nums = [100, 4, 200, 1, 3, 2]
Output: 4                # the run 1, 2, 3, 4 has length 4
```

**Constraints / notes:** `nums` may be empty (answer 0) and may contain
duplicates (they don't extend a run). Sorting would be O(n log n) — too slow;
the O(n) trick uses a set and only starts counting from the *beginning* of a run.
"""),

    code(r'''def longest_consecutive(nums):
    """Return the length of the longest consecutive-integer run in nums.

    Args:
        nums: list of integers (unsorted, possibly empty / with duplicates).
    Returns:
        The length (int) of the longest consecutive sequence; 0 if empty.
    """
    # Your code here
    return 0  # runnable placeholder so this cell executes without error
'''),

    code(r'''def longest_consecutive(nums):
    # ---- NAIVE, O(n log n) ------------------------------------------
    # Sort the unique values, then walk counting consecutive steps.
    # Simple, but the sort violates the required O(n) bound.

    # ---- EFFICIENT (canonical), O(n) time, O(n) space ----------------
    # Insight: dump everything into a set for O(1) membership. A number x
    # is the START of a run only if x-1 is NOT in the set. We only bother
    # counting upward from those starts. Each number is visited at most
    # twice total (once as a candidate, once while walking a run it belongs
    # to), so the whole thing is O(n) despite the nested while loop.
    num_set = set(nums)
    best = 0
    for x in num_set:
        if x - 1 not in num_set:        # x is the smallest of its run
            length = 1
            cur = x
            while cur + 1 in num_set:   # walk forward through the run
                cur += 1
                length += 1
            best = max(best, length)
    return best
'''),

    code(r'''# TESTS — longest_consecutive
assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4      # run 1..4
assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
# Edge: empty input -> 0.
assert longest_consecutive([]) == 0
# Edge: single element -> 1.
assert longest_consecutive([42]) == 1
# Edge: duplicates do not extend the run.
assert longest_consecutive([1, 2, 2, 3]) == 3
# Edge: no two numbers are consecutive -> longest run is 1.
assert longest_consecutive([10, 30, 20]) == 1
# Edge: negatives spanning zero.
assert longest_consecutive([-2, -1, 0, 1, 5]) == 4
print("✅ Longest Consecutive Sequence passed")
'''),
]
