"""Assemble the full DSA notebook from intro + topic modules + outro.

- Loads topic_01..topic_10 (each exposes CELLS).
- Prepends intro cells, appends an outro/study-plan cell.
- Executes every CODE cell in order in one shared namespace, capturing stdout,
  and attaches the captured text as a stream output + sets execution_count, so
  the delivered .ipynb already shows traces and the ✅ test lines.
- Writes dsa_interview_prep.ipynb (nbformat v4).
"""
import importlib
import io
import json
import contextlib

from nbhelp import md, code

# ---------------------------------------------------------------- intro cells
INTRO = [
    md(
        "# Data Structures & Algorithms — A Learning Notebook\n"
        "\n"
        "A hands-on tour of the **11 data structures and algorithms that show up "
        "most often in coding interviews** — built to *learn the ideas*, not to "
        "rehearse interview theatrics.\n"
        "\n"
        "Each topic follows the same rhythm:\n"
        "\n"
        "1. **Intuition** — the mental model and *when* to reach for it\n"
        "2. **Reference implementation** — minimal, heavily commented\n"
        "3. **Dry-run trace** — the mechanism printed step by step so you can *see* it\n"
        "4. **Complexity & pitfalls** — Big-O and the bugs that bite\n"
        "5. **3 practice questions** — a stub to attempt, a worked solution "
        "(naive → efficient), and edge-case tests that print ✅\n"
        "\n"
        "Pure Python 3, standard library only — just run the cells top to bottom.\n"
        "\n"
        "> **How to study:** read the intuition, try the stub yourself *before* "
        "opening the solution, then run the tests. Re-derive each reference "
        "implementation from a blank cell until it feels automatic."
    ),
    md(
        "## Big-O cheat sheet\n"
        "\n"
        "| Notation | Name | Feels like | Example |\n"
        "|---|---|---|---|\n"
        "| O(1) | constant | instant | hash-map lookup, array index |\n"
        "| O(log n) | logarithmic | halving | binary search, balanced-BST/heap op |\n"
        "| O(n) | linear | one pass | scan an array, BFS/DFS over a list |\n"
        "| O(n log n) | linearithmic | sort-ish | sorting, heap-based top-K |\n"
        "| O(n²) | quadratic | nested loops | naive pair check, bubble sort |\n"
        "| O(2ⁿ) | exponential | brute subsets | unmemoized recursion |\n"
        "\n"
        "Rule of thumb for interviews: **n ≤ ~10⁴ tolerates O(n²); n ≥ 10⁵ wants "
        "O(n log n) or better.** Most \"optimize this\" moments are really "
        "*\"replace an O(n²) scan with a hash map, two pointers, or a heap.\"*"
    ),
    md(
        "## Which tool for which job?\n"
        "\n"
        "| When you see… | Reach for… | Topic |\n"
        "|---|---|---|\n"
        "| \"have I seen this?\", \"count of\", \"find a pair\" | hash map / set | 1 |\n"
        "| sorted array, compare ends, find a pair/triplet | two pointers | 2 |\n"
        "| longest/shortest contiguous subarray or substring | sliding window | 3 |\n"
        "| sorted input, or \"smallest X that satisfies…\" | binary search | 4 |\n"
        "| matching/nesting, next-greater/warmer | stack / monotonic stack | 5 |\n"
        "| in-place pointer rewiring, cycle, nth-from-end | linked-list pointers | 6 |\n"
        "| hierarchy, depth/path/ancestor, level-by-level | tree DFS / BFS | 7 |\n"
        "| K largest/closest, merge K, running median | heap | 8 |\n"
        "| grids, dependencies, connectivity, shortest hop | graph traversal | 9 |\n"
        "| count ways / min-max cost with overlapping subproblems | dynamic programming | 10 |\n"
        "| generate ALL combinations/permutations/subsets, explore choices | backtracking | 11 |\n"
        "\n"
        "Memorize this table and half of interview problem-solving becomes "
        "*pattern lookup*."
    ),
]

