from time import time
start = time()
K = 10**6
X = 10**9           # F(1, 10) = 41, F(10, 100) = 12492


def get_spf(n):
    spf = [0] * (n + 1)      # spf[i] = smallest prime factor of i
    for i in range(2, n + 1):
        if spf[i] == 0:
            for j in range(i, n + 1, i):
                if spf[j] == 0:
                    spf[j] = i
    return spf


def get_divisors(k):
    # all divisors of 2k^2
    twos = 1
    while k % 2 == 0:
        k //= 2
        twos += 2
    divs = [2**i for i in range(twos + 1)]
    while k > 1:
        p = spf[k]
        power = 0
        while k % p == 0:
            k //= p
            power += 2       # 2 because k is squared
        divs = [d * p**i for i in range(power + 1) for d in divs]
    return divs


spf = get_spf(K)
ans = 0
for k in range(1, K + 1):
    for d in get_divisors(k):
        e = 2 * k * k // d

        # 45 at A, C is the mirror image so count it twice
        p = k - d       # a + b
        q = e - k       # a + c
        high = (p - 1) // 2      # a < b
        low = max(-X, q - X)     # c <= X
        if high >= low:
            ans += 2 * (high - low + 1)

        # 90 at B, so 45 at A and C, counted twice
        if p < 0 and k * k % p == 0:
            r = -k * k // p
            a = (p + q - r) // 2
            if (p + q - r) % 2 == 0 and low <= a <= high:
                ans -= 1

        # 90 at C, so 45 at A and B, the mirror image (90 at A) is also counted twice
        if q < 0 and k * k % q == 0:
            r = -k * k // q
            a = (p + q - r) // 2
            if (p + q - r) % 2 == 0 and low <= a <= high:
                ans -= 2

        # 45 at B, here we count b
        p = -k - d      # a + b
        r = k + e       # b + c
        high = min((r - 1) // 2, p + X)     # b < c, a >= -X
        low = max(p // 2 + 1, r - X)        # a < b, c <= X
        if high >= low:
            ans += high - low + 1

print(ans)
print(time() - start)
