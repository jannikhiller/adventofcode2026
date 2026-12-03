tr = {c: i for c, i in zip("roygbv", range(6))}
program = [tr[c] for c in input().strip()]


def get_dist(p):
    pos = 0
    dist = 0
    for target in p:
        dist += (target - pos) % 6 or 6
        pos = target
    return dist


print(get_dist(program))

rearranged_program = sorted((i or 6 for i in program), reverse=True)
print(get_dist(rearranged_program))
