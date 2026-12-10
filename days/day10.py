import heapq
import sys

INF = (1 << 32) - 1
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def a_star(start, target, h, neighbors) -> int:
    open_nodes = [(h(start), 0, start)]
    cost = {start: 0}

    while open_nodes:
        _, neg_g, v = heapq.heappop(open_nodes)
        g = -neg_g
        if g != cost[v]:
            continue
        if v == target:
            return cost[target]
        g += 1
        for w in neighbors(v):
            if g < cost.get(w, INF):
                cost[w] = g
                heapq.heappush(open_nodes, (g + h(w), -g, w))

    raise RuntimeError("target not reachable")


part_1 = 1
part_2 = 1
regions = [block.splitlines() for block in sys.stdin.read().split("\n\n")]
for region in regions:
    num_grids = region[1].count("@")
    grid_width = (len(region[0]) - 1) // num_grids

    starts = [(1, 1 + grid_width * i) for i in range(num_grids)]
    targets = [(len(region) - 2, grid_width * (i + 1) - 1) for i in range(num_grids)]

    distances = {target: 0 for target in targets}
    steps = 0
    front = targets
    while front:
        steps += 1
        front = {
            (u, v)
            for x, y in front
            for dx, dy in DIRS
            if ((u := x + dx), (v := y + dy)) not in distances and region[u][v] != "#"
        }
        for w in front:
            distances[w] = steps

    part_1 *= sum(distances[s] for s in starts)

    def h(v, distances=distances):
        return max(distances[p] for p in v)

    def neighbors(v, region=region):
        return [
            tuple(
                (x, y) if region[x + dx][y + dy] == "#" else (x + dx, y + dy)
                for (x, y) in v
            )
            for dx, dy in DIRS
        ]

    part_2 *= a_star(tuple(starts), tuple(targets), h, neighbors)


print(part_1)
print(part_2)
