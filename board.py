# Board: holds the N×N state and checks whether a queen can be placed.


class Board:
    def __init__(self, n: int) -> None:
        # store n and a list where queens[row] = col (-1 if the row is empty)
        pass

    def place(self, row: int, col: int) -> None:
        # put a queen at (row, col)
        pass

    def remove(self, row: int) -> None:
        # remove the queen from this row
        pass

    def is_safe(self, row: int, col: int) -> bool:
        # check the column and both diagonals against the queens already placed
        pass

    def __str__(self) -> str:
        # return the board as text: "Q" for a queen, "." for an empty square
        pass
