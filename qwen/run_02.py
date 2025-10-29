# run_02.py -- Qwen attempt 2 (incorrect)
# Dynamic programming but forgets to consider distributing remaining budget to the right subinterval when pairing.
import sys
sys.setrecursionlimit(10000)
data = sys.stdin.read().split()
n = int(data[0]); M = int(data[1])
h = [0] + list(map(int, data[2:]))
from functools import lru_cache
@lru_cache(None)
def dp(l,r,t):
    if l>=r or t<0: return 0
    res = dp(l+1,r,t)
    for j in range(l+1, r+1):
        for b in range(t+1):
            # spend b on endpoints, but ignore distributing t-b to right interval (bug)
            best_pair = 0
            for x in range(b+1):
                cur = min(h[l]+x, h[j]+(b-x))*(j-l)
                if cur>best_pair: best_pair=cur
            inside = dp(l+1,j-1,t-b)
            res = max(res, inside + best_pair)
    return res
print(dp(1,n,M))
