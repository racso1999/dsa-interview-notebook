from nbhelp import md, code

CELLS = [
    # 1. Intuition --------------------------------------------------------
    md(
        """## 4. Binary Search

**Intuition**

Binary search is about repeatedly **halving a search space**. At every step you
look at the middle candidate, decide which half *cannot* contain the answer, and
throw it away. Each comparison removes half of what's left, so you reach the
answer in about `log2(n)` steps instead of `n`.

The classic picture is "find a value in a sorted array", but the real idea is
more general: **binary search works on anything monotonic**. If you can phrase
your problem as a predicate `f(x)` that is `False, False, ..., False, True, True, ..., True`
(or the reverse) as `x` increases, you can binary-search for the boundary — even
when there is no array at all. This is called **"binary searching on the answer"**:
you guess an answer, ask a yes/no monotonic question, and narrow the guess range.

**When to use**
- The input is **sorted** (or can be treated as sorted) and you want an index.
- You want the **smallest / largest `X` that satisfies a monotonic condition**
  (e.g. smallest speed, smallest capacity, largest length).
- You need `O(log n)` lookups instead of `O(n)`.

**Recognition tell**
> "Sorted input" **or** "find the minimum/maximum `X` such that some monotonic
> condition holds" → reach for binary search.

**Tiny worked example** — find `7` in `[1, 3, 5, 7, 9, 11]` (indices 0..5):
1. `lo=0, hi=6` (half-open: `hi` is one past the last valid index).
   `mid=3`, `nums[3]=7` → found at index 3. Done in one step.

Searching for `8` (absent): we'd keep halving until `lo == hi`, the empty range,
and report "not found".

**The half-open invariant**

A huge source of off-by-one bugs is being sloppy about whether `hi` is inclusive.
We use the **half-open interval `[lo, hi)`** convention: `lo` is the first index
still in play, `hi` is **one past** the last index still in play. The search space
is the indices `lo, lo+1, ..., hi-1`. It is empty exactly when `lo == hi`. Keeping
this invariant rock-solid is what makes the boundary updates obvious:
- if the answer is to the **right** of `mid`, set `lo = mid + 1` (drop `mid`);
- if the answer is at or to the **left** of `mid`, set `hi = mid`.
"""
    ),
    # 2. Reference implementation ----------------------------------------
    code(
        '''def binary_search(nums, target):
    """Return the index of `target` in the sorted list `nums`, or -1 if absent.

    Uses the half-open interval [lo, hi):
      - lo = first index that might still hold the target
      - hi = ONE PAST the last index that might still hold the target
      - the live search space is nums[lo:hi]; it is empty when lo == hi
    """
    lo, hi = 0, len(nums)          # start with the full range [0, len(nums))

    while lo < hi:                 # keep going while the range is non-empty
        # Compute mid WITHOUT risking overflow in languages with fixed-size ints.
        # Python ints are unbounded so `(lo + hi) // 2` is fine, but this form is
        # the safe, portable habit worth keeping.
        mid = lo + (hi - lo) // 2

        if nums[mid] == target:
            return mid             # direct hit
        elif nums[mid] < target:
            # target must be in the RIGHT half; mid is too small, discard it.
            lo = mid + 1
        else:  # nums[mid] > target
            # target must be in the LEFT half; mid is too big, discard it.
            # hi is exclusive, so hi = mid (NOT mid - 1) keeps the invariant.
            hi = mid

    return -1                      # range collapsed to empty: not found
'''
    ),
    # 3. Dry-run trace ----------------------------------------------------
    code(
        '''# DRY-RUN TRACE: watch lo / mid / hi shrink the search space.
demo = [1, 3, 5, 7, 9, 11, 13]
target = 11

lo, hi = 0, len(demo)
print(f"Searching for {target} in {demo}")
print(f"{'lo':>3} {'mid':>3} {'hi':>3}  nums[mid]")
while lo < hi:
    mid = lo + (hi - lo) // 2
    print(f"{lo:>3} {mid:>3} {hi:>3}  {demo[mid]}")
    if demo[mid] == target:
        print(f"--> found {target} at index {mid}")
        break
    elif demo[mid] < target:
        lo = mid + 1               # go right
    else:
        hi = mid                   # go left

# Sanity check against the reference function.
print("binary_search result:", binary_search(demo, target))
'''
    ),
    # 4. Complexity & pitfalls -------------------------------------------
    md(
        """### Complexity & pitfalls

| Operation | Time | Space |
|-----------|------|-------|
| Binary search lookup | **O(log n)** | O(1) iterative |
| Binary search on the answer | **O(log(range) · cost_of_check)** | O(1) |
| (Pre-requisite) sorting an unsorted input | O(n log n) | depends on sort |

**Pitfalls**
1. **Overflow-style `mid`.** `mid = (lo + hi) // 2` can overflow fixed-width
   integers in C/Java/Go. Prefer `mid = lo + (hi - lo) // 2`. (Harmless in Python,
   but a good universal habit.)
2. **Infinite loops from a wrong boundary update.** If you ever leave `mid` *in*
   the live range after rejecting it (e.g. writing `lo = mid` instead of
   `lo = mid + 1`), the range can stop shrinking and the loop spins forever.
   Each iteration MUST strictly shrink `[lo, hi)`.
3. **Off-by-one from mixing conventions.** Don't mix inclusive `hi` (`while lo <= hi`,
   `hi = mid - 1`) with exclusive `hi` (`while lo < hi`, `hi = mid`). Pick ONE and
   keep the invariant. This module uses the half-open `[lo, hi)` form everywhere.
4. **Searching unsorted / non-monotonic data.** Binary search is only valid when
   the predicate is monotonic along the search axis. Verify the monotonicity
   before trusting the result.
"""
    ),
    # ====================================================================
    # Q1 — Search Insert Position (easy)
    # ====================================================================
    md(
        """### Question: Search Insert Position  *(easy)*

Given a **sorted** array of distinct integers `nums` and a `target`, return the
index where `target` is found. If it is not present, return the index where it
would be inserted to keep the array sorted. This is the classic **lower bound**:
the first index `i` such that `nums[i] >= target`.

**Example**
```
search_insert([1, 3, 5, 6], 5) == 2   # found at index 2
search_insert([1, 3, 5, 6], 2) == 1   # would go between 1 and 3
search_insert([1, 3, 5, 6], 7) == 4   # would go at the end
search_insert([1, 3, 5, 6], 0) == 0   # would go at the front
```

**Constraints**
- `0 <= len(nums) <= 10^4`
- `nums` is sorted in ascending order with distinct values.
- `-10^4 <= nums[i], target <= 10^4`
- Aim for `O(log n)`.
"""
    ),
    code(
        '''def search_insert(nums, target):
    """Return index of target, or the index where it would be inserted.

    Equivalent to the lower bound: first i with nums[i] >= target.
    """
    # Your code here
    return 0  # runnable placeholder
'''
    ),
    code(
        '''# --- NAIVE: linear scan, O(n) ---------------------------------------
def search_insert_naive(nums, target):
    # Walk left to right; the first index whose value is >= target is the answer.
    for i, x in enumerate(nums):
        if x >= target:
            return i
    # Everything was smaller than target -> it belongs at the very end.
    return len(nums)


# --- EFFICIENT: binary search for the lower bound, O(log n) ----------
# This is the canonical implementation.
def search_insert(nums, target):
    """Lower bound via half-open binary search: first i with nums[i] >= target."""
    lo, hi = 0, len(nums)          # candidate answers live in [lo, hi]; hi is valid
    # NOTE: here hi can legitimately equal len(nums) (insert at the end), so the
    # search space of *answers* is [0, len(nums)], which we model as lo < hi over
    # the index range, collapsing onto the boundary.
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] < target:
            # nums[mid] is too small to be the boundary; answer is strictly right.
            lo = mid + 1
        else:
            # nums[mid] >= target: mid is a valid candidate, keep it (exclusive hi).
            hi = mid
    return lo                      # lo == hi == first index with value >= target
'''
    ),
    code(
        '''# --- TESTS: Search Insert Position ----------------------------------
assert search_insert([1, 3, 5, 6], 5) == 2          # found in the middle
assert search_insert([1, 3, 5, 6], 2) == 1          # inserted in the middle
assert search_insert([1, 3, 5, 6], 7) == 4          # inserted at the end
assert search_insert([1, 3, 5, 6], 0) == 0          # inserted at the front
assert search_insert([], 5) == 0                    # EDGE: empty array
assert search_insert([1], 0) == 0                   # EDGE: single, before
assert search_insert([1], 1) == 0                   # EDGE: single, equal
assert search_insert([1], 2) == 1                   # EDGE: single, after

# Cross-check the efficient solution against the naive one on every position.
for arr in ([], [2], [1, 3, 5, 6], [-4, -1, 0, 3, 10]):
    for t in range(-6, 12):
        assert search_insert(arr, t) == search_insert_naive(arr, t), (arr, t)

print("✅ Search Insert Position passed")
'''
    ),
    # ====================================================================
    # Q2 — Search in Rotated Sorted Array (medium)
    # ====================================================================
    md(
        """### Question: Search in Rotated Sorted Array  *(medium)*

An ascending sorted array of **distinct** integers has been **rotated** at some
unknown pivot. For example `[0, 1, 2, 4, 5, 6, 7]` might become
`[4, 5, 6, 7, 0, 1, 2]`. Given such an array `nums` and a `target`, return its
index, or `-1` if it is not present. You must run in **O(log n)**.

**Example**
```
search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
search_rotated([1], 0) == -1
```

**Key idea:** at any `mid`, at least one of the two halves `[lo, mid]` and
`[mid, hi-1]` is **fully sorted**. Detect the sorted half, check whether `target`
falls inside its known range, and discard the other half — monotonicity restored.

**Constraints**
- `0 <= len(nums) <= 5000`
- All values distinct; `-10^4 <= nums[i], target <= 10^4`.
"""
    ),
    code(
        '''def search_rotated(nums, target):
    """Return index of target in a rotated sorted array, or -1. O(log n)."""
    # Your code here
    return -1  # runnable placeholder
'''
    ),
    code(
        '''# --- NAIVE: linear scan, O(n) ---------------------------------------
def search_rotated_naive(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i
    return -1


# --- EFFICIENT: modified binary search, O(log n) --------------------
# This is the canonical implementation.
def search_rotated(nums, target):
    """Binary search adapted for one rotation point.

    Invariant trick: one side of `mid` is always a clean sorted run. We figure
    out which side is sorted, then test whether `target` lies within that side's
    value range to decide which half to keep.
    """
    lo, hi = 0, len(nums) - 1      # INCLUSIVE bounds here for clarity with values
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid

        # Is the LEFT half [lo, mid] sorted (no pivot inside it)?
        if nums[lo] <= nums[mid]:
            # Left half is sorted. Is target within [nums[lo], nums[mid])?
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1       # target is in the sorted left half
            else:
                lo = mid + 1       # otherwise it must be on the right
        else:
            # Right half [mid, hi] is sorted. Is target within (nums[mid], nums[hi]]?
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1       # target is in the sorted right half
            else:
                hi = mid - 1       # otherwise it must be on the left
    return -1
'''
    ),
    code(
        '''# --- TESTS: Search in Rotated Sorted Array --------------------------
assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4    # in the rotated part
assert search_rotated([4, 5, 6, 7, 0, 1, 2], 4) == 0    # at the front
assert search_rotated([4, 5, 6, 7, 0, 1, 2], 2) == 6    # at the end
assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1   # absent
assert search_rotated([], 5) == -1                      # EDGE: empty
assert search_rotated([1], 1) == 0                      # EDGE: single, present
assert search_rotated([1], 0) == -1                     # EDGE: single, absent
assert search_rotated([3, 1], 1) == 1                   # EDGE: tiny rotation

# Exhaustively cross-check against the naive scan for every rotation of a range.
base = [0, 1, 2, 4, 5, 6, 7]
for r in range(len(base)):
    rotated = base[r:] + base[:r]           # all possible rotations
    for t in range(-2, 10):
        assert search_rotated(rotated, t) == search_rotated_naive(rotated, t), (rotated, t)

print("✅ Search in Rotated Sorted Array passed")
'''
    ),
    # ====================================================================
    # Q3 — Koko Eating Bananas (harder)
    # ====================================================================
    md(
        """### Question: Koko Eating Bananas  *(harder)*

Koko has `n` piles of bananas; `piles[i]` is the size of pile `i`. A guard returns
in `h` hours. Each hour Koko picks one pile and eats up to `k` bananas from it; if
the pile has fewer than `k`, she eats it all and is done for that hour (she will
not move to another pile in the same hour). Return the **smallest integer eating
speed `k`** such that she finishes all the bananas within `h` hours.

**Example**
```
min_eating_speed([3, 6, 7, 11], 8) == 4
min_eating_speed([30, 11, 23, 4, 20], 5) == 30
min_eating_speed([30, 11, 23, 4, 20], 6) == 23
```

**Why binary search on the answer?** The time to finish is
`sum(ceil(pile / k) for pile in piles)`. As `k` increases, this time **only
decreases** — it's monotonic. So the predicate `can_finish(k) = (time(k) <= h)`
is `False ... False, True ... True`. We binary-search for the **first** `k`
where it flips to `True`. Speed range: `1` to `max(piles)`.

**Constraints**
- `1 <= len(piles) <= 10^4`
- `len(piles) <= h <= 10^9`
- `1 <= piles[i] <= 10^9`
"""
    ),
    code(
        '''def min_eating_speed(piles, h):
    """Smallest integer speed k so Koko eats all piles within h hours."""
    # Your code here
    return 1  # runnable placeholder
'''
    ),
    code(
        '''import math


# --- NAIVE: try every speed from 1 upward, O(max(piles) * n) ---------
def min_eating_speed_naive(piles, h):
    def hours_needed(k):
        # ceil(pile / k) hours per pile, summed.
        return sum(math.ceil(pile / k) for pile in piles)

    k = 1
    while hours_needed(k) > h:      # first k that fits in h hours
        k += 1
    return k


# --- EFFICIENT: binary search on the answer, O(n * log(max(piles))) --
# This is the canonical implementation.
def min_eating_speed(piles, h):
    """Binary-search the smallest speed k with hours_needed(k) <= h.

    `hours_needed(k)` is monotonically NON-INCREASING in k, so the predicate
    `hours_needed(k) <= h` is monotone -> we can binary search for its boundary.
    """
    def hours_needed(k):
        # Integer ceil without floats: (pile + k - 1) // k.
        return sum((pile + k - 1) // k for pile in piles)

    lo, hi = 1, max(piles)         # speed 1 is slowest; max(piles) finishes any
                                   # single pile in 1 hour -> always feasible.
    while lo < hi:                 # half-open search for the smallest feasible k
        mid = lo + (hi - lo) // 2
        if hours_needed(mid) <= h:
            hi = mid               # mid works; maybe a smaller speed also works
        else:
            lo = mid + 1           # mid too slow; need a strictly faster speed
    return lo                      # lo == hi == smallest feasible speed
'''
    ),
    code(
        '''# --- TESTS: Koko Eating Bananas -------------------------------------
assert min_eating_speed([3, 6, 7, 11], 8) == 4
assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30      # h == n: must eat fastest
assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
assert min_eating_speed([1], 1) == 1                       # EDGE: single small pile
assert min_eating_speed([1000000000], 2) == 500000000      # EDGE: huge pile, 2 hours
assert min_eating_speed([5], 5) == 1                       # EDGE: lots of time -> speed 1
assert min_eating_speed([312884470], 968709470) == 1       # EDGE: enormous h -> speed 1

# Cross-check against the naive search on small inputs.
for piles in ([3, 6, 7, 11], [30, 11, 23, 4, 20], [1, 1, 1], [8]):
    for h in range(len(piles), len(piles) + 12):
        assert min_eating_speed(piles, h) == min_eating_speed_naive(piles, h), (piles, h)

print("✅ Koko Eating Bananas passed")
'''
    ),
]
