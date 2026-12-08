import math

seed = input().split()[1]
start = int(input().split()[2]) - 1
length = int(input().split()[2])


def get_iteration(i):
    return (math.isqrt(8 * (i - len(seed)) + 1) - 1) // 2


def get_start_index(it):
    return len(seed) + it * (it + 1) // 2


def get_pw_char(i):
    if i < len(seed):
        return seed[i]
    it = get_iteration(i)
    offset = i - get_start_index(it)
    return get_pw_char(2 * it - offset)


for shift in [0, 100000000000000]:
    print("".join(map(get_pw_char, range(start + shift, start + shift + length))))
