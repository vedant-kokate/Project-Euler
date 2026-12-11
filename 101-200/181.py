from functools import lru_cache
from time import time
start = time()
W = 60
B = 40

ways = [[0] * (B + 1) for _ in range(W + 1)]   # ways[white][black]
ways[0][0] = 1

for w in range(W + 1):          # each coin (w, b)
    for b in range(B + 1):
        if w == 0 and b == 0:
            continue
        for W in range(w, W + 1):        # each amount it can reach
            for B in range(b, B + 1):
                ways[W][B] += ways[W - w][B - b]

print(ways[W][B])
print(time() - start)