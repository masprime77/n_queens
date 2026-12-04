# BitmaskSolver: the same backtracking as NQueensSolver, but columns and diagonals are bitmasks
# and each first-row column is searched in its own process, so N up to 15 takes seconds.

from concurrent.futures import ProcessPoolExecutor
from itertools import repeat


def _solve_from(n: int, first_col: int) -> bytes:
    # every solution with row 0's queen at first_col, in order, packed as n bytes each
    full = (1 << n) - 1
    queens = bytearray(n)
    found = bytearray()

    def place(row: int, cols: int, diag: int, anti: int) -> None:
        free = full & ~(cols | diag | anti)
        while free:
            bit = free & -free
            free ^= bit
            queens[row] = bit.bit_length() - 1
            if row == n - 1:
                found.extend(queens)
            else:
                place(row + 1, cols | bit, ((diag | bit) << 1) & full, (anti | bit) >> 1)

    queens[0] = first_col
    if n == 1:
        return bytes(queens)
    bit = 1 << first_col
    place(1, bit, (bit << 1) & full, bit >> 1)
    return bytes(found)


class BitmaskSolver:
    def __init__(self, n: int, parallel_from: int = 12) -> None:
        # board size, and the N from which the search is split across processes
        self.n = n
        self.parallel_from = parallel_from

    def solve(self) -> bytes:
        # all solutions in the same order as NQueensSolver, packed: solution i is bytes i*n to (i+1)*n
        columns = range(self.n)
        if self.n < self.parallel_from:
            return b"".join(_solve_from(self.n, col) for col in columns)
        with ProcessPoolExecutor() as pool:
            return b"".join(pool.map(_solve_from, repeat(self.n), columns))
