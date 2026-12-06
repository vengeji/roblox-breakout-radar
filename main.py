import json
import math
import os

for name in os.listdir("/input"):
    rows = [row.values() for row in json.load(open("/input/" + name))["games"]]
    w = sorted((sum(d[-7:]) + 20) / (sum(d[:7]) + 20) for *_, d in rows)[len(rows) >> 1]
    best = []
    for i, *_, v, f, z, a, d in rows:
        if v < 25000 and w > 0.94:
            d = d[-a:]
            p = d[0]
            y = [math.log((p if x > 2.3 * (p + 9) else (p := x)) + 2) for x in d]
            m = len(y)
            q = 1 / (1 + (v + 50) / (f + 1) / (z + 2) / 3)
            t = sum((2 * j - m + 1) * x for j, x in enumerate(y)) / (m * m * m + 240)
            best.append((7800 - 700 * w - v / 14 - p - math.exp(sum(y) / m + t * (2.6 * m + 50 * (1 + q)) + 1.3 * (q + q / m / m - (max(d) > 1.4 * d[-1] + 9) - (a < 14 and d[0] > 1400)) + 3 * (w - 1) * (1 + 2 / m) - 0.4), i))
    best.sort()
    json.dump([i for x, i in best[:10] if x <= max(0, best[0][0])], open("/output/" + name[:-2] + "out", "w"))
