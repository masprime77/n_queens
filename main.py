# Entry point: read N, run the solver, print the results.

import argparse

from board import Board
from solver import NQueensSolver


def main() -> None:
    # read N and which solution to show from flags, solve, print the count and that board
    parser = argparse.ArgumentParser(description="Solve the N-Queens problem.")
    parser.add_argument("-n", "--size", type=int, default=8, help="board size N (default: 8)")
    parser.add_argument("-s", "--solution", type=int, default=1, help="which solution to show (default: 1)")
    args = parser.parse_args()

    solver = NQueensSolver(args.size)
    solutions = solver.solve()
    print(f"Found {len(solutions)} solutions for {args.size}-Queens.")
    if 1 <= args.solution <= len(solutions):
        board = Board(args.size)
        board.queens = solutions[args.solution - 1]
        print(f"Solution {args.solution}:\n{board}")
    elif solutions:
        print(f"Pick a solution between 1 and {len(solutions)}.")


if __name__ == "__main__":
    main()
