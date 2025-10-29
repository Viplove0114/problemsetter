#!/usr/bin/env python3
# Brute-force solution for small n (n <= 12). Enumerates all non-crossing matchings (via recursion)
# and all distributions of increments (combinatorial partitions).
import sys
from itertools import product

def all_matchings(n):
    # generate all non-crossing matchings as sets of pairs using recursive decomposition
    res = []
    def rec(l, r, cur):
        if l > r:
            res.append(cur.copy())
            return
        # skip l
        rec(l+1, r, cur)
        # pair l with some j
        for j in range(l+1, r+1):
            cur.append((l,j))
            rec(l+1, j-1, cur)
            rec(j+1, r, cur)
            cur.pop()
            # after pairing with j, don't continue pairing l with other j's in same branch
            break
    # The above simple recursion generates some but not all; instead use full recursion:
    res = []
    def rec2(i, used, cur):
        if i > n:
            res.append(cur.copy())
            return
        if used[i]:
            rec2(i+1, used, cur)
        else:
            # option: leave i unmatched
            rec2(i+1, used, cur)
            # try pairing i with j
            for j in range(i+1, n+1):
                if not used[j]:
                    # check if pairing (i,j) crosses existing pairs
                    ok = True
                    for (a,b) in cur:
                        if a < i < b < j or i < a < j < b:
                            ok = False; break
                    if not ok: continue
                    used[i] = used[j] = True
                    cur.append((i,j))
                    rec2(i+1, used, cur)
                    cur.pop()
                    used[i] = used[j] = False
    used = [False] * (n+1)
    rec2(1, used, [])
    # remove duplicates (as sets) by canonical representation
    uniq = []
    seen = set()
    for s in res:
        key = tuple(sorted(s))
        if key not in seen:
            seen.add(key); uniq.append(list(s))
    return uniq

def brute(n, M, h):
    best = 0
    matchings = all_matchings(n)
    # enumerate all distributions of M increments among n positions (stars and bars)
    # For small n and M only
    def gen_distrib(n, M):
        if n == 1:
            yield (M,)
            return
        for x in range(M+1):
            for tail in gen_distrib(n-1, M-x):
                yield (x,) + tail
    for dist in gen_distrib(n, M):
        h2 = [0] + [h[i] + dist[i-1] for i in range(1, n+1)]
        for matching in matchings:
            tot = 0
            ok = True
            # matching is non-crossing by construction
            for (i,j) in matching:
                tot += min(h2[i], h2[j]) * (j - i)
            if tot > best: best = tot
    return best

if __name__ == "__main__":
    data = sys.stdin.read().strip().split()
    it = iter(data)
    n = int(next(it)); M = int(next(it))
    h = [0] + [int(next(it)) for _ in range(n)]
    if n > 12:
        print("NA")
    else:
        print(brute(n,M,h))
