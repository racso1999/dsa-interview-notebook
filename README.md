# DSA Interview Notebook

A hands-on Jupyter notebook that teaches the **11 data structures & algorithms that show up most often in coding interviews** — built to *learn the ideas*, not to rehearse interview theatrics.

Pure Python 3, **standard library only** — no installs. Open [`dsa_interview_prep.ipynb`](dsa_interview_prep.ipynb) and run top to bottom.

## What's inside

Each of the 11 topics follows the same rhythm:

1. **Intuition** — the mental model and *when* to reach for it
2. **Reference implementation** — minimal, heavily commented
3. **Dry-run trace** — the mechanism printed step by step so you can *see* it
4. **Complexity & pitfalls** — Big-O and the bugs that bite
5. **3 practice questions** — a stub to attempt, a worked solution (naive → efficient), and edge-case tests that print ✅

## Topics

| # | Topic | Questions |
|---|-------|-----------|
| 1 | Arrays & Hashing | Two Sum · Group Anagrams · Longest Consecutive Sequence |
| 2 | Two Pointers | Valid Palindrome · Two Sum II · 3Sum |
| 3 | Sliding Window | Best Time to Buy/Sell · Longest Substring · Min Window |
| 4 | Binary Search | Search Insert · Rotated Array · Koko Eating Bananas |
| 5 | Stacks & Queues | Valid Parentheses · Min Stack · Daily Temperatures |
| 6 | Linked Lists | Reverse · Cycle Detection · Reorder List |
| 7 | Trees & BSTs | Max Depth · Validate BST · Level Order Traversal |
| 8 | Heaps / Priority Queues | Kth Largest · K Closest Points · Median from Stream |
| 9 | Graphs | Number of Islands · Course Schedule · Union-Find Components |
| 10 | Dynamic Programming | Climbing Stairs · Coin Change · Longest Increasing Subsequence |
| 11 | Backtracking | Subsets · Permutations · Combination Sum |

## How to study

Read the intuition, attempt each stub **before** opening the solution, then run the tests. Re-derive each reference implementation from a blank cell until it feels automatic.

## Running

```bash
pip install jupyter   # only if you don't already have it
jupyter notebook dsa_interview_prep.ipynb
```

Or open it directly in VS Code / JupyterLab. The notebook ships with all outputs (traces + ✅ test results) already embedded, so you can read it without executing.

## Regenerating the notebook

The notebook is generated from modular source in [`build/`](build/) — one `topic_NN.py` per topic plus the assembler. To rebuild after editing a topic:

```bash
cd build
python3 verify_topic.py topic_01   # run a single topic's cells & assert tests pass
python3 assemble.py                # stitch intro + 11 topics + outro into the .ipynb
```

`assemble.py` executes every code cell during the build and embeds the captured output, so the committed notebook always reflects passing tests.
