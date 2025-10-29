# solution.md

## Overview

This is an interval DP combined with resource (budget) distribution. For every interval `[l, r]` we compute an array `dp[l][r][t]` (for `0 ≤ t ≤ M`) — the maximum profit obtainable inside `[l, r]` when we may use at most `t` increments within this interval. The final answer is `dp[1][n][M]`.

## Transitions

For an interval `[l, r]`:

1. **Skip position `l`**: we may leave `l` unmatched. Then `dp[l][r][t]` can take `dp[l+1][r][t]`.

2. **Pair `l` with some `j` (l < j ≤ r)**: If we pair `l` with `j`, then:
   - Choose how many increments `s` (≥0) to spend **on the pair endpoints combined**. These increments will be used to increase the heights of `l` and `j` (we can split them arbitrarily between the two endpoints, but only the *minimum* of the two heights matters for the profit of the bridge).
   - Also allocate budgets to the inner interval `[l+1, j-1]` and the right interval `[j+1, r]`. If we use `a` increments inside `[l+1, j-1]`, `b` increments for the pair endpoints (the `s` above), and `c` increments inside `[j+1, r]`, total `a + b + c ≤ t`.
   - Profit contribution from the pair is `min(h[l]+x, h[j]+(b-x)) * (j - l)`, where `0 ≤ x ≤ b` is how many of the `b` increments we give to `l` (and the remainder to `j`). For maximizing `min(...)` we can equivalently consider increasing only the smaller endpoint until it meets the other endpoint, then spread further increments equally (but since profit uses the min, extra increments beyond equalizing the smaller endpoint increase the min only if both endpoints are increased — which requires investing increments in both; for enumeration we simply try all splits `x`).

Because `M` is small (≤ 40) and `n` ≤ 40, this 3-way distribution can be implemented by enumerating budget splits. The complexity is roughly `O(n^3 * M^2)` in the straightforward implementation, but with memoization and pruning it fits within the provided limits for the stated constraints.

## Complexity

Let `N = n`, `B = M`. The DP considers intervals `(N^2)` and for each interval iterates over `j` (another factor `N`) and over budgets (factors up to `B^2` in naive splitting). With the chosen constraints (N,B ≤ 40) and an efficient implementation in Python with pruning, this is acceptable for contest time limits.

## Correctness

The interval DP enumerates all non-crossing matchings by either skipping `l` or pairing `l` with `j` and recursively solving inside/outside intervals. The budget splits enumerate all possible distributions of the `M` increments across subproblems and endpoints, so the optimal allocation is found.
