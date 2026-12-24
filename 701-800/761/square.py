from math import sqrt

# Square from -1 to 1, side 2, centre (0, 0).
# Swimmer has zigzagged up to (0, p), runner is at (0, -1) and goes clockwise.
# (anticlockwise is the mirror image: left wall instead of right)


def right(p, x):
    # land on the right wall, x below (1, p)
    runner = 6 - p + x          # (0, -1) round to (1, p) is 1 + 2 + 2 + (1 - p)
    swimmer = sqrt(1 + x * x)
    return runner / swimmer


def up(p, x):
    # land on the top wall, x to the right of (0, 1)
    runner = 4 + x
    swimmer = sqrt((1 - p) ** 2 + x * x)
    return runner / swimmer


def best(wall, p):
    # inner search: tilt x that forces the highest runner speed
    lo, hi = 0.0, 1.0
    for _ in range(100):
        a = lo + (hi - lo) / 3
        b = hi - (hi - lo) / 3
        if wall(p, a) < wall(p, b):
            lo = a
        else:
            hi = b
    return wall(p, (lo + hi) / 2)


# outer search: going up makes right worse and up better, find where they meet
lo, hi = 0.0, 0.9
for _ in range(100):
    p = (lo + hi) / 2
    if best(right, p) > best(up, p):
        lo = p
    else:
        hi = p

answer = round(best(up, p), 8)
print(answer, answer == 5.78859314)
