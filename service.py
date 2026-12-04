# NQueensService: bridge between the solver and the web layer: validation, caching and JSON-ready results.

from functools import cache

from fast_solver import BitmaskSolver


class NQueensService:
    def __init__(self, max_size: int = 15) -> None:
        # largest N the web version accepts
        self.max_size = max_size

    def solve(self, size: int, index: int = 0) -> dict:
        # check the input and return the count plus one solution (0-based index), ready for JSON
        if not 1 <= size <= self.max_size:
            raise ValueError(f"size must be between 1 and {self.max_size}")
        packed = self._solutions(size)
        count = len(packed) // size
        if count and not 0 <= index < count:
            raise ValueError(f"index must be between 0 and {count - 1}")
        solution = list(packed[index * size:(index + 1) * size]) if count else None
        return {"size": size, "count": count, "index": index, "solution": solution}

    @staticmethod
    @cache
    def _solutions(size: int) -> bytes:
        # every solution for this size, computed once and kept in memory (N=15 is about 34 MB)
        return BitmaskSolver(size).solve()
