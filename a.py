import sys
M, N = int(sys.argv[1]), int(sys.argv[2])
c = 2026 + 2**N
for i in range(M//2):
    print(f'acc = acc + 1 if acc < {c-2*M+4*i+1}')
    print(f'acc = acc + 1 if acc < {c+2*M-4*i+1}')
for k in reversed(range(1, N+1)):
    print(f'acc = acc + {-2**k} if acc > {2025+2**k}')
