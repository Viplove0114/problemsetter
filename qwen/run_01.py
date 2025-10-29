# run_01.py -- Qwen attempt 1 (incorrect)
# Strategy: greedily pair nearest high heights; doesn't consider global budget distribution.
import sys
data = sys.stdin.read().split()
n = int(data[0]); M = int(data[1])
h = list(map(int, data[2:]))
# naive greedy: spend all M on position with max distance-weighted potential, then select non-crossing pairs greedily
best = 0
# put all increments on one position (best candidate) and choose bridges greedily
for pos in range(n):
    h2 = h[:]
    h2[pos] += M
    used = [False]*n
    total = 0
    pairs = []
    for i in range(n):
        if used[i]: continue
        # find best j > i
        bestj = -1; bestval = 0
        for j in range(i+1, n):
            if used[j]: continue
            val = min(h2[i], h2[j]) * (j - i)
            if val > bestval:
                bestval = val; bestj = j
        if bestj != -1:
            total += bestval
            used[i] = used[bestj] = True
    if total > best: best = total
print(best)
