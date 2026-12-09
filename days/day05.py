buttons = input().split()


def apply(button, num):
    match tuple(button[1:-1]):
        case (n,):
            res = num * 10 + int(n)
        case ("*", n):
            res = num * int(n)
        case ("/", n):
            res = num // int(n)
        case (n, "-", ">", m):
            res = int(str(num).replace(n, m))
        case ("o", "c", "t"):
            res = int(oct(num)[2:])
        case ("b", "k", "s", "p"):
            res = num // 10
        case _:
            raise ValueError(f"invalid button: {button}")
    return res if res < 10000 else num


def reachable(limit=None):
    seen = {0}
    frontier = {0}
    depth = 0

    while frontier and depth != limit:
        frontier = {
            m for b in buttons for n in frontier if (m := apply(b, n)) not in seen
        }
        seen |= frontier
        depth += 1

    return seen


print(sum(reachable(3)))
print(sum(reachable()))
