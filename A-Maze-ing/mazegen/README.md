## mazegen — Reusable Maze Generator

### Installation

```bash
pip install mazegen-1.0.0.tar.gz
```

### Quick start

```python
from mazegen import MazeGenerator

gen = MazeGenerator(
    width=20,
    height=20,
    entry=(0, 0),
    exit=(19, 19),
    seed=42,
    perfect=False,
)

# Place the '42' pattern as unbreakable walls (optional)
gen.put_pattern_42()

# Generate the maze
gen.find_novisit(0, 0)

# Access the maze grid (list of list of int, each cell is a bitmask)
maze = gen.get_maze()

# Access the shortest path solution (list of list of bool)
solution = gen.find_shortest_path()
```

### Parameters

| Parameter | Type            | Description                                      |
|-----------|-----------------|--------------------------------------------------|
| `width`   | `int`           | Number of columns                                |
| `height`  | `int`           | Number of rows                                   |
| `entry`   | `tuple[int,int]`| Entry point as `(x, y)`                         |
| `exit`    | `tuple[int,int]`| Exit point as `(x, y)`                          |
| `seed`    | `int`           | Random seed for reproducibility                  |
| `perfect` | `bool`          | If `True`, generates a perfect maze (no loops)  |

### Maze structure

`get_maze()` returns a `list[list[int]]` where each cell is a 4-bit bitmask:

| Bit | Wall  | Value |
|-----|-------|-------|
| 0   | North | 0b0001 |
| 1   | East  | 0b0010 |
| 2   | South | 0b0100 |
| 3   | West  | 0b1000 |

A bit set to `1` means the wall is **closed**, `0` means **open**.

### Solution

`find_shortest_path()` returns a `list[list[bool]]` where `True` marks
each cell that is part of the shortest path from entry to exit.

### Build from source

```bash
pip install build
python -m build
#           dist/mazegen-1.0.0.tar.gz
```