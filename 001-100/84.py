CC = {2, 17, 33}
CH = {7, 22, 36}

def land(p):
    """Where you end up if you land on square p: returns {square: probability}."""
    if p == 30: return {10: 1}                 # Go To Jail
    if p in CC: return {p: 14/16, 0: 1/16, 10: 1/16}
    if p in CH:                                # 10 move cards + 6 stay
        out = {}
        def add(q, w): out[q] = out.get(q, 0) + w
        add(p, 6/16)                                         # 6 cards: stay
        for q in (0, 10, 11, 24, 39, 5):                     # GO, JAIL, C1, E3, H2, R1
            add(q, 1/16)
        add(next((r for r in (5, 15, 25, 35) if r > p), 5), 2/16)   # next R (x2)
        add(next((u for u in (12, 28) if u > p), 12), 1/16)         # next U
        for q, w in land((p - 3) % 40).items():              # back 3 (36 -> 33 is CC)
            add(q, w / 16)
        return out
    return {p: 1}

mat = [[0]*40 for _ in range(40)]
for i in range(40):
    for d1 in range(1, 5):
        for d2 in range(1, 5):
            for j, p in land((i + d1 + d2) % 40).items():
                mat[i][j] += p / 16

def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
            for i in range(n)]

P = mat
for _ in range(10):
    P = matmul(P, P)      # mat^2, mat^4, mat^8, ... mat^1024

row = P[0]                # every row is now the same
top = sorted(range(40), key=lambda s: -row[s])[:3]
print("".join(f"{s:02d}" for s in top))