#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10000)

def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it)); M = int(next(it))
    h = [0] + [int(next(it)) for _ in range(n)]

    # dp memo: key (l, r) -> list of length M+1 giving best profit using t increments inside [l,r]
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def dp_lr(l, r):
        # returns list res where res[t] = best profit in [l,r] using at most t increments
        if l >= r:
            return [0] * (M + 1)
        # initialize with skipping l: dp[l+1][r]
        res = dp_lr(l+1, r)[:]  # copy list
        # try pairing l with some j
        for j in range(l+1, r+1):
            left_inside = dp_lr(l+1, j-1)
            right = dp_lr(j+1, r)
            dist = j - l
            # Precompute base heights
            hl = h[l]; hr = h[j]
            # For budget total t, we need to split as: a (inside left), b (for pair endpoints), c (right)
            # We'll enumerate a in [0..M], c in [0..M-a], and b = t - a - c
            # More efficiently: for each possible a and c we can combine arrays
            # Loop over budgets a and c first and then b implicitly by remaining budget
            # But must consider distributing b to endpoints too -> inner loop x in [0..b]
            # We do nested loops but with small M (<=40).
            for a in range(M + 1):
                val_left = left_inside[a]
                # If left_inside[a] is small, still must consider c and b
                for c in range(M - a + 1):
                    val_right = right[c]
                    used_ac = a + c
                    # remaining budget for pair endpoints: up to M - used_ac
                    max_b = M - used_ac
                    # For each possible b (increments for endpoints)
                    for b in range(max_b + 1):
                        t_total = used_ac + b
                        # distribute b between l and j: x to l, b-x to j
                        best_pair = 0
                        # We can reason: only min matters. To maximize min(hl+x, hr+(b-x)) we should consider x in [0..b]
                        # Try all x
                        # small optimization: if hl + b <= hr then best_pair = (hl + b) * dist (give all to l)
                        # elif hr + b <= hl: give all to j
                        if hl + b <= hr:
                            best_pair = (hl + b) * dist
                        elif hr + b <= hl:
                            best_pair = (hr + b) * dist
                        else:
                            # otherwise we can at least equalize them
                            # the maximum min is min(hl + x, hr + b - x) and occurs when they are as close as possible
                            # optimal x is when hl + x == hr + b - x => x = (hr + b - hl) / 2
                            # but x must be integer; try floor/ceil around that
                            opt = (hr + b - hl) / 2.0
                            for dx in (-1, 0, 1):
                                x = int(opt + dx)
                                if 0 <= x <= b:
                                    cur = min(hl + x, hr + (b - x)) * dist
                                    if cur > best_pair:
                                        best_pair = cur
                            # fallback full sweep if needed (b small)
                            if best_pair == 0:
                                for x in range(b + 1):
                                    cur = min(hl + x, hr + (b - x)) * dist
                                    if cur > best_pair:
                                        best_pair = cur
                        total = val_left + best_pair + val_right
                        if total > res[t_total]:
                            res[t_total] = total
        # make res non-decreasing wrt budget (using more budget should not make it worse)
        for t in range(1, M + 1):
            if res[t] < res[t-1]:
                res[t] = res[t-1]
        return res

    ans = dp_lr(1, n)[M]
    print(ans)

if __name__ == "__main__":
    solve()
