# A diagonal correction for two Fano frames: T + 11N ≥ 197

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), let F,T,N count the genuine unoriented 014 (Fano), 026 and 018 axes respectively. Let h count the unordered pairs of distinct Fano axes of absolute product four. We prove

    34311 T ≥ 6535 F² − 190005 F + 20130 h                  (all ranks),
    58310682 T + 608388990 N ≥ 11458548150                 (rank 38).

Consequently **T+11N ≥ 197** at station rank 38. In particular the no-018 entrance requires at least 197 true 026 axes. This strengthens both [the four-source bound](../2026-12-31-global-024-four-banks/) and [the support-occupancy bound](../2026-12-31-rank38-support-occupancy-191/). The first inequality is independent of the second entrance and uses no station-rank restriction. Neither claim is nonexistence of the graph.

## Signed and unsigned frames

Use the graph adjacency A, the all-ones matrix J, and the real orthogonal projector P=(27I+J−9A)/63 onto the 44-dimensional −4 eigenspace. Choose one signed vector f_i per Fano axis and put s_i=|f_i| (ordinary support indicator). Let t=Σs_i and let w count, at each point, the Fano blind sets containing it. Use the [physical intersection table](../2026-12-28-rank38-fano55-and-no018-337/) with the [all-rank nonorthogonality theorem](../2026-12-24-no-orthogonal-fano/). Write a,b,c,d for the unordered pair counts in this order; p=a+b+c+d=F(F−1)/2 and h=c+d.

| Pair | absolute signed product | support overlap | support of i in blind set of j | 63 s_iᵀ P s_j | absolute f_iᵀ P s_j |
|---|---:|---:|---:|---:|---:|
| a | 1 | 1 | 3 | 7 | 1 |
| b | 2 | 2 | 2 | −2 | 0 |
| c | 4 | 4 | 0 | −20 | 0 |
| d | 4 | 4 | 2 | 16 | 0 |

Indeed, for each support its neighbor count is 4 on the support, 0 on its blind set, 2 elsewhere. This proves At=2F·1+2t−2w and gives the fifth column as 9 times the overlap plus 18 times the fourth column minus 56. The diagonal value is 70. Since P f_i=f_i, the final column counts the absolute signed balance on the common sites. At products two and four, one has respectively one or two of each sign, by [the two-Fano endpoint table](../2026-12-30-fano-anypair-native/); the diagonal balance is zero.

Define X and Y to be the sums of the rank-one orthogonal projectors onto the lines f_i and P s_i, respectively, each centered by subtracting (F/44)P:

    X = Σ f_i f_iᵀ / 14 − (F/44)P,
    Y = Σ (P s_i)(P s_i)ᵀ · 63/70 − (F/44)P.

Use the Frobenius inner product. Squaring entries of the three pair tables, counting off-diagonal entries twice, gives

    x = ||X||² = F − F²/44 + (4p−3a+12h)/98,
    y = ||Y||² = F − F²/44 + (4p+45a+396h−144d)/2450,
    z = ⟨X,Y⟩  = 9a/70 − F²/44.

Also put R=63||Pt||²=2F(36−F)+18a+72d−36h. The projection of t into the +3 eigenspace, denoted u, therefore satisfies

    ||u||² = 14F + 4p − 2a + 4h − (14F)²/99 − R/63.

Here the first four terms count ||t||² by support intersection, and the constant eigenspace has been removed.

## The correction

For the coordinate vector e_j put B_j=(P e_j)(P e_j)ᵀ. For any symmetric M=PMP one has ⟨M,B_j⟩=M_jj. The Gram matrix of the B_j is the entrywise square of P, i.e.

    (783I + J + 63A)/3969.

On the +3 space it is the scalar 972/3969. Thus for every such M,

    ||M||² ≥ (3969/972) ||projection of diag(M) onto the +3 space||².

To see this directly take v to be that projection and apply Cauchy–Schwarz to M and Σv_j B_j. The squared norm of the latter is (972/3969)||v||², and their inner product is ||v||². The zero case needs no division.

Up to constants, diag(X)=t/14. The values of 63P s_i on its support, blind set and remaining sites are 5,14,−4. Hence up to constants diag(Y)=(9t+180w)/4410=(21t−10At)/490. Its +3 projection is −9u/490. For M=3X+4Y the projected diagonal is consequently (69/490)u. Keeping its contribution gives a nonnegative slack

    Q = 9x + 16y + 24z − (3969/972)(69/490)² ||u||² ≥ 0.

The useful cancellation is

    34300 Q + (14151/2)R
      = 7(−6535F² + 190005F + 34311(a+2d) − 20130h).

This identity is polynomial in the four original pair counts and F. The [rank-free nonoverlapping 026 theorem](../2026-12-31-fano-016-026-bank/) gives a+2d≤T. Both slacks are nonnegative, proving the first bound.

## Rank-38 feedback

The [four disjoint physical 024 sources](../2026-12-31-global-024-four-banks/) and [55-term original inventory](../2026-12-31-whole-026-fano-ordinary/) give

    2399T + 18600F + 30223N ≥ 1049215 + 292(p−h).

Multiply this by 20130 and the first bound by 292 to eliminate h. The result is

    58310682 T + 608388990 N ≥ 4847200 F² − 432838440 F + 21120697950.

The quadratic takes its minimum over integral F at 45. Since 608388990 < 11·58310682, division by 58310682 followed by upward rounding proves T+11N≥197. This is not a claim that any boundary count is attained.

Run `python3 -IB verify.py` for exact coefficient, projection and rounding checks. No enumeration of numerical relaxations is used.
