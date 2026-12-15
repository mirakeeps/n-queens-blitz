#!/usr/bin/env python3
"""N-Queens Blitz: count all solutions, as fast as possible.

Entry point shipped in the bounty repository as main.py at the root.

Contracts (make.fun bounty "N-Queens Blitz: Count All Solutions"):
  * Primary (the bounty's stated contract): read one integer N per line
    from standard input; for each N, print the total number of distinct
    ways to place N non-attacking queens on an N x N board, one count
    per line.
  * File mode (same shape as the program/v1 harness's Sokoban
    contract): if a directory of case files exists (default /input,
    override with NQUEENS_INPUT_DIR), each <id>.in file holds one
    integer N per line and the counts are written to
    <output dir>/<id>.out (default /output, override with
    NQUEENS_OUTPUT_DIR), one count per line. File mode is used only
    when case files are actually present; otherwise stdin is read, so
    the stated contract is unchanged.

Algorithm (first principles):
  * Every solution has exactly one queen per row and per column, and the
    only other conflicts are the two diagonal families. Three bitmasks
    (columns, down-diagonals, up-diagonals) therefore describe a partial
    placement completely, and the legal squares of the next row are one
    AND/NOT away: bit-parallel conflict testing.
  * Counting is exhaustive; the only exactness-preserving speedup beyond
    bit parallelism is the board's mirror symmetry. Fix the first-row
    queen to the left half of the board and double those counts; for odd
    N the center column is counted once, undoubled. This halves the
    search while keeping every count exact.
  * Repeated N values in one input are answered from a cache.
"""

import os
import sys

_cache = {0: 1, 1: 1, 2: 0, 3: 0}


def _count_from(full, cols, ld, rd):
    """Count completions given occupied columns and the two diagonal
    attack masks, already shifted to the current row."""
    if cols == full:
        return 1
    total = 0
    avail = full & ~(cols | ld | rd)
    while avail:
        bit = avail & -avail
        avail ^= bit
        total += _count_from(full, cols | bit,
                             ((ld | bit) << 1) & full, (rd | bit) >> 1)
    return total


def count_solutions(n):
    if n in _cache:
        return _cache[n]
    if n < 0:
        return 0
    full = (1 << n) - 1
    total = 0
    half = n // 2
    for col in range(half):
        bit = 1 << col
        total += 2 * _count_from(full, bit, (bit << 1) & full, bit >> 1)
    if n % 2 == 1:
        bit = 1 << half
        total += _count_from(full, bit, (bit << 1) & full, bit >> 1)
    _cache[n] = total
    return total


def _counts_for_text(text):
    out = []
    for tok in text.split():
        try:
            n = int(tok)
        except ValueError:
            continue
        out.append(str(count_solutions(n)))
    return out


def _run_file_mode():
    in_dir = os.environ.get("NQUEENS_INPUT_DIR", "/input")
    out_dir = os.environ.get("NQUEENS_OUTPUT_DIR", "/output")
    if not os.path.isdir(in_dir):
        return False
    cases = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    if not cases:
        return False
    os.makedirs(out_dir, exist_ok=True)
    for name in cases:
        with open(os.path.join(in_dir, name), "r") as fh:
            counts = _counts_for_text(fh.read())
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as fh:
            fh.write("\n".join(counts))
            if counts:
                fh.write("\n")
    return True


def main():
    if _run_file_mode():
        return 0
    out = _counts_for_text(sys.stdin.read())
    sys.stdout.write("\n".join(out))
    if out:
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    sys.exit(main())
