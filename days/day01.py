import sys
from collections import Counter
from math import prod

c = Counter(map(int, sys.stdin.read().strip().splitlines())).most_common()
print(prod(v for (v, _) in c[:3]))
print(prod(v for (v, _) in c[-3:]))
