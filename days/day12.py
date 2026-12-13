import heapq
import sys

# Observation: each one step resursive graph has the same connection points as its mundane version
#              and the mundane versions only have connection on the midpoints of each side
#              => the shape of the graph doesnt change when recursing and we only need to care about
#                 the distances of the midpoints of each side

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
DIRS_LEFT_RIGHT = {
    ("right", "top"): (-1, -1),
    ("right", "left"): (0, -1),
    ("right", "bottom"): (1, -1),
    ("left", "top"): (-1, 0),
    ("left", "right"): (0, 1),
    ("left", "bottom"): (1, 0),
}
DIRS_TOP_BOTTOM = {
    ("bottom", "left"): (-1, 0),
    ("bottom", "top"): (-2, 0),
    ("bottom", "right"): (-1, 1),
    ("top", "left"): (1, 0),
    ("top", "bottom"): (2, 0),
    ("top", "right"): (1, 1),
}

recursive_room = {}
Graph = dict[tuple[str, str], int]
graphs: dict[str, Graph] = {}


for block in sys.stdin.read().split("\n\n\n"):
    desc, rec, mund = block.split("\n\n")
    id = desc[6]
    recursive_room[id] = rec.splitlines()

    lines = mund.splitlines()
    n, m = len(lines), len(lines[0])
    border = ["#" * (m + 2)]
    grid = border + [f"#{line}#" for line in lines] + border
    connection_points = [
        ("left", (n // 2 + 1, 1)),
        ("top", (1, m // 2 + 1)),
        ("bottom", (n, m // 2 + 1)),
        ("right", (n // 2 + 1, m)),
    ]

    graph = {}

    for i, (dir, p) in enumerate(connection_points[:-1]):
        frontier = {p}
        steps = 1
        dist = {p: 1}
        while frontier:
            steps += 1
            frontier = {
                (x + dx, y + dy)
                for x, y in frontier
                for dx, dy in DIRS
                if grid[x + dx][y + dy] == "." and (x + dx, y + dy) not in dist
            }
            for q in frontier:
                dist[q] = steps
        for dir2, p2 in connection_points[i + 1 :]:
            if p == p2 or p2 not in dist:
                continue
            graph[(dir, dir2)] = dist[p2]
            graph[(dir2, dir)] = dist[p2]

    graphs[id] = graph


def to_symbol(graph: Graph) -> str:
    match [
        c in graph
        for c in [
            ("left", "top"),
            ("left", "bottom"),
            ("left", "right"),
            ("top", "bottom"),
            ("top", "right"),
            ("bottom", "right"),
        ]
    ]:
        case (False, False, False, False, False, False):
            return " "
        case (True, False, False, False, False, False):
            return "┘"
        case (False, True, False, False, False, False):
            return "┐"
        case (False, False, True, False, False, False):
            return "─"
        case (False, False, False, True, False, False):
            return "│"
        case (False, False, False, False, True, False):
            return "└"
        case (False, False, False, False, False, True):
            return "┌"
        case (True, True, False, True, False, False):
            return "┤"
        case (True, False, True, False, True, False):
            return "┴"
        case (False, True, True, False, False, True):
            return "┬"
        case (False, False, False, True, True, True):
            return "├"
        case (True, True, True, True, True, True):
            return "┼"
        case (True, False, False, False, False, True):
            return "🮨"
        case (False, True, False, False, True, False):
            return "🮩"
        case _:
            raise ValueError(f"{graph} is not reflexive or not transitive")


def print_room(
    room: list[str], graphs: dict[str, Graph], name: str | None = None
) -> None:
    if name is not None:
        print(name, to_symbol(graphs[name]))
        print()
    for i, row in enumerate(room):
        out_line = f"{i:2}: "
        for id in row:
            out_line += to_symbol(graphs[id])
        print(out_line)
    print()


def get_grid_coordinates(
    connection_point: tuple[int, int], entry_dir: str
) -> tuple[int, int]:
    # inverse of: left: (2i+1, j), top: (2i, j), right: (2i+1, j+1), bottom: (2i+2, j)
    x, y = connection_point
    match entry_dir:
        case "left":
            return (x - 1) // 2, y
        case "top":
            return x // 2, y
        case "right":
            return (x - 1) // 2, y - 1
        case "bottom":
            return (x - 2) // 2, y
        case _:
            raise ValueError(f"invalid entry dir: {entry_dir}")


def dijkstra(
    room: list[str], graphs: dict[str, Graph], start: tuple[int, int]
) -> dict[tuple[int, int], int]:
    n = len(room)
    m = len(room[0])

    open_nodes = [(0, start)]
    dist = {start: 0}

    while open_nodes:
        d, (x, y) = heapq.heappop(open_nodes)
        if d != dist[(x, y)]:
            continue
        if x % 2 == 0:
            dirs = DIRS_TOP_BOTTOM
        else:
            dirs = DIRS_LEFT_RIGHT
        for (a, b), (dx, dy) in dirs.items():
            u, v = x + dx, y + dy
            if not (0 <= u <= 2 * n and 0 <= v < m + u % 2):
                continue
            grid_u, grid_v = get_grid_coordinates((x, y), a)
            graph = graphs[room[grid_u][grid_v]]
            if (a, b) not in graph:
                continue
            proposed_d = d + graph[(a, b)]
            if (u, v) not in dist or proposed_d < dist[(u, v)]:
                dist[(u, v)] = proposed_d
                heapq.heappush(open_nodes, (proposed_d, (u, v)))

    return dist


def recurse_graph(room: list[str], graphs: dict[str, Graph]) -> Graph:
    n = len(room)
    m = len(room[0])
    # the connection point graph has (2*n+1) * m + n nodes.
    # a node at grid position i,j has connection_points
    # left: (2i+1, j), top: (2i, j), right: (2i+1, j+1), bottom: (2i+2, j)
    connection_points = [
        ("left", (n, 0)),
        ("top", (0, m // 2)),
        ("bottom", (2 * n, m // 2)),
        ("right", (n, m)),
    ]
    graph = {}
    for i, (dir, p) in enumerate(connection_points[:-1]):
        dist = dijkstra(room, graphs, p)
        for dir2, p2 in connection_points[i + 1 :]:
            if p == p2 or p2 not in dist:
                continue
            graph[(dir, dir2)] = dist[p2]
            graph[(dir2, dir)] = dist[p2]
    return graph


for _ in range(9):
    graphs = {
        name: recurse_graph(room, graphs) for name, room in recursive_room.items()
    }


print(graphs["T"][("left", "right")] - 1)
print("no part 2 on day 12")
