import time
from functools import cache

st = time.time()

W, H = 32, 10

@cache
def dp(pos, last_wall, curr_wall,  h):
    global mem
    if h == H: return 1
    if pos > W: return 0

    total = 0
    for new_pos in (pos + 2, pos + 3):
        if new_pos > W: continue
        if new_pos == W:
            total += dp(0, curr_wall | (1<<new_pos), 0, h + 1)
            continue

        if (1 << new_pos) & last_wall: continue
        total += dp(new_pos, last_wall, curr_wall | (1<<new_pos), h )
    return total

print(dp(0, 0, 0, 0))
print(f"IN {round(time.time()-st, 2)} seconds")




