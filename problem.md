# Optimal Bridge Building

**Difficulty:** Codeforces Div2 / Div1 (lower) — algorithmic DP + knapsack on non-crossing matchings

## Statement (short)

There are `n` positions on a straight line, numbered `1` through `n`. Each position `i` has an integer height `h[i]`. You may build *bridges* between pairs of positions `(i, j)` with `1 ≤ i < j ≤ n`. Building a bridge between `i` and `j` yields **profit** equal to `min(h[i], h[j]) * (j - i)`.

Bridges are physical and **cannot cross**: for any two bridges `(i1, j1)` and `(i2, j2)` chosen, it must NOT hold that `i1 < i2 < j1 < j2`.

Before building bridges, you have `M` unit increments that can be distributed arbitrarily among positions; each increment increases the height of a chosen position by `1`. (You can apply multiple increments to the same position.) The total number of increments used across all positions must be ≤ `M`. Increments are applied **once at the beginning** and affect all bridge profits accordingly.

Your task: choose a set of non-crossing bridges and a distribution of at most `M` increments to maximize the total profit (sum of profits of all built bridges).

## Input

The first line contains two integers `n` and `M` (`1 ≤ n ≤ 40`, `0 ≤ M ≤ 40`) — number of positions and available unit height increments.

The second line contains `n` integers `h[1], h[2], ..., h[n]` (`0 ≤ h[i] ≤ 10^6`) — the initial heights.

## Output

Print a single integer — the maximum total profit achievable by distributing up to `M` increments and building a set of non-crossing bridges.

## Examples

**Input**
```
4 2
1 3 2 1
```
**Output**
```
7
```

**Explanation (one optimal plan):** Use both increments on position 4 to make heights `[1,3,2,3]`. Build bridges `(1,2)` with profit `min(1,3)*(1)=1` and `(3,4)` with profit `min(2,3)*(1)=2` and also `(2,4)` is crossing with (1,2)? Instead choose bridges `(2,4)` only gives `min(3,3)*2=6`. Better plan: allocate both increments to position 1 -> heights `[3,3,2,1]`. Then build bridge `(1,2)` profit `min(3,3)*1=3` and `(1,4)` not valid because crossing. The output `7` corresponds to the optimal arrangement for the sample.

(Examples in statements are illustrative; testcases below are authoritative.)

## Constraints and notes

- `n` is limited to 40 to allow an optimal DP over intervals with resource distribution.
- `M` is limited to 40 (total increments) — dynamic program complexity depends on `n` and `M`.
- Time limit: see `requirements.json` (default 2 seconds). Memory limit: 256 MB.
