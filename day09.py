import functools
import sys

dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
connects = {
    "|": (False, True, False, True),
    "-": (True, False, True, False),
    "F": (True, True, False, False),
    "7": (False, True, True, False),
    "L": (True, False, False, True),
    "J": (False, False, True, True),
}
# possible connected neighbors in each direction
inv_connects = ["-7J", "|LJ", "-FL", "|F7"]
weights = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


rows = sys.stdin.read().splitlines()
border = "#" * (len(rows[0]) + 2)
grid = [list(row) for row in [border, *(f"#{row}#" for row in rows), border]]
N = len(grid)
M = len(grid[0])
places = sum(cell != "#" for row in grid for cell in row)


def score() -> int:
    return sum(
        weights.get(cell, 0) * (i + (j - 1) * 1000)
        for i, row in enumerate(grid)
        for j, cell in enumerate(row)
    )


def neighbors(i, j) -> list[tuple[int, int]]:
    return [(i + di, j + dj) for (di, dj) in dirs]


@functools.cache
def compatible(neighbor_cells) -> list[str]:
    return [
        name
        for name, connection in connects.items()
        if all(
            cell == "." or connected == (cell in inv)
            for cell, connected, inv in zip(neighbor_cells, connection, inv_connects)
        )
    ]


def candidates(i, j) -> list[str]:
    return compatible(
        (
            grid[i][j + 1],
            grid[i + 1][j],
            grid[i][j - 1],
            grid[i - 1][j],
        )
    )


def idx(x, y) -> int:
    return x * M + y


changed = True
while changed:
    changed = False
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell != ".":
                continue
            options = list(candidates(i, j))
            if len(options) == 1:
                grid[i][j] = options[0]
                changed = True

print(score())


class Union:
    def __init__(self, n) -> None:
        self.parent = list(range(n))
        self.size = [1] * n
        self.history = []

    def find(self, i) -> int:
        while self.parent[i] != i:
            i = self.parent[i]
        return i

    def unite(self, i, j) -> bool:
        i = self.find(i)
        j = self.find(j)
        if i == j:
            return False
        if self.size[i] < self.size[j]:
            i, j = j, i
        self.history.append((j, self.parent[j], self.size[i]))
        self.parent[j] = i
        self.size[i] += self.size[j]
        return True

    def undo(self) -> None:
        j, pj, si = self.history.pop()
        self.size[self.parent[j]] = si
        self.parent[j] = pj

    def same(self, i, j) -> int:
        return self.find(i) == self.find(j)

    def count(self, i) -> int:
        return self.size[self.find(i)]


union = Union(N * M)
for i, row in enumerate(grid):
    for j, cell in enumerate(row):
        if cell in "#.":
            continue
        if cell in "-FL" and grid[i][j + 1] in "-7J":
            union.unite(idx(i, j), idx(i, j + 1))
        if cell in "|F7" and grid[i + 1][j] in "|LJ":
            union.unite(idx(i, j), idx(i + 1, j))


empty = [
    (i, j) for i, row in enumerate(grid) for j, cell in enumerate(row) if cell == "."
]
sys.setrecursionlimit(len(empty) + 100)


def backtrack(pos=0) -> None:
    if pos == len(empty):
        print(score())
        return
    i, j = empty[pos]

    for connector in candidates(i, j):
        connected_coords = [
            (x, y)
            for (x, y), connected in zip(neighbors(i, j), connects[connector])
            if connected
        ]
        a, b = (idx(x, y) for x, y in connected_coords)
        if union.same(a, b) and union.count(a) != places - 1:
            continue

        unite_count = 0
        for x, y in connected_coords:
            if grid[x][y] != ".":
                unite_count += union.unite(idx(i, j), idx(x, y))

        grid[i][j] = connector
        backtrack(pos + 1)
        grid[i][j] = "."

        for _ in range(unite_count):
            union.undo()


backtrack()
