# idea.md

## Initial spark
I wanted a problem that mixes a classic Catalan-style DP for **non-crossing matchings** (which often appears in bracket matching / polygon triangulation problems) with a **global resource allocation** (knapsack-like) twist. The combination produces a problem that's familiar yet nontrivial: you must decide which pairs to match and how to spend a limited global resource among chosen pairs.

## Core idea
- The base combinatorial structure is selecting non-crossing pairs `(i, j)` on a line. Without increments, it's the classical maximum-weight non-crossing matching and can be solved with interval DP.
- To add challenge, give the player `M` unit increments to increase heights. Each increment increases the eventual profit of bridges that use that position. The decision of where to place increments couples with matching choices.
- This creates a layered DP: an interval DP producing arrays (one value per budget used), combining as a convolution/knapsack across subintervals and pairings.

## Rejected variants
- Allowing increments **during** construction (i.e., after some bridges built) made modeling much more stateful — rejected for complexity and clarity.
- Restricting increments to at most one per position simplified the resource dimension too much and made the problem less interesting.
- Allowing bridges to partially overlap (but not fully cross) became messy and lost the elegant interval DP structure.

## Final formulation rationale
- Keep non-crossing constraint to use clean interval DP (like polygon triangulation / non-crossing matching).
- Allow unlimited increments per position but cap the total to `M` — this yields a global knapsack constraint that must be split between subproblems.
- Chosen `n ≤ 40`, `M ≤ 40` balance tractability and algorithmic thinking required (optimal DP with budgets and interval decomposition).

The result is a problem that tests DP over intervals, resource distribution, and careful implementation/optimizations.

