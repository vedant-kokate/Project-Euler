from math import sqrt

# Regular hexagon, side 1, perimeter 6, centre (0, 0).
# Swimmer has zigzagged up to (0, p), runner is opposite and goes clockwise.
# (anticlockwise is the mirror image)
H = sqrt(3) / 2                 # centre to the middle of a side

# Each wall is (runner, swimmer) distance to the point straight across from (0, p)

# Way 1: flat side on top, runner waits at the middle of the bottom side
flat = [
    lambda p: (3, H - p),               # top
    lambda p: (4 - H * p, H - p / 2),   # upper slanted
    lambda p: (5 - H * p, H + p / 2),   # lower slanted
]

# Way 2: corner on top, runner waits at the bottom corner
corner = [
    lambda p: (3.5 - p / 2, H - H * p),  # slanted wall just past the top corner
    lambda p: (4.5 - p, H),              # vertical wall
]


def best(wall, p):
    # inner search: tilt x along the wall that forces the highest runner speed
    runner, swimmer = wall(p)

    def speed(x):
        return (runner + x) / sqrt(swimmer ** 2 + x * x)

    lo, hi = 0.0, 0.5
    for _ in range(100):
        a = lo + (hi - lo) / 3
        b = hi - (hi - lo) / 3
        if speed(a) < speed(b):
            lo = a
        else:
            hi = b
    return speed((lo + hi) / 2)


def solve(walls):
    # outer search: going up makes the last wall worse and the others better
    lo, hi = 0.0, 0.5
    for _ in range(100):
        p = (lo + hi) / 2
        if best(walls[-1], p) > max(best(w, p) for w in walls[:-1]):
            lo = p
        else:
            hi = p
    return p, best(walls[-1], p)


if __name__ == "__main__":
    # the runner picks where to wait, so the lower speed counts
    print(round(min(solve(flat)[1], solve(corner)[1]), 8))
