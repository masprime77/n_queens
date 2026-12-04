# NQueensSolver: finds every solution with backtracking.

from board import Board


class NQueensSolver:
    def __init__(self, n: int) -> None:
        board = []
        for _ in range(n):
            board.append([0] * n)

    def solve(self) -> list[list[int]]:
        # start backtracking from row 0 and return all solutions
        pass

    def _backtrack(self, row: int) -> None:
        # try every column in this row, recurse when it's safe, then undo the move
        pass
