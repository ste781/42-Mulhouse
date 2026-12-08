import random
from typing import TypedDict
from collections import deque


class MazeConfig(TypedDict):
    WIDTH: int
    HEIGHT: int
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    SEED: int
    PERFECT: bool


ALL_WALLS_CLOSED = 0B1111

WALL_N = 0b0001
WALL_E = 0b0010
WALL_S = 0b0100
WALL_W = 0b1000

OPEN_N = WALL_N ^ ALL_WALLS_CLOSED
OPEN_E = WALL_E ^ ALL_WALLS_CLOSED
OPEN_S = WALL_S ^ ALL_WALLS_CLOSED
OPEN_W = WALL_W ^ ALL_WALLS_CLOSED


class MazeGenerator:
    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        seed: int,
        perfect: bool = False,
    ):
        """Initialize the maze grid and internal state."""
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit
        self.perfect = perfect
        self.seed = random.Random(seed)

        self.maze = [[ALL_WALLS_CLOSED] * width for _ in range(height)]
        self.visit: list[list[bool]] = (
            [[False] * width for _ in range(height)]
        )
        self.unbreakable_wall: list[list[bool]] = (
            [[False] * width for _ in range(height)]
        )
        self.solution: list[list[bool]] = (
            [[False] * width for _ in range(height)]
        )

    def put_pattern_42(self) -> bool:
        """Place the '42' pattern as unbreakable walls in the maze center."""
        pattern_42 = [
            [True, False, True, False, True, True, True],
            [True, False, True, False, False, False, True],
            [True, True, True, False, True, True, True],
            [False, False, True, False, True, False, False],
            [False, False, True, False, True, True, True]
        ]
        if (
            self.height < len(pattern_42)
            or self.width < len(pattern_42[0])
        ):
            print("Warning: maze too small for '42' pattern, skipping.")
            return False
        start_y = (self.height - len(pattern_42)) // 2
        start_x = (self.width - len(pattern_42[0])) // 2
        i = 0
        for column in pattern_42:
            j = 0
            for element in column:
                if element:
                    self.visit[start_y + i][start_x + j] = True
                    self.unbreakable_wall[start_y + i][start_x + j] = True
                j += 1
            i += 1
        return True

    def get_neighbors(self, y: int, x: int) -> list[list[int]]:
        """Return unvisited neighbors of cell (y, x) with their directions."""
        invisit_neighbors = []
        list_neighbors = [
            [y + 1, x, OPEN_N],
            [y - 1, x, OPEN_S],
            [y, x + 1, OPEN_W],
            [y, x - 1, OPEN_E]
        ]
        for neighbors in list_neighbors:
            if (
                0 <= neighbors[0] < self.height
                and 0 <= neighbors[1] < self.width
            ):
                if not self.visit[neighbors[0]][neighbors[1]]:
                    invisit_neighbors.append(neighbors)
        return invisit_neighbors

    def open_wall(self, y: int, x: int, direction: int) -> None:
        """Open the wall between (y, x) and its neighbor in direction."""
        self.maze[y][x] &= direction
        if direction == OPEN_S:
            self.maze[y + 1][x] &= OPEN_N
        if direction == OPEN_N:
            self.maze[y - 1][x] &= OPEN_S
        if direction == OPEN_E:
            self.maze[y][x + 1] &= OPEN_W
        if direction == OPEN_W:
            self.maze[y][x - 1] &= OPEN_E

    def find_novisit(self, y: int, x: int) -> None:
        """Run DFS from (y, x) over all unvisited cells."""
        for row in range(self.height):
            for element in range(self.width):
                if not self.visit[row][element]:
                    self.DFS_iteratif(row, element)

    def DFS_iteratif(self, y: int, x: int) -> None:
        """Iterative DFS to carve passages from (y, x)."""
        self.visit[y][x] = True
        issue = [(y, x)]
        while issue:
            cy, cx = issue[-1]
            neighbors = self.get_neighbors(cy, cx)
            if neighbors:
                self.seed.shuffle(neighbors)
                ny, nx, direction = neighbors.pop()
                if not self.visit[ny][nx]:
                    self.open_wall(ny, nx, direction)
                    self.visit[ny][nx] = True
                    issue.append((ny, nx))
            else:
                issue.pop()

    def break_wall(self, pourcentage: int = 100) -> None:
        """Randomly remove a proportion of walls to create loops."""
        wall_close: list[tuple[int, int, int]] = []
        wall: list[int] = [OPEN_N, OPEN_E, OPEN_S, OPEN_W]
        x: int = 0
        y: int = 0
        for row in self.maze:
            x = 0
            for element in row:
                random.shuffle(wall)
                if not element == ALL_WALLS_CLOSED:
                    for w in wall:
                        if element & w:
                            if (
                                w == OPEN_N
                                and (y - 1) > 0
                                and not self.unbreakable_wall[(y - 1)][x]
                            ):
                                wall_close.append((y, x, w))
                            if (
                                w == OPEN_E
                                and (x + 1) < self.width
                                and not self.unbreakable_wall[(y)][x + 1]
                            ):
                                wall_close.append((y, x, w))
                            if (
                                w == OPEN_S
                                and (y + 1) < self.height
                                and not self.unbreakable_wall[(y + 1)][x]
                            ):
                                wall_close.append((y, x, w))
                            if (
                                w == OPEN_W
                                and (x - 1) > 0
                                and not self.unbreakable_wall[(y)][x - 1]
                            ):
                                wall_close.append((y, x, w))
                            else:
                                continue
                            break
                if (
                    not self.unbreakable_wall[y][x - 1]
                    and not self.unbreakable_wall[y - 1][x]
                ):
                    self.unbreakable_wall[y][x] = True
                x += 1
            y += 1
        random.shuffle(wall_close)
        max_remove = len(wall_close) * (1 - (pourcentage / 100))
        i = 0
        while i < max_remove:
            wall_close.pop()
            i += 1
        for cell in wall_close:
            if not self.unbreakable_wall[cell[0]][cell[1]]:
                if not (
                    self.maze[cell[0]][cell[1]] == 1
                    or self.maze[cell[0]][cell[1]] == 2
                    or self.maze[cell[0]][cell[1]] == 4
                    or self.maze[cell[0]][cell[1]] == 8
                ):
                    self.open_wall(cell[0], cell[1], cell[2])

    def _can_go(
        self, y: int, x: int, direction: int
    ) -> tuple[bool, int, int]:
        """
        Vérifie si on peut se déplacer depuis (y, x) dans une direction.
        Retourne (possible, ny, nx).
        """
        if direction == WALL_N:
            ny, nx = y - 1, x
            wall_bit = WALL_N
        elif direction == WALL_S:
            ny, nx = y + 1, x
            wall_bit = WALL_S
        elif direction == WALL_E:
            ny, nx = y, x + 1
            wall_bit = WALL_E
        elif direction == WALL_W:
            ny, nx = y, x - 1
            wall_bit = WALL_W
        else:
            return False, y, x

        if not (0 <= ny < self.height and 0 <= nx < self.width):
            return False, ny, nx

        if self.maze[y][x] & wall_bit:
            return False, ny, nx

        return True, ny, nx

    def find_shortest_path(self) -> list[list[bool]]:
        """BFS depuis ENTRY jusqu'à EXIT."""
        entry_x, entry_y = self.entry
        exit_x, exit_y = self.exit

        start = (entry_y, entry_x)
        goal = (exit_y, exit_x)
        self.solution = [[False] * self.width for _ in range(self.height)]

        if start == goal:
            self.solution[start[0]][start[1]] = True
            return self.solution
        queue = deque([start])
        parent: dict[tuple[int, int], tuple[int, int] | None] = {
            start: None
        }

        directions = [WALL_N, WALL_S, WALL_E, WALL_W]

        while queue:
            cy, cx = queue.popleft()

            if (cy, cx) == goal:
                cur: tuple[int, int] | None = goal
                while cur is not None:
                    self.solution[cur[0]][cur[1]] = True
                    cur = parent[cur]
                return self.solution

            for d in directions:
                ok, ny, nx = self._can_go(cy, cx, d)
                if ok and (ny, nx) not in parent:
                    parent[(ny, nx)] = (cy, cx)
                    queue.append((ny, nx))

        print("Warning: no path found between ENTRY and EXIT.")
        return self.solution

    def get_maze(self) -> list[list[int]]:
        """Return the current maze grid."""
        return self.maze


def maze(file: MazeConfig) -> tuple[list[list[int]], list[list[bool]]]:
    """Build and return a complete maze with its shortest-path solution."""
    generator = MazeGenerator(
        file["WIDTH"],
        file["HEIGHT"],
        file["ENTRY"],
        file["EXIT"],
        file["SEED"],
        file["PERFECT"],
    )
    generator.put_pattern_42()
    entry_x, entry_y = file["ENTRY"]
    exit_x, exit_y = file["EXIT"]
    if (
        generator.visit[entry_y][entry_x]
        or generator.visit[exit_y][exit_x]
    ):
        raise ValueError("You put ENTRY or EXIT point on 42 symbol")
    if not generator.visit[0][0]:
        generator.find_novisit(0, 0)
    if not file["PERFECT"]:
        generator.break_wall(80)
    else:
        generator.break_wall(0)
    return (generator.get_maze(), generator.find_shortest_path())
