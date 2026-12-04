# n_queens

## Improvement room

Optional cleanups. The code already works; revisit these later.

### board.py
- `is_safe`: the two downward diagonal walkers (r3/c3, r4/c4) never find a queen when the solver fills rows top-down, because rows below `row` are still empty. Keep them to support any placement order, or drop them for speed.
- `is_safe`: the column loop checks all `n` rows; with top-down filling only rows `0..row-1` can hold a queen.
- `is_safe`: the guard at the start (row already occupied → `False`) may never trigger if the solver always removes before retrying. Decide whether to keep it.
- `remove`: the `if` is unnecessary; setting `-1` on an empty row is harmless.
- Style: two blank lines between `is_safe` and `__str__`; PEP 8 uses one between methods.
