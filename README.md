# N-Queens

Object-oriented N-Queens solver in Python using backtracking.

## Run

```bash
python3 main.py --size 8 --solution 1
```

## Web version

```bash
pip install -r requirements.txt
python3 app.py
```

Then open http://localhost:8000. The web version handles N up to 15 with a faster bitmask solver
(`fast_solver.py`) that returns the same solutions, in the same order, as `solver.py`.
