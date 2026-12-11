from functools import lru_cache
from time import time
start = time()
N = 31           # points per side (side length 30)
M = 4 * N - 4     # total points, numbered from 0 at bottom left, anti clockwise
MOD = 10**8


def same_side(a, b):
    # side s holds points s*(N-1) .. (s+1)*(N-1); corners belong to two sides
    for s in range(4):
        start = s * (N - 1)
        if (a - start) % M <= N - 1 and (b - start) % M <= N - 1:
            return True
    return False


def ok(a, b):
    # a line a-b is allowed if it is a border piece (neighbours)
    # or a real cut (the two points are not on the same side)
    return abs(a - b) == 1 or abs(a - b) == M - 1 or not same_side(a, b)


@lru_cache(maxsize=None)
def dp(right, left):
    # ways to cut the polygon right, right+1, ..., left, closed by the line left-right
    if left - right == 1:
        return 1
    total = 0
    # the line left-right is one side of exactly one triangle: pick its third point k
    for k in range(right + 1, left):
        if ok(right, k) and ok(k, left):
            total += dp(right, k) * dp(k, left)
    return total % MOD


print(dp(0, M - 1))
print(time() - start)