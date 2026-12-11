import sys

lines = sys.stdin.read().splitlines()

acc = 2026
for line in lines:
    if "if" in line:
        exec(line + " else acc")
    else:
        exec(line)
print(acc)


def filter_ranges(ranges, cmp, cutoff):
    match cmp:
        case "<":
            return [(l, min(r, cutoff)) for l, r in ranges if l < cutoff]
        case ">":
            return [(max(l, cutoff + 1), r) for l, r in ranges if cutoff + 1 < r]
        case "<=":
            return filter_ranges(ranges, "<", cutoff + 1)
        case ">=":
            return filter_ranges(ranges, ">", cutoff - 1)


def merge_ranges(a, b):
    def merge_by_l():
        i, j = 0, 0
        while i < len(a) and j < len(b):
            if a[i][0] < b[j][0]:
                yield a[i]
                i += 1
            else:
                yield b[j]
                j += 1
        yield from a[i:]
        yield from b[j:]

    merged = []
    for l, r in merge_by_l():
        if merged and l <= merged[-1][1]:
            prev_l, prev_r = merged[-1]
            merged[-1] = (prev_l, max(prev_r, r))
        else:
            merged.append((l, r))

    return merged


ranges = [(2026, 2027)]
for line in lines[::-1]:
    _, _, a, op, b, *cond = line.split()
    if op == "+":
        b = int(b)
        mapped_ranges = [(l - b, r - b) for l, r in ranges]
    else:
        a = int(a)
        mapped_ranges = [(a - (r - 1), a - l + 1) for l, r in ranges[::-1]]

    if not cond:
        ranges = mapped_ranges
        continue

    _, _, cmp, cutoff = cond
    cutoff = int(cutoff)
    filtered_mapped_ranges = filter_ranges(mapped_ranges, cmp, cutoff)
    passed_thru_ranges = filter_ranges(ranges, ">=" if cmp == "<" else "<=", cutoff)
    ranges = merge_ranges(filtered_mapped_ranges, passed_thru_ranges)

print(sum(b - a for a, b in ranges))
