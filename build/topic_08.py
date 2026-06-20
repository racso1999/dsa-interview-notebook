from nbhelp import md, code

CELLS = [
    # ------------------------------------------------------------------ #
    # 1. Intro + Intuition
    # ------------------------------------------------------------------ #
    md(r"""## 8. Heaps / Priority Queues

### Intuition

A **binary heap** is a tree-shaped data structure that keeps the *smallest* (or
*largest*) element instantly reachable. The mental model:

> A heap is a **tournament bracket that re-seeds itself**. The champion (the min
> or max) always sits at the top, ready to be read in **O(1)**. When you add a
> new player or remove the champion, only one path up/down the bracket needs to
> be re-played — that's **O(log n)** because the tree is only ~log n tall.

Python's `heapq` module gives you a heap built on top of a plain list. The key
facts:

- `heapq` is a **MIN-heap**: `heap[0]` is always the *smallest* element.
- **To get a MAX-heap, negate the values** on the way in and negate again on the
  way out (or store `(-priority, item)` tuples).
- Operations: `heappush(h, x)` and `heappop(h)` are **O(log n)**; peeking at
  `h[0]` is **O(1)**; `heapify(lst)` turns an existing list into a heap **in
  place in O(n)** (faster than n pushes!).

**When to reach for a heap — the recognition tells:**

- *"Find the **K largest / smallest / closest**"* → keep a heap of size K.
- *"**Merge K** sorted lists / streams"* → a heap of the K current front
  elements.
- *"Running / streaming median"* or *"top element keeps changing"* → two heaps,
  or one heap you push/pop as data flows in.
- Anything where you repeatedly need "the next best thing" without fully sorting.

**Tiny worked example.** To find the 2 largest of `[5, 1, 8, 3, 9]` you do *not*
need to sort everything (O(n log n)). Keep a **min-heap of size 2**. Push items;
whenever the heap grows past 2, pop the smallest. After processing all elements
the heap holds the 2 largest, and `heap[0]` is the 2nd largest (`8`). Each push/
pop is O(log k), so the total is **O(n log k)** — much better than O(n log n)
when k is small.

**The size-K heap trick.** For "top-K" problems, never keep all n elements. Hold
a heap capped at size K: for *K largest* use a **min-heap** (so the weakest
survivor is on top, ready to be evicted); for *K smallest* use a **max-heap**.
This gives **O(n log k)** time and **O(k)** space.
"""),

    # ------------------------------------------------------------------ #
    # 2. Reference implementation
    # ------------------------------------------------------------------ #
    code(r'''import heapq


def k_largest(nums, k):
    """Return the k largest values of `nums` (in heap order, not sorted).

    Strategy: keep a MIN-heap holding at most k elements. The min-heap's
    root (heap[0]) is the SMALLEST of the survivors — i.e. the weakest of
    our current "top k". When a new number arrives we push it, and if the
    heap now holds more than k items we pop that weakest one off. Whatever
    survives to the end is, by definition, the k largest.

    Time:  O(n log k)   (each of n elements does an O(log k) push/pop)
    Space: O(k)         (the heap never exceeds size k)
    """
    heap = []  # a MIN-heap of the k largest seen so far
    for x in nums:
        heapq.heappush(heap, x)      # add the newcomer            -> O(log k)
        if len(heap) > k:            # too many survivors?
            heapq.heappop(heap)      # evict the smallest survivor -> O(log k)
    return heap  # holds exactly k items (assuming k <= len(nums))
''',),

    # ------------------------------------------------------------------ #
    # 3. Dry-run trace
    # ------------------------------------------------------------------ #
    code(r'''# DRY RUN: watch a size-k MIN-heap evolve while finding the 2 largest.
# We re-implement k_largest inline so we can print after every element.
demo_nums = [5, 1, 8, 3, 9]
demo_k = 2

trace_heap = []
print(f"Finding the {demo_k} largest of {demo_nums}\n")
for x in demo_nums:
    heapq.heappush(trace_heap, x)
    action = f"push {x}"
    if len(trace_heap) > demo_k:
        evicted = heapq.heappop(trace_heap)
        action += f", evict smallest ({evicted})"
    # heap[0] is the weakest survivor (the smallest of the current top-k)
    print(f"after {action:<28} -> heap={trace_heap}  (root={trace_heap[0]})")

print(f"\nResult: the {demo_k} largest are {sorted(trace_heap, reverse=True)}")
print(f"And k_largest() agrees: {sorted(k_largest(demo_nums, demo_k), reverse=True)}")
''',),

    # ------------------------------------------------------------------ #
    # 4. Complexity & pitfalls
    # ------------------------------------------------------------------ #
    md(r"""### Complexity & pitfalls

| Operation                         | Time       | Notes                                  |
|-----------------------------------|------------|----------------------------------------|
| `h[0]` (peek min)                 | O(1)       | root is always the smallest            |
| `heappush(h, x)`                  | O(log n)   | sift the newcomer up                   |
| `heappop(h)`                      | O(log n)   | sift the last element down             |
| `heapify(lst)`                    | **O(n)**   | NOT O(n log n) — bottom-up build       |
| `heapq.nlargest/nsmallest(k, it)` | O(n log k) | convenient size-k heap under the hood  |
| Build by n pushes                 | O(n log n) | slower than one `heapify`              |
| Top-K via size-K heap             | O(n log k) | vs O(n log n) for a full sort          |

**Pitfalls:**

1. **`heapq` is min-only.** There is no max-heap. For a max-heap, **negate**
   values (`heappush(h, -x)` and negate on pop), or store `(-priority, item)`.
   Forgetting to negate on the way *out* is a classic bug.
2. **Tuple comparison ties.** Heaps compare items with `<`. If you push
   `(priority, obj)` and two priorities tie, Python compares the *second*
   field — and if `obj` isn't orderable (e.g. a dict) it raises `TypeError`.
   Fix: push `(priority, tiebreak_counter, obj)` with a unique increasing
   integer counter as the middle field so ties are broken before reaching `obj`.
3. **Forgetting `heapify` is O(n).** Building a heap from an existing list with
   `heapq.heapify(lst)` is O(n); doing n separate `heappush` calls is O(n log n).
   Use `heapify` when you already have all the data up front.
4. **For K largest, use a MIN-heap (not a max-heap).** It feels backwards, but
   the min-heap's root is the easiest survivor to evict, which is exactly what
   you want to cap the heap at size k. Using a max-heap of size k would evict the
   wrong end.
"""),

    # ================================================================== #
    # Q1 — Kth Largest Element in an Array (easy)
    # ================================================================== #
    md(r"""### Question: Kth Largest Element in an Array  *(easy)*

Given an integer array `nums` and an integer `k`, return the **k-th largest
element** in the array. Note that it is the k-th largest in *sorted order*, not
the k-th distinct element.

**Example**

```
Input:  nums = [3, 2, 1, 5, 6, 4], k = 2
Output: 5          # sorted descending: [6, 5, 4, 3, 2, 1]; the 2nd is 5
```

**Constraints**

- `1 <= k <= len(nums)`
- `-10^4 <= nums[i] <= 10^4`
- Aim for O(n log k) time and O(k) space.
"""),

    code(r'''def find_kth_largest(nums, k):
    """Return the k-th largest element of nums.

    1 <= k <= len(nums).
    """
    # Your code here
    return None
''',),

    code(r'''def find_kth_largest(nums, k):
    """Return the k-th largest element of nums.

    Strategy: keep a MIN-heap of size k holding the k largest elements seen
    so far. Once we have processed everything, the SMALLEST of those k
    largest — i.e. heap[0] — IS the k-th largest overall.

    Sorting alternative: `sorted(nums)[-k]` is simple and O(n log n). The heap
    is better when k is small and/or the data ARRIVES AS A STREAM: we never
    need all n elements in memory at once, only k, and each new element costs
    just O(log k).

    Time:  O(n log k)
    Space: O(k)
    """
    heap = []  # MIN-heap of the k largest values seen so far
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)      # drop the smallest -> keep only top k
    return heap[0]                   # smallest of the top k == k-th largest
''',),

    code(r'''# TESTS — Q1
assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
# edge: k == 1 -> the single largest
assert find_kth_largest([7, 7, 7], 1) == 7
assert find_kth_largest([3, 2, 1, 5, 6, 4], 1) == 6
# edge: k == len(nums) -> the smallest element
assert find_kth_largest([3, 2, 1, 5, 6, 4], 6) == 1
# edge: duplicates (k-th largest is by position, not distinct value)
assert find_kth_largest([2, 2, 2, 2], 2) == 2
# edge: single element
assert find_kth_largest([42], 1) == 42
# edge: negatives
assert find_kth_largest([-1, -5, -3], 2) == -3
print("✅ Kth Largest Element in an Array passed")
''',),

    # ================================================================== #
    # Q2 — K Closest Points to Origin (medium)
    # ================================================================== #
    md(r"""### Question: K Closest Points to Origin  *(medium)*

Given an array of `points` where `points[i] = [x, y]` and an integer `k`, return
the `k` points **closest to the origin** `(0, 0)`. The distance is the usual
Euclidean distance `sqrt(x*x + y*y)`, but since we only compare distances you can
skip the square root and compare `x*x + y*y`. The order of the returned points
does not matter.

**Example**

```
Input:  points = [[1, 3], [-2, 2]], k = 1
Output: [[-2, 2]]      # dist^2: [1,3]->10, [-2,2]->8; the closer is [-2,2]
```

**Constraints**

- `1 <= k <= len(points)`
- `-10^4 <= x, y <= 10^4`
- Aim for O(n log k) time and O(k) space.
"""),

    code(r'''def k_closest(points, k):
    """Return the k points closest to the origin (any order).

    points: list of [x, y]; 1 <= k <= len(points).
    """
    # Your code here
    return []
''',),

    code(r'''def k_closest(points, k):
    """Return the k points closest to the origin (any order).

    Strategy: we want the k SMALLEST distances, so we keep a MAX-heap of size k.
    Python only has a min-heap, so we store (-dist2, x, y): negating the
    distance turns the min-heap into a max-heap, putting the FARTHEST of the
    current k survivors on top — ready to be evicted when a closer point shows
    up. The -dist2 key also breaks ties before Python ever compares x, y.

    Sorting alternative: `sorted(points, key=dist2)[:k]` is O(n log n). The heap
    is better for STREAMING — points arriving one at a time — and when k << n,
    because we hold only k points (O(k) space) and pay O(log k) per arrival.

    Time:  O(n log k)
    Space: O(k)
    """
    heap = []  # MAX-heap (via negated distance) of the k closest so far
    for x, y in points:
        dist2 = x * x + y * y          # squared distance; no sqrt needed
        heapq.heappush(heap, (-dist2, x, y))
        if len(heap) > k:
            heapq.heappop(heap)        # evict the FARTHEST survivor
    return [[x, y] for (_, x, y) in heap]
''',),

    code(r'''# TESTS — Q2
def _dist2(p):
    return p[0] * p[0] + p[1] * p[1]

def _as_set(pts):
    return {tuple(p) for p in pts}

res = k_closest([[1, 3], [-2, 2]], 1)
assert _as_set(res) == {(-2, 2)}

# k == len -> all points returned
res = k_closest([[3, 3], [5, -1], [-2, 4]], 3)
assert _as_set(res) == {(3, 3), (5, -1), (-2, 4)}

# k == 1 on a larger set
res = k_closest([[3, 3], [5, -1], [-2, 4]], 1)
assert _as_set(res) == {(3, 3)}              # dist^2 = 18, the smallest

# the two closest of three
res = k_closest([[3, 3], [5, -1], [-2, 4]], 2)
assert _as_set(res) == {(3, 3), (-2, 4)}     # dist^2: 18, 26, 20 -> 18 and 20

# duplicates / ties: both equally distant points are valid; check distances
res = k_closest([[1, 0], [0, 1], [2, 2]], 2)
assert len(res) == 2
for p in res:
    assert _dist2(p) == 1                    # both [1,0] and [0,1] have dist^2 = 1

# origin point included
res = k_closest([[0, 0], [1, 1]], 1)
assert _as_set(res) == {(0, 0)}
print("✅ K Closest Points to Origin passed")
''',),

    # ================================================================== #
    # Q3 — Find Median from Data Stream (harder)
    # ================================================================== #
    md(r"""### Question: Find Median from Data Stream  *(harder)*

Design a data structure that supports adding numbers from a **stream** and
querying the **median** of all numbers added so far, at any time.

- The **median** is the middle value of an ordered list. If the count is odd it
  is the middle element; if even it is the average of the two middle elements.

Implement the class `MedianFinder`:

- `addNum(x)` — add integer `x` to the stream.
- `findMedian()` — return the median of all elements so far (a float).

**Example**

```
mf = MedianFinder()
mf.addNum(1)              # stream: [1]
mf.findMedian()  -> 1.0
mf.addNum(2)              # stream: [1, 2]
mf.findMedian()  -> 1.5   # (1 + 2) / 2
mf.addNum(3)              # stream: [1, 2, 3]
mf.findMedian()  -> 2.0
```

**Constraints**

- `-10^5 <= x <= 10^5`
- `findMedian()` is only called after at least one `addNum`.
- `addNum` should be O(log n); `findMedian` should be O(1).
"""),

    code(r'''class MedianFinder:
    """Median of a streaming sequence of numbers."""

    def __init__(self):
        # Your code here
        pass

    def addNum(self, x):
        # Your code here
        pass

    def findMedian(self):
        # Your code here
        return 0.0
''',),

    code(r'''class MedianFinder:
    """Median of a streaming sequence, using TWO heaps.

    Idea: split the numbers into a lower half and an upper half.
      - `lo` is a MAX-heap holding the smaller half (so its largest is on top).
        Python has no max-heap, so we store NEGATED values in `lo`.
      - `hi` is a MIN-heap holding the larger half (its smallest on top).

    Invariants kept after every addNum:
      1. every value in `lo` <= every value in `hi`
      2. len(lo) == len(hi)  OR  len(lo) == len(hi) + 1
         (lo holds the extra element when the count is odd)

    Then the median is either the top of `lo` (odd count) or the average of the
    two heap tops (even count) — all read in O(1).

    Sorting alternative: keep a sorted list and binary-search insert each number.
    That insertion is O(n) per add (shifting elements), so a long stream is
    O(n^2) overall. The two-heap approach is O(log n) per add and O(1) per query,
    which is exactly what a STREAM needs — we never re-sort.
    """

    def __init__(self):
        self.lo = []  # MAX-heap (store negatives) of the smaller half
        self.hi = []  # MIN-heap of the larger half

    def addNum(self, x):
        # Step 1: tentatively push to lo (max-heap), then move its top to hi.
        # This guarantees every lo value <= every hi value.
        heapq.heappush(self.lo, -x)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        # Step 2: rebalance sizes so lo is the same size or one larger than hi.
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def findMedian(self):
        if len(self.lo) > len(self.hi):
            return float(-self.lo[0])              # odd count: lo holds the middle
        return (-self.lo[0] + self.hi[0]) / 2.0    # even count: average of tops
''',),

    code(r'''# TESTS — Q3
mf = MedianFinder()
mf.addNum(1)
assert mf.findMedian() == 1.0          # [1] -> 1.0 (single element)
mf.addNum(2)
assert mf.findMedian() == 1.5          # [1,2] even -> 1.5
mf.addNum(3)
assert mf.findMedian() == 2.0          # [1,2,3] odd -> 2.0
mf.addNum(4)
assert mf.findMedian() == 2.5          # [1,2,3,4] even -> 2.5

# out-of-order stream
mf2 = MedianFinder()
for v in [5, 15, 1, 3]:
    mf2.addNum(v)
# sorted so far: [1, 3, 5, 15] -> (3 + 5) / 2 = 4.0
assert mf2.findMedian() == 4.0
mf2.addNum(4)
# sorted: [1, 3, 4, 5, 15] odd -> 4.0
assert mf2.findMedian() == 4.0

# duplicates
mf3 = MedianFinder()
for v in [2, 2, 2, 2]:
    mf3.addNum(v)
assert mf3.findMedian() == 2.0

# negatives and a single element edge
mf4 = MedianFinder()
mf4.addNum(-5)
assert mf4.findMedian() == -5.0
mf4.addNum(5)
assert mf4.findMedian() == 0.0         # (-5 + 5) / 2
print("✅ Find Median from Data Stream passed")
''',),
]
