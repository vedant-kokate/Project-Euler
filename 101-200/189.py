
import time
from functools import cache

st = time.time()
@cache
def dp(cur_ups, cur_pos, last_ups, last_color):
    if cur_pos == 15:
        return 1
    if cur_pos == 2 * len(last_ups) + 1:
        return dp("", 0, cur_ups, "0")

    banned = {last_color}
    if cur_pos % 2 == 1:
        banned.add(last_ups[(cur_pos - 1) // 2])
    tot = 0
    for color in {"1","2","3"} - banned:
        if cur_pos % 2 == 0:
            tot += dp(cur_ups + color, cur_pos + 1, last_ups, color)
        else:
            tot += dp(cur_ups, cur_pos + 1, last_ups, color)
    return tot


tot = 0
for i in ("1", "2", "3"):
    tot += dp("", 0, i, "0")
print(tot)
print(time.time() - st, 's')
