"""Shared helpers for building notebook cells.

Each topic module defines CELLS = [ ... ] using md() and code().
"""


def md(source):
    return {"cell_type": "markdown", "source": source}


def code(source):
    return {"cell_type": "code", "source": source}
