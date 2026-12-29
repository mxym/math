# Two positive edges of a genuine 125 balanced against an orthogonal 022

Zhang, Yongxian.

Let a be a genuine charge-one cost-25 field and y a genuine neutral cost-22 field, with a·y=0. Costs are squared Euclidean norms; every charge-q integral field has coordinate sum −11q. Write D_S=Σ_{s∈S}(3I−A)e_s, so D_S²=21|S|+2|S|²−14e(S), and D_S·v=7Σ_S v+2q|S|. No rank or palette hypothesis is needed for the following three statements.

1. Each oriented shore of y contains **at most three** of the seven positive sites of a. Indeed, on either shore the common positive sites S are independent, by [the one-edge orthogonal-022 rule](https://github.com/mxym/math/commit/e6023ca0a692e179b437f4d70831672523186c1c). Orient y positive there. For four of the sites the field D_S−a−y has charge 3, cost 116+47−2·64=35, and value +1 at every s∈S. But its coordinate sum is −33, so its defect Σ_v u(v)(u(v)+1)/2 is (35−33)/2=1, not at least four.

2. If the negative shore of a and a fixed shore of y have at least three common sites, their intersection is independent. Orient y negative there. On any triple S of such sites a+y+D_S has charge 4, cost 47+81−14e(S)+2·(−36)=56−14e(S). Even one edge makes this less than the absolute coordinate sum 44. Any edge in an intersection of size ≥3 lies in such a triple.

3. Suppose a has two positive edges. They are a matching with distinct endpoints X, and the [four-endpoint mate](../2026-12-28-125-four-endpoint-fiber/README.md) b=D_X−a is a genuine 341 with positive shore exactly X. Then **|Σ_X y|≤1**. By the one-edge rule, each edge individually contributes at most 1 for either orientation. If their total were 2, each edge would have entries +1,0. At the two distinct zero endpoints b−y takes value +1. But b−y has charge 3, cost 41+22−2·7·2=35 (use a·y=0), with defect 1. This is impossible. Reverse y for the lower bound.

**Five-splitting consequence, allowing positive-edge 230s.** On the rank-38 second-entrance four-family support 026,337,125,230, consider a [fivefold marked sum](https://github.com/mxym/math/commit/88a79da136b3272e9d5fb6bf2cf1aed84280284a) z and its common a=z−D_T. All (δ_i±δ_j)/2 are genuine 022 axes perpendicular to a. In the two-edge case put s_i=Σ_X δ_i(v). For every i≠j, |s_i|+|s_j|≤2 by (3). All five integers s_i have the same parity, since each δ_i(v)≡z(v) mod 2. Thus s belongs to the 43-element set: zero, one of the ten signed coordinate vectors ±2e_i, or one of the 32 sign words. The per-edge sum also belongs to these same 43 types, by the previous one-edge rule and the same parity argument. If both edges have sign-word sums those words differ in at least four coordinates. If both have nonzero sparse sums, these must be opposites in the same coordinate; a sparse sum next to a sign-word sum has sign opposite to that word in its special coordinate.

These are necessary conditions, not exclusions of the three open zero-singleton populations. Run `python3 -IB verify.py` for literal integer checks.
