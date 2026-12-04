# Board: holds the N×N state and checks whether a queen can be placed.


class Board:
    def __init__(self, n: int) -> None:
        # store n and a list where queens[row] = col (-1 if the row is empty)
        self.n = n
        self.queens = [-1] * n

    def place(self, row: int, col: int) -> None:
        # put a queen at (row, col)
        self.queens[row] = col

    def remove(self, row: int) -> None:
        # remove the queen from this row
        if self.queens[row] != -1:
            self.queens[row] = -1

    def is_safe(self, row: int, col: int) -> bool:
        # check the column and both diagonals against the queens already placed
        if self.queens[row] != -1:
            return False
        for r in range(self.n):
            if self.queens[r] == col:
                return False

        (r1, c1), (r2, c2), (r3, c3), (r4, c4) = [(row, col)] * 4
        while r1 != 0 and c1 != 0:
            c1 -= 1
            r1 -= 1
            if self.queens[r1] == c1:
                return False
        while r2 != 0 and c2 != self.n - 1:
            c2 += 1
            r2 -= 1
            if self.queens[r2] == c2:
                return False
        while r3 != self.n - 1 and c3 != 0:
            c3 -= 1
            r3 += 1
            if self.queens[r3] == c3:
                return False
        while r4 != self.n - 1 and c4 != self.n - 1:
            c4 += 1
            r4 += 1
            if self.queens[r4] == c4:
                return False
        return True


    def __str__(self) -> str:
        # return the board as text: "Q" for a queen, "." for an empty square
        rows = []
        for r in range(self.n):
            row = []
            for c in range(self.n):
                if self.queens[r] == c:
                    row.append("Q")
                else:
                    row.append(".")
            rows.append(" ".join(row))
        return "\n".join(rows)
