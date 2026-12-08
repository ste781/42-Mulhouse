from collections import deque
from typing import List

Maze = List[List[int]]
Grid = List[List[bool]]
Pos = tuple[int, int]
ColorPalette = List[str]

WALL_N = 0b0001
WALL_E = 0b0010
WALL_S = 0b0100
WALL_W = 0b1000


def path_to_directions(
        solution: Grid, entry: Pos, exit_pos: Pos, maze: Maze
        ) -> str:
    """Convert a boolean solution grid to a string of N/E/S/W directions."""
    ex, ey = entry
    fx, fy = exit_pos
    cy, cx = ey, ex
    ty, tx = fy, fx

    height = len(solution)
    width = len(solution[0]) if height > 0 else 0

    moves = [
        (-1, 0, 'N', WALL_N),
        (1,  0, 'S', WALL_S),
        (0,  1, 'E', WALL_E),
        (0, -1, 'W', WALL_W),
    ]

    queue: deque[tuple[int, int, list[str]]] = deque([(cy, cx, [])])
    visited: Grid = [[False] * width for _ in range(height)]
    visited[cy][cx] = True

    while queue:
        y, x, path = queue.popleft()
        if y == ty and x == tx:
            return ''.join(path)
        for dy, dx, letter, wall_bit in moves:
            ny, nx = y + dy, x + dx
            if (
                0 <= ny < height
                and 0 <= nx < width
                and solution[ny][nx]
                and not visited[ny][nx]
                and not (maze[y][x] & wall_bit)
            ):
                visited[ny][nx] = True
                queue.append((ny, nx, path + [letter]))
    return ''


def write_maze_file(
    filename: str,
    maze: Maze,
    entry: Pos,
    exit_pos: Pos,
    solution: Grid,
) -> None:
    """Serialize a maze to a text file in hexadecimal format."""
    hexadecimal = [
        '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
        'a', 'b', 'c', 'd', 'e', 'f'
    ]
    result = ""
    for row in maze:
        for element in row:
            result += hexadecimal[element]
        result += '\n'
    result += '\n'
    result += (
        str(entry).replace("(", "").replace(")", "").replace(" ", "")
        + '\n'
    )
    result += (
        str(exit_pos).replace("(", "").replace(")", "").replace(" ", "")
        + '\n'
    )
    result += path_to_directions(solution, entry, exit_pos, maze) + '\n'
    with open(filename, "w") as f:
        f.write(result)
        print(f"Data has been saved in \"{filename}\"")


def display_ascii(
    maze: tuple[Maze, Grid],
    entry: Pos,
    exit_pos: Pos,
    count_color: int,
) -> None:
    """Print an ASCII rendering of the maze to stdout."""
    color: List[ColorPalette] = [
        [
            "\033[41m    \033[0m", "\033[101m    \033[0m",
            "\033[107m    \033[0m", "\033[107m \033[0m",
        ],
        [
            "\033[42m    \033[0m", "\033[102m    \033[0m",
            "\033[46m    \033[0m", "\033[46m \033[0m",
        ],
        [
            "\033[43m    \033[0m", "\033[103m    \033[0m",
            "\033[106m    \033[0m", "\033[106m \033[0m",
        ],
        [
            "\033[44m    \033[0m", "\033[104m    \033[0m",
            "\033[101m    \033[0m", "\033[101m \033[0m",
        ],
    ]
    final_render = p_asc(
        maze[0], entry, exit_pos, maze[1], color[count_color]
    )
    print(final_render)


def p_asc(
    maze: Maze,
    entry: Pos,
    exit_pos: Pos,
    solution: Grid,
    color: ColorPalette,
) -> str:
    """Build and return the full ASCII string representation of the maze."""
    render = ""
    for index, row in enumerate(maze):
        render_tab1 = ""
        render_tab2 = ""
        for i, element in enumerate(row):
            match element:
                case 0:
                    render_tab1 += "    +"
                    render_tab2 += "     "
                case 1:
                    render_tab1 += "----+"
                    render_tab2 += "     "
                case 2:
                    render_tab1 += "    +"
                    render_tab2 += "    |"
                case 3:
                    render_tab1 += "----+"
                    render_tab2 += "    |"
                case 4:
                    render_tab1 += "    +"
                    render_tab2 += "     "
                case 5:
                    render_tab1 += "----+"
                    render_tab2 += "     "
                case 6:
                    render_tab1 += "    +"
                    render_tab2 += "    |"
                case 7:
                    render_tab1 += "----+"
                    render_tab2 += "    |"
                case 8:
                    render_tab1 += "    +"
                    render_tab2 += "     "
                case 9:
                    render_tab1 += "----+"
                    render_tab2 += "     "
                case 10:
                    render_tab1 += "    +"
                    render_tab2 += "    |"
                case 11:
                    render_tab1 += "----+"
                    render_tab2 += "    |"
                case 12:
                    render_tab1 += "    +"
                    render_tab2 += "     "
                case 13:
                    render_tab1 += "----+"
                    render_tab2 += "     "
                case 14:
                    render_tab1 += "    +"
                    render_tab2 += "    |"
                case 15:
                    render_tab1 += "----+"
                    render_tab2 += color[0] + "|"
            is_entry = (index == entry[1] and i == entry[0])
            is_exit = (index == exit_pos[1] and i == exit_pos[0])
            walled = element in {2, 3, 6, 7, 10, 11, 14}
            if is_entry or is_exit:
                if walled:
                    end_char = "|"
                elif i < (len(maze[0]) - 1) and solution[index][i + 1]:
                    end_char = color[3]
                else:
                    end_char = " "
                render_tab2 = render_tab2[:-5] + color[1] + end_char
            elif solution[index][i] and element != 15:
                end_char = "|" if walled else " "
                render_tab2 = render_tab2[:-5]
                if index > 0 and solution[index - 1][i]:
                    if render_tab1[-5:] != "----+":
                        render_tab1 = render_tab1[:-5] + color[2] + "+"
                if i < (len(maze[0]) - 1) and solution[index][i + 1]:
                    if end_char == " ":
                        end_char = color[3]
                render_tab2 += color[2] + end_char
        if index == 0:
            render += '+' + '-' * ((len(maze[0]) * 5) - 1) + '+\n'
            render += '|' + render_tab2 + '\n'
        else:
            render += '|' + render_tab1[:-1] + '|\n'
            render += '|' + render_tab2 + '\n'
    render += '+' + '-' * ((len(maze[0]) * 5) - 1) + '+\n'
    return render
