from time import time
from math import gcd
from functools import cache
start = time()
N = 10**8               # H(5) = 30, H(10) = 138, H(1000) = 1177848

@cache
def E(n):
    if n == 1:
        return 1
    ans = n *(n+1)//2
    for i in range(2, n//2+1):
        ans -= E(n//i)
    ans -= n - n//2         # gcd above n/2, 1 point each
    return ans

def get_hidden(k):
    ans = 0
    for i in range(k):
        if gcd(i, k) > 1:       # share a factor, so (k, i) is blocked
            ans += 1
    return ans


# ans = 0
# rings = []              # visible points in one slice of each ring
# for k in range(1, N + 1):
#     hidden = get_hidden(k)
#     rings.append(k - hidden)
#     ans += 6 * hidden

# print(rings[:30])
# print(ans)
print(6 * (N*(N+1)//2 - E(N)))      # same answer using E
print(time() - start)
