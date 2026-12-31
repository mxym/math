# A support-occupancy obstruction at rank 38: T + 12N ≥ 191

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station rank 38 over the field of seven elements, let T and N be the numbers of genuinely signed-unit **unoriented** 026 and 018 axes. Then

    T + 12N ≥ 191.

In particular the second entrance, with no genuine 018, requires **at least 191 genuine 026 axes**. Combine the new line with [T + 11N ≥ 182](../2026-12-31-global-024-four-banks/); it strengthens that bound for N < 9, not for all N. These are necessary counts, not an exclusion of the entrance.

## Two slacks sharing one point count

Let F be the number of Fano axes, p = F(F−1)/2. Let a,b count unordered pairs of absolute product 1,2 and h=c+d the pairs of absolute product 4, separated by whether the two blind sets are disjoint (c) or have five common points (d). Hence p=a+b+h. At every point x let t_x count the unsigned Fano supports containing it. Each support has 14 points, and [at most eight](../2026-12-24-rank38-eight-and-fiftysix/) contain any given point. In particular F≤54 by the [55 exclusion](../2026-12-29-fano54-binary/).

Use the [support intersections](../2026-12-28-rank38-fano55-and-no018-337/) 1,2,4,4. The first slack is

    M = Σ_x t_x(8−t_x)
      = 112F − (14F + 2a + 4b + 8h)
      = 2(a − F(F−50) − 2h) ≥ 0.

Let A be adjacency, J the all-ones matrix, and P=(3Id−A+J/9)/7 the orthogonal projector onto the −4 space. The second slack is R=63||Pt||². In the [unsigned support Gram](../2026-12-31-fano-fee-small-clique/) scaled by 63, the diagonal is 70 and the four off-diagonals are 7,−2,−20,16. For clarity these entries are independent of the size of the family: on a support column s, As is 4 on its support, 0 on the blind set, and 2 elsewhere. For a second support with overlap k and with u sites blind for the first, the Gram entry is 9k+18u−56, using (k,u)=(1,3),(2,2),(4,0),(4,2). Hence

    R = 70F + 2(7a − 2b − 20c + 16d) ≥ 0,
    9M + R = 972F − 20F² + 36(a+2d) − 72h.

By the [physical 026 count](../2026-12-31-fano-016-026-bank/), a+2d≤T. By the [four disjoint 024 sources](../2026-12-31-global-024-four-banks/) with the [original 55-term inequality](../2026-12-31-whole-026-fano-ordinary/),

    2399T + 18600F + 30223N ≥ 1049215 + 292(p−h).

These two inequalities hold simultaneously. They involve the actual same pairs, not independent optimal populations.

## The only small budgets

Suppose T+12N≤190. Then 0≤N≤15. In both bounds replace T by t₀=190−12N, which only weakens them. Put

    h₀ = max(0, p − floor((2399t₀+18600F+30223N−1049215)/292)),
    B = 972F − 20F² + 36t₀ − 72h₀.

We have h≥h₀ and 0≤9M+R≤B. Direct integer substitution for 0≤F≤54 leaves the following nonnegative entries; all other entries are negative.

| F | B at N=0 | N=1 | N=2 |
|---|---:|---:|---:|
| 48 | 0 | — | — |
| 49 | 184 | 40 | — |
| 50 | 184 | 112 | 40 |
| 51 | 144 | 72 | 0 |

Thus M≤20. Every entry of At is even by the single-support neighbor counts above. If some t_x is odd, each of the fourteen neighbors of x must see another odd point. No other point can cover more than two of those neighbors. At least eight points are odd, each contributing at least seven to M, impossible. All t_x are even. Each entry other than 0 or 8 now costs at least twelve, so **at most one point** has such an entry.

## Residues force a larger projection

Write r=14F mod 8 in {0,2,4,6}. Modulo 8, t is r times a single coordinate vector: take the exceptional point, or any point if r=0. The vector

    v = 63Pt = 9(3Id−A)t + 14F·1

is integral with ||v||²=63R. Modulo 72 the 84 nonneighbors, 14 neighbors, and the point itself have values 14F, 14F−9r, and 14F+27r respectively. Replacing each by its least absolute residue gives the following lower bounds, without any assumption about correlations between coordinates.

| F | r | lower bound on 63R | upper bound on 63B |
|---|---:|---:|---:|
| 48 | 0 | 57,024 | 0 |
| 49 | 6 | 100,944 | 11,592 |
| 50 | 4 | 37,440 | 11,592 |
| 51 | 2 | 11,664 | 9,072 |

All violate R≤B. This proves the claim. Run `python3 -IB verify.py` to check both tables and the count identities with integer arithmetic.
