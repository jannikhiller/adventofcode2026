import sys


def prefix_repeats(prefix_len, s):
    pattern = list(s[:prefix_len])
    for i in range(prefix_len, len(s)):
        j = i % prefix_len
        if pattern[j] == s[i] or s[i] == "?":
            continue
        if pattern[j] == "?":
            pattern[j] = s[i]
            continue
        return False
    return True


def num_instructions(s):
    for i in range(1, len(s) + 1):
        if prefix_repeats(i, s):
            return i
    assert False, "unreachable"


lines = sys.stdin.read().splitlines()
print(sum(map(num_instructions, lines)))
print(num_instructions("".join(lines)))
