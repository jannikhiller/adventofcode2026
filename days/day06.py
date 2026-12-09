import sys
import numpy as np
from collections import defaultdict

graph = defaultdict(list)

for line in sys.stdin:
    l, rest = line.strip().split("-")
    rs = rest.split(",")
    for r in rs:
        graph[l].append(r)
        graph[r].append(l)

border_graph = {v: graph[v] for v in graph if len(graph[v]) <= 3}
first_corner = next(v for v, ws in border_graph.items() if len(ws) == 2)
coordinates = {first_corner: (0, 0)}

for (dx, dy), v in zip([(0, 1), (1, 0)], graph[first_corner]):
    x, y = coordinates[first_corner]
    while True:
        x += dx
        y += dy
        coordinates[v] = (x, y)

        ws = border_graph[v]
        if len(ws) == 2:
            break
        v = next((w for w in ws if w not in coordinates and w in border_graph), None)
        if not v:
            break


frontier = set(graph[first_corner])
while frontier:
    frontier = {w for v in frontier for w in graph[v] if w not in coordinates}
    for w in frontier:
        p1, p2 = (v for v in graph[w] if v in coordinates)
        x1, y1 = coordinates[p1]
        x2, y2 = coordinates[p2]
        coordinates[w] = (max(x1, x2), max(y1, y2))

n = len(border_graph) // 4
print(next(v for v, p in coordinates.items() if p == (n // 2, n // 2)))


def get_transformation(new_coordinates):
    (v1, c1), (v2, c2), (v3, c3) = new_coordinates.items()
    P = np.array([coordinates[v] for v in (v1, v2, v3)])
    Q = np.array([c1, c2, c3])
    A = np.linalg.solve(np.c_[P, np.ones(3)], Q)
    return lambda x: tuple(np.rint(np.r_[coordinates[x], 1] @ A).astype(int))


# t = get_transformation({"1": (11, 20), "2": (10, 22), "3": (12, 20)})
# for v, c in coordinates.items():
#    print(f"{v}: {c} -> {t(c)}")

x, y = get_transformation({"1": (47, 30), "2": (29, 59), "3": (56, 35)})("2026")
print(f"{x},{y}")
