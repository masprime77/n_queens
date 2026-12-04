# Entry point: read N, run the solver, print the results.

import sys

from board import Board
from solver import NQueensSolver


def main() -> None:
    # read N from the command line (default 8), solve, print the count and the boards
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    solver = NQueensSolver(n)
    solutions = solver.solve()
    print(f"Found {len(solutions)} solutions for {n}-Queens.")
    if solutions:
        board = Board(n)
        board.queens = solutions[0]
        print(f"This is the first solution:\n{board}")


if __name__ == "__main__":
    main()
