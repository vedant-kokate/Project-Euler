from math import acos, pi, sqrt

# Circle, centre (0, 0), radius 1.
# Swimmer has zigzagged up to (0, p), runner is opposite at (0, -1).
# Swimmer goes right to (sqrt(1 - p^2), p), runner goes the long way round.


def speed(p):
    runner = pi + acos(p)       # half circle to (0, 1), then the extra arc
    swimmer = sqrt(1 - p * p)
    return runner / swimmer


# speed falls and then rises, so close in on the lowest point
lo, hi = 0.0, 0.99
for _ in range(100):
    a = lo + (hi - lo) / 3
    b = hi - (hi - lo) / 3
    if speed(a) > speed(b):
        lo = a                  # still falling, minimum is to the right of a
    else:
        hi = b

answer = round(speed((lo + hi) / 2), 8)
print(answer, answer == 4.60333885)
