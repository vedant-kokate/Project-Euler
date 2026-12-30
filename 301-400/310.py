from collections import Counter
from time import time
start = time()
N = 100000       # N = 29 gives 1160


def mex(s):
    for i in range(len(s)):
        if i not in s:
            return i 
    return len(s)


def get_grundy(n):
    g = [0] * (n + 1)       # g[0] = 0, no moves
    for i in range(1, n + 1):
        candidates = set()
        for j in range(1, n + 1):
            if j*j > i:
                break
            candidates.add(g[i-j*j])
        g[i] = mex(candidates)
    return g

g = get_grundy(N)
g_count = Counter(g)      # g_count[v] = number of heaps with grundy value v
M = max(g) + 1
ans = 0
for i in range(M):
    for j in range(i, M):
        for k in range(j, M):
            if i ^ j ^ k == 0:
                if i == j == k:     # pick 3 from the same n heaps (only i = j = k = 0)
                    n = g_count[i]
                    ans += n * (n + 1) * (n + 2) // 6
                elif j == k:        # pick 2 from the same n heaps (only when i = 0)
                    n = g_count[j]
                    ans += g_count[i] * n * (n + 1) // 2
                else:               # all different
                    ans += g_count[i] * g_count[j] * g_count[k]

print(ans)
print(time() - start)
