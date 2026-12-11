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
    if not a or not b or a[-1][1] != b[0][0]:
        return a + b
    return a[:-1] + [(a[-1][0], b[0][1])] + b[1:]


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
    if cmp == "<":
        ranges = merge_ranges(filtered_mapped_ranges, passed_thru_ranges)
    else:
        ranges = merge_ranges(passed_thru_ranges, filtered_mapped_ranges)

print(sum(b - a for a, b in ranges))
