from time import time
start = time()
N = 10**7         


store = {1:9, 3:3, 7:7, 9:1}
def get_m(p):
    if p == 2 or p == 5:
        return 0
    return (store[p%10] * p + 1)//10
    


ans = 0
is_prime = [True] * N
for i in range(2, N):
    if is_prime[i]:
        m = get_m(i)
        ans += m
        for j in range(i*i, N, i):
            is_prime[j] = False
print(ans)
print(time() - start)
