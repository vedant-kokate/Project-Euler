from time import time
start_time = time()
LIMIT = 10**6
primes = [True] * LIMIT

def count(p):
    max_m = (p * p + 9) // 6
    min_m = (p * p + 13) // 8
    return 2*(max_m - min_m)

tot = 0
for i in range(2, LIMIT):
    if primes[i]:
        tot += count(i)
        for j in range(i * i, LIMIT, i):
            primes[j] = False

print(tot)
print(f"Time taken: {time() - start_time:.2f}s")