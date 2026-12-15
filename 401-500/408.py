import time
from math import isqrt
N = 10**7
MOD = 10 ** 9 + 7
st = time.time()


def get_bad_points(n):
    # points (a^2, b^2) where a^2 + b^2 is also a perfect square
    lim = isqrt(n)
    points = []
    for a in range(1, lim + 1):
        for b in range(a + 1, lim + 1):  # a == b never works, sqrt(2) is irrational
            s = a * a + b * b
            if isqrt(s) ** 2 == s:
                points.append((a * a, b * b))
                points.append((b * b, a * a))
    points.sort()
    return points


def get_factorials(m):
    fact = [1] * (m + 1)
    for i in range(1, m + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (m + 1)
    inv_fact[m] = pow(fact[m], -1, MOD)
    for i in range(m, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    return fact, inv_fact


def C(m, r):
    return fact[m] * inv_fact[r] % MOD * inv_fact[m - r] % MOD


def solve():
    points = get_bad_points(N)
    points.append((N, N))  # the end point, its f will be the answer
    f = [C(x + y, x) for x, y in points]  # all paths from origin, bad points not removed yet
    for j in range(len(points)):
        xj, yj = points[j]
        # f[j] is final here, remove paths whose first bad point is j from later points
        for i in range(j + 1, len(points)):
            xi, yi = points[i]
            if yi >= yj:
                f[i] = (f[i] - f[j] * C(xi - xj + yi - yj, xi - xj)) % MOD
    return f[-1]



fact, inv_fact = get_factorials(2 * N)
print('ans = ', solve())
print(time.time() - st, 's')
