"""Verify a topic module: execute its code cells in order, asserts must pass.

Usage: python3 verify_topic.py topic_01
Exit 0 = all code cells ran clean; non-zero = failure (prints traceback).
"""
import importlib
import sys
import traceback


def main():
    modname = sys.argv[1]
    mod = importlib.import_module(modname)
    cells = mod.CELLS
    ns = {}
    code_count = 0
    for i, cell in enumerate(cells):
        if cell["cell_type"] != "code":
            continue
        code_count += 1
        src = cell["source"]
        try:
            exec(compile(src, f"{modname}[cell {i}]", "exec"), ns)
        except Exception:
            print(f"FAIL: {modname} cell index {i} (code cell #{code_count}) raised:")
            traceback.print_exc()
            sys.exit(1)
    print(f"PASS: {modname} — {code_count} code cells executed clean, "
          f"{len(cells)} cells total")


if __name__ == "__main__":
    main()
