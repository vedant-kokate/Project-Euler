from time import time
start_time = time()
LIMIT = 5000

def generate_points():
    s = 290797
    t = []
    lines = []
    while len(lines) < LIMIT:
        s = (s * s) % 50515093
        t.append(s % 500)
        if len(t) % 4 == 0:
            lines.append((t[-4],t[-3],t[-2],t[-1]))
    return lines

def intersec_point(line1, line2):
    x1,y1,x2,y2 = line1
    x3,y3,x4,y4 = line2
    d = (x2-x1)*(y4-y3) - (y2-y1)*(x4-x3)
    if d == 0: return None

    t = ((x3-x1)*(y4-y3) - (y3-y1)*(x4-x3))/d
    u = ((x3-x1)*(y2-y1) - (y3-y1)*(x2-x1))/d
    if not(0 < t < 1 and 0 < u < 1): return None

    xi = round(x1 + t * (x2-x1), 10)
    yi = round(y1 + t * (y2-y1), 10)

    return (xi, yi)

    
lines = generate_points()

dist_points = {}
for i in range(LIMIT):
    for j in range(i + 1, LIMIT):
        intr_point = intersec_point(lines[i], lines[j])
        if intr_point:
            dist_points[intr_point] = True

print(len(dist_points))
print(f"Time taken: {time() - start_time:.2f}s")



