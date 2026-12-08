import sys
import z3

s = z3.Solver()

for line in sys.stdin:
    A, _, *inst = line.strip().split()
    A_x, A_y = z3.Reals(f"{A}_x {A}_y")
    match inst:
        case ["at", coords]:
            x, y = map(int, coords.split(","))
            s.add(A_x == x)
            s.add(A_y == y)
        case [offset, "from", B]:
            B_x, B_y = z3.Reals(f"{B}_x {B}_y")
            dx, dy = map(int, offset.split(","))
            s.add(A_x == B_x + dx)
            s.add(A_y == B_y + dy)
        case ["between", C, "and", D]:
            C_x, C_y = z3.Reals(f"{C}_x {C}_y")
            D_x, D_y = z3.Reals(f"{D}_x {D}_y")
            s.add(A_x * 2 == C_x + D_x)
            s.add(A_y * 2 == C_y + D_y)
        case _:
            raise ValueError("invalid instruction")

if s.check() == z3.sat:
    m = s.model()
    print(f"{m[z3.Real("SHOVEL_x")]},{m[z3.Real("SHOVEL_y")]}")
    print(f"{m[z3.Real("X_x")]},{m[z3.Real("X_y")]}")
