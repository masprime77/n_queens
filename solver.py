# NQueensSolver: finds every solution with backtracking.

from board import Board


class NQueensSolver:
    def __init__(self, n: int) -> None:
        # store n and a list of solutions (each solution is a list of column indices)
        self.n = n
        self.board = Board(n)
        self.solutions = []

    def solve(self) -> list[list[int]]:
        # start backtracking from row 0 and return all solutions
        self._backtrack(0)
        return self.solutions

    def _backtrack(self, row: int) -> None:
        # try every column in this row, recurse when it's safe, then undo the move
        for col in range(self.n):
            if self.board.is_safe(row, col):
                self.board.place(row, col)
                if row == self.n - 1:
                    self.solutions.append(self.board.queens.copy())
                else:
                    self._backtrack(row + 1)
                self.board.remove(row)
