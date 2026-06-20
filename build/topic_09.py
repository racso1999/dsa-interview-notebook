from nbhelp import md, code

CELLS = [
    # ------------------------------------------------------------------ #
    # 1. Intro + Intuition
    # ------------------------------------------------------------------ #
    md(r"""## 9. Graphs

### Intuition

A **graph** is just a set of **nodes** (also called *vertices*) connected by
**edges**. It is the most general data structure you will meet: trees, grids,
linked lists, and dependency charts are all special cases of a graph.

> Mental model: imagine cities (nodes) joined by roads (edges). To explore the
> map you start in one city and keep walking down roads you have not used yet,
> being careful never to re-enter a city you have already stamped your passport
> in.

**Representation — the adjacency list.** The standard, memory-light way to store
a graph in Python is a `dict` mapping each node to the list (or set) of its
neighbours:

```python
graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['D'],
    'D': [],
}
```

**The two fundamental traversals:**

- **DFS (Depth-First Search)** dives as *deep* as possible down one path before
  backing up. Implement it with **recursion** or an explicit **stack** (LIFO).
  Great for "is there a path?", cycle detection, flood fill, and topological
  sort.
- **BFS (Breadth-First Search)** explores in expanding *rings* — all neighbours
  at distance 1, then distance 2, and so on. Implement it with a **queue**
  (FIFO, use `collections.deque`). Because it visits nodes in order of distance,
  BFS gives the **shortest path in an *unweighted* graph** for free.

**Two more graph staples:**

- **Topological sort** linearly orders the nodes of a **DAG** (directed acyclic
  graph) so every edge points "forward". It answers "in what order can I do
  these tasks given their dependencies?" — and if no valid order exists, the
  graph has a **cycle**.
- **Union-Find (Disjoint Set Union)** efficiently tracks **connected
  components**: it answers "are these two nodes in the same group?" and merges
  groups in nearly O(1) amortised time.

**When to use / recognition tell:**

> *grids, dependencies, connectivity, or shortest unweighted path → graph
> traversal.*

If a problem talks about cells touching cells, tasks needing other tasks first,
"how many groups", or "fewest steps from A to B" with equal-cost moves, reach
for a graph + DFS/BFS/union-find.

**Tiny worked example.** With the graph above, a DFS from `'A'` visits
`A → B → D → C` (dive to B, then D, dead-end, back up, then C which also reaches
the already-seen D). A BFS from `'A'` visits `A → B → C → D` (ring by ring).
Both touch every node exactly once.
"""),

    # ------------------------------------------------------------------ #
    # 2. Reference implementation
    # ------------------------------------------------------------------ #
    code(r'''def dfs_order(graph, start):
    """Return the order in which nodes are first visited by an iterative DFS.

    `graph` is an adjacency list: a dict mapping node -> list of neighbours.
    We use an explicit stack (LIFO) instead of recursion so the logic is
    visible and so we never hit Python's recursion limit on deep graphs.
    """
    visited = set()      # nodes we have already recorded — prevents re-visits
    order = []           # the visitation order we will return
    stack = [start]      # frontier of nodes to process; LIFO -> depth-first

    while stack:
        node = stack.pop()          # take the most-recently-added node (LIFO)

        if node in visited:
            # Could have been queued more than once before being popped.
            continue

        visited.add(node)           # stamp the passport
        order.append(node)          # record the visit

        # Push neighbours to explore next. We reverse so that the FIRST
        # neighbour in the adjacency list is popped (visited) first, giving a
        # natural left-to-right depth-first order.
        for neighbour in reversed(graph.get(node, [])):
            if neighbour not in visited:
                stack.append(neighbour)

    return order
'''),

    # ------------------------------------------------------------------ #
    # 3. Dry-run trace
    # ------------------------------------------------------------------ #
    code(r'''# DRY RUN: watch the visited set and the stack evolve step by step.
demo_graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['D'],
    'D': [],
}

# We re-implement dfs_order inline with prints so we can see each step.
visited = set()
order = []
stack = ['A']
step = 0
print(f"start: stack={stack}  visited={sorted(visited)}")
while stack:
    node = stack.pop()
    if node in visited:
        print(f"step {step}: popped {node!r} -> already visited, skip "
              f"| stack={stack}  visited={sorted(visited)}")
        step += 1
        continue
    visited.add(node)
    order.append(node)
    for neighbour in reversed(demo_graph.get(node, [])):
        if neighbour not in visited:
            stack.append(neighbour)
    print(f"step {step}: visit {node!r}  -> "
          f"frontier(stack)={stack}  visited={sorted(visited)}")
    step += 1

print("DFS order:", order)
print("matches dfs_order():", order == dfs_order(demo_graph, 'A'))
'''),

    # ------------------------------------------------------------------ #
    # 4. Complexity & pitfalls
    # ------------------------------------------------------------------ #
    md(r"""### Complexity & pitfalls

Let **V** = number of vertices (nodes) and **E** = number of edges.

| Operation                         | Time      | Space  |
|-----------------------------------|-----------|--------|
| DFS traversal (adjacency list)    | O(V + E)  | O(V)   |
| BFS traversal (adjacency list)    | O(V + E)  | O(V)   |
| Topological sort                  | O(V + E)  | O(V)   |
| Union-Find (per op, amortised)    | ~O(α(V))  | O(V)   |
| Grid flood fill (R×C grid)        | O(R·C)    | O(R·C) |

Every node and every edge is touched a constant number of times, so traversals
are **linear in the size of the graph** — O(V + E). (α is the inverse-Ackermann
function, effectively a small constant.)

**Pitfalls:**

1. **Forgetting the `visited` set.** Without it you re-process nodes and, on any
   graph with a cycle, loop forever. Mark a node visited *as soon as* you reach
   it, not later.
2. **Recursion depth on large graphs.** A recursive DFS on a long chain of
   thousands of nodes blows Python's default recursion limit
   (`RecursionError`). Prefer an explicit stack for big inputs.
3. **Directed vs undirected edges.** For an *undirected* graph you must add each
   edge in *both* directions (`u→v` and `v→u`) when building the adjacency list.
   Forgetting this silently disconnects the graph.
4. **Adding a node to the frontier twice.** With BFS/DFS a node can be pushed by
   several neighbours before it is popped. Always re-check `visited` when you pop
   (or guard before pushing) so you process each node once.
"""),

    # ================================================================== #
    # Q1: Number of Islands
    # ================================================================== #
    md(r"""### Question: Number of Islands  *(medium)*

Given a 2D `grid` of characters where `'1'` is land and `'0'` is water, count the
number of **islands**. An island is a group of `'1'` cells connected
horizontally or vertically (not diagonally). Cells outside the grid are water.

**Example**

```
grid = [
    ['1','1','0','0','0'],
    ['1','1','0','0','0'],
    ['0','0','1','0','0'],
    ['0','0','0','1','1'],
]
num_islands(grid)  ->  3
```

**Constraints**

- `0 <= rows, cols`  (the grid may be empty).
- Each cell is the character `'1'` or `'0'`.
- Connectivity is 4-directional (up/down/left/right).
"""),

    code(r'''def num_islands(grid):
    """Count connected groups of '1' in a 2D grid (4-directional).

    Return an int. Do not corrupt the caller's grid permanently.
    """
    # Your code here
    return 0
'''),

    code(r'''def num_islands(grid):
    """Count connected groups of '1' via flood-fill DFS.

    Strategy: scan every cell. When we hit an unseen '1', it is a brand-new
    island, so bump the count and flood-fill (sink) the whole island so its
    cells are not counted again.

    We track sunk cells in a `seen` set instead of overwriting the grid, so the
    caller's grid is left untouched.
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    seen = set()          # (r, c) cells already flooded — keeps grid intact
    count = 0

    def flood(sr, sc):
        # Iterative DFS from (sr, sc): sink every '1' reachable from here.
        stack = [(sr, sc)]
        while stack:
            r, c = stack.pop()
            # Bounds check, water check, and already-seen check.
            if r < 0 or r >= rows or c < 0 or c >= cols:
                continue
            if grid[r][c] != '1' or (r, c) in seen:
                continue
            seen.add((r, c))
            # Push the 4 orthogonal neighbours.
            stack.append((r + 1, c))
            stack.append((r - 1, c))
            stack.append((r, c + 1))
            stack.append((r, c - 1))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in seen:
                count += 1        # found a new island
                flood(r, c)       # absorb the rest of it
    return count
'''),

    code(r'''# TESTS: Number of Islands
g1 = [
    ['1', '1', '0', '0', '0'],
    ['1', '1', '0', '0', '0'],
    ['0', '0', '1', '0', '0'],
    ['0', '0', '0', '1', '1'],
]
assert num_islands(g1) == 3
# Caller's grid must be left untouched (non-destructive).
assert g1[0][0] == '1' and g1[2][2] == '1'

# One big island filling the grid.
assert num_islands([['1', '1'], ['1', '1']]) == 1

# All water -> zero islands.
assert num_islands([['0', '0'], ['0', '0']]) == 0

# Single land cell -> one island.
assert num_islands([['1']]) == 1
# Single water cell -> zero.
assert num_islands([['0']]) == 0

# Empty grid edge cases.
assert num_islands([]) == 0
assert num_islands([[]]) == 0

# Diagonals do NOT connect -> two separate islands.
assert num_islands([['1', '0'], ['0', '1']]) == 2

print("✅ Number of Islands passed")
'''),

    # ================================================================== #
    # Q2: Course Schedule
    # ================================================================== #
    md(r"""### Question: Course Schedule  *(medium)*

There are `num_courses` courses labelled `0` to `num_courses - 1`. Some courses
have prerequisites given as pairs `[a, b]`, meaning **you must take `b` before
`a`** (edge `b -> a`). Return `True` if it is possible to finish all courses,
otherwise `False`.

You can finish all courses **iff the dependency graph has no cycle** (it is a
DAG).

**Example**

```
can_finish(2, [[1, 0]])           ->  True   (take 0, then 1)
can_finish(2, [[1, 0], [0, 1]])   ->  False  (0 and 1 depend on each other)
```

**Constraints**

- `1 <= num_courses`.
- `prerequisites[i] = [a, b]` with `0 <= a, b < num_courses`.
- There may be 0 prerequisites.
"""),

    code(r'''def can_finish(num_courses, prerequisites):
    """Return True iff all courses can be finished (dependency graph is a DAG).

    Return a bool.
    """
    # Your code here
    return True
'''),

    code(r'''def can_finish(num_courses, prerequisites):
    """Detect a cycle via DFS three-colouring (topological feasibility).

    Build adjacency list b -> a for each prereq [a, b] ("b unlocks a").
    Then DFS, colouring each node:
        0 = white  (unvisited)
        1 = grey   (on the current recursion path — being explored)
        2 = black  (fully explored, safe)
    If we ever reach a GREY node we have looped back onto our own path,
    which means a cycle exists -> cannot finish.
    """
    # Build the adjacency list.
    adj = {c: [] for c in range(num_courses)}
    for a, b in prerequisites:
        adj[b].append(a)         # must do b before a => edge b -> a

    color = [0] * num_courses    # all white to start

    def has_cycle(node):
        color[node] = 1          # mark grey: now on the active path
        for nxt in adj[node]:
            if color[nxt] == 1:
                return True      # back-edge to a grey node => cycle
            if color[nxt] == 0 and has_cycle(nxt):
                return True      # cycle found deeper down
        color[node] = 2          # done: mark black (safe)
        return False

    for c in range(num_courses):
        if color[c] == 0:        # only launch DFS from untouched nodes
            if has_cycle(c):
                return False
    return True
'''),

    code(r'''# TESTS: Course Schedule
# Simple linear dependency: 0 then 1.
assert can_finish(2, [[1, 0]]) is True

# Mutual dependency -> cycle -> cannot finish.
assert can_finish(2, [[1, 0], [0, 1]]) is False

# No prerequisites at all -> always finishable.
assert can_finish(3, []) is True

# Single course, no prereqs.
assert can_finish(1, []) is True

# A valid longer DAG: 0->1->2->3.
assert can_finish(4, [[1, 0], [2, 1], [3, 2]]) is True

# A 3-node cycle 0->1->2->0.
assert can_finish(3, [[1, 0], [2, 1], [0, 2]]) is False

# Self-loop is a cycle.
assert can_finish(2, [[0, 0]]) is False

# Disconnected: one valid chain plus an isolated course.
assert can_finish(4, [[1, 0]]) is True

print("✅ Course Schedule passed")
'''),

    # ================================================================== #
    # Q3: Number of Connected Components in an Undirected Graph
    # ================================================================== #
    md(r"""### Question: Number of Connected Components in an Undirected Graph  *(harder)*

You have `n` nodes labelled `0` to `n - 1` and a list of undirected `edges`,
where `edges[i] = [u, v]` connects nodes `u` and `v`. Return the number of
**connected components** in the graph.

Solve it with **Union-Find (Disjoint Set Union)**: start with `n` separate
components and `union` the two endpoints of every edge, decrementing the count
each time two *different* components merge.

**Example**

```
count_components(5, [[0, 1], [1, 2], [3, 4]])  ->  2
# component {0,1,2} and component {3,4}
```

**Constraints**

- `1 <= n`.
- `0 <= u, v < n`, `u != v` (no self-loops in the input).
- Edges are undirected; duplicates may appear.
"""),

    code(r'''def count_components(n, edges):
    """Return the number of connected components using union-find.

    Return an int.
    """
    # Your code here
    return n
'''),

    code(r'''def count_components(n, edges):
    """Count connected components with union-find (path compression + by rank).

    Each node starts as its own component (count = n). For every edge we union
    the endpoints; whenever a union actually merges two distinct components we
    drop the count by one.
    """
    parent = list(range(n))      # parent[i] = i means i is its own root
    rank = [0] * n               # tree height heuristic for balanced unions
    count = n                    # n disjoint singletons to begin with

    def find(x):
        # Find the representative root of x, compressing the path on the way
        # up so future lookups are nearly O(1).
        root = x
        while parent[root] != root:
            root = parent[root]
        # Second pass: point every node on the path straight at the root.
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    def union(a, b):
        nonlocal count
        ra, rb = find(a), find(b)
        if ra == rb:
            return                # already in the same component: no merge
        # Union by rank: hang the shorter tree under the taller one.
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1
        count -= 1                # two components became one

    for u, v in edges:
        union(u, v)
    return count
'''),

    code(r'''# TESTS: Number of Connected Components
# Two components: {0,1,2} and {3,4}.
assert count_components(5, [[0, 1], [1, 2], [3, 4]]) == 2

# One edge chain connects everything into a single component.
assert count_components(5, [[0, 1], [1, 2], [2, 3], [3, 4]]) == 1

# No edges -> every node is its own component.
assert count_components(4, []) == 4

# Single node, no edges.
assert count_components(1, []) == 1

# Fully disconnected (n nodes, zero edges) edge case.
assert count_components(3, []) == 3

# Duplicate edges must not over-count merges.
assert count_components(3, [[0, 1], [0, 1], [1, 0]]) == 2

# A cycle is still one component (extra edge does not change count).
assert count_components(3, [[0, 1], [1, 2], [2, 0]]) == 1

# Everything connected through a hub.
assert count_components(4, [[0, 1], [0, 2], [0, 3]]) == 1

print("✅ Number of Connected Components passed")
'''),
]