# ---------------------------------------------------------------- outro cell
OUTRO = [
    md(
        "## Where to go next — a study path\n"
        "\n"
        "**Suggested order** (each builds on the last): Arrays & Hashing → Two "
        "Pointers → Sliding Window → Binary Search → Stacks & Queues → Linked "
        "Lists → Trees → Heaps → Graphs → Dynamic Programming → Backtracking.\n"
        "\n"
        "**A 4-week loop:** one or two topics per week — re-derive the reference "
        "implementation from scratch, then grind 5–10 fresh problems per topic on "
        "your platform of choice. Revisit older topics with spaced repetition.\n"
        "\n"
        "### Canonical problems to practice per topic\n"
        "\n"
        "| Topic | Go-to problems |\n"
        "|---|---|\n"
        "| Arrays & Hashing | Two Sum · Group Anagrams · Top K Frequent · Product Except Self |\n"
        "| Two Pointers | Valid Palindrome · 3Sum · Container With Most Water |\n"
        "| Sliding Window | Longest Substring Without Repeating · Min Window Substring · Longest Repeating Char Replacement |\n"
        "| Binary Search | Search Rotated Array · Koko Eating Bananas · Median of Two Sorted Arrays |\n"
        "| Stacks & Queues | Valid Parentheses · Min Stack · Daily Temperatures · Largest Rectangle in Histogram |\n"
        "| Linked Lists | Reverse List · Linked List Cycle · Merge Two Lists · Reorder List |\n"
        "| Trees & BSTs | Max Depth · Validate BST · Level Order · Lowest Common Ancestor |\n"
        "| Heaps | Kth Largest · K Closest Points · Merge K Lists · Find Median from Stream |\n"
        "| Graphs | Number of Islands · Course Schedule · Connected Components · Word Ladder |\n"
        "| Dynamic Programming | Climbing Stairs · Coin Change · Longest Increasing Subsequence · House Robber |\n"
        "| Backtracking | Subsets · Permutations · Combination Sum · N-Queens · Word Search |\n"
        "\n"
        "The patterns repeat far more than they vary. Master these eleven and most "
        "new problems become *\"oh, this is a sliding window with a twist.\"* 🎯"
    )
]


def build_cells():
    cells = list(INTRO)
    for i in range(1, 12):
        mod = importlib.import_module(f"topic_{i:02d}")
        cells.extend(mod.CELLS)
    cells.extend(OUTRO)
    return cells


def to_nb(cells):
    ns = {}
    nb_cells = []
    exec_counter = 0
    for cell in cells:
        if cell["cell_type"] == "markdown":
            nb_cells.append({
                "cell_type": "markdown",
                "metadata": {},
                "source": _splitlines(cell["source"]),
            })
        else:
            exec_counter += 1
            src = cell["source"]
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf):
                    exec(compile(src, f"cell{exec_counter}", "exec"), ns)
            except Exception as e:  # should never happen — topics are pre-verified
                raise RuntimeError(
                    f"code cell #{exec_counter} failed during assembly: {e}"
                ) from e
            out = buf.getvalue()
            outputs = []
            if out:
                outputs.append({
                    "output_type": "stream",
                    "name": "stdout",
                    "text": _splitlines(out),
                })
            nb_cells.append({
                "cell_type": "code",
                "execution_count": exec_counter,
                "metadata": {},
                "outputs": outputs,
                "source": _splitlines(src),
            })
    return nb_cells, exec_counter


def _splitlines(s):
    # nbformat stores source as a list of lines each ending in \n (except last).
    lines = s.splitlines(keepends=True)
    return lines if lines else [""]


def main():
    cells = build_cells()
    nb_cells, n_code = to_nb(cells)
    nb = {
        "cells": nb_cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "version": "3"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    with open("dsa_interview_prep.ipynb", "w") as f:
        json.dump(nb, f, indent=1)
    print(f"WROTE dsa_interview_prep.ipynb — {len(nb_cells)} cells "
          f"({n_code} code cells executed clean)")


if __name__ == "__main__":
    main()
