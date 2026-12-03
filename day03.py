import sys
import itertools

points = [
    (i, j)
    for i, row in enumerate(sys.stdin)
    for j, cell in enumerate(row)
    if cell == "#"
]
point_set = set(points)

squares_1 = 0
squares_2 = 0
for (i1, j1), (i2, j2) in itertools.combinations(points, 2):
    if j2 <= j1:
        continue
    di = i2 - i1
    dj = j2 - j1
    lower_left_corner = (i1 + dj, j1 - di)
    lower_right_corner = (i2 + dj, j2 - di)
    if lower_left_corner in point_set and lower_right_corner in point_set:
        if di == 0:
            squares_1 += 1
        squares_2 += 1

print(squares_1)
print(squares_2)
