from time import time
start = time()
M, N = 10000, 5000
MOD = 76543217
mem = {}
def ways(shape):
    # shape[i] = cells removed from row i, bottom row first
    if sum(shape) == 0:
        return 1
    if shape in mem:
        return mem[shape]

    ans = 0
    for i in range(len(shape)):
        above = shape[i + 1] if i + 1 < len(shape) else 0
        if shape[i] > above:  # row i can't become smaller than the row above it
            ans += ways(shape[:i] + (shape[i] - 1,) + shape[i + 1:])
    mem[shape] = ans
    return ans


def LC(m, n):
    # bottom m-n rows are full, top n rows lose n cells
    return ways((m,) * (m - n) + (m - n,) * n)


def get_square(m, s):
    centre_square_comb = 1
    current_square_comb = s
    count = 1
    for i in range(m):
        centre_square_comb *= pow(current_square_comb, count, MOD)
        centre_square_comb %= MOD

        current_square_comb -= 1
        count += 1

    count -= 2
    for i in range(m):
        centre_square_comb *= pow(current_square_comb, count, MOD)
        centre_square_comb %= MOD
        current_square_comb -= 1
        count -= 1

    return centre_square_comb

total_comb = 1
for i in range(1, M * M - (N * N) + 1):
    total_comb *= i
    total_comb %= MOD  


centre_square_comb = get_square(M - N, M * 2 - 1)
side_sqaure = get_square(M - N, (M - N) * 2 - 1)
ans = ans = total_comb * pow(centre_square_comb * side_sqaure * side_sqaure, -1, MOD) % MOD
print('ans =', ans)
# print('ans =', LC(M, N))
print(time() - start, 's')
