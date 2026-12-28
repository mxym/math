# A three-edge four-contact path spends two charged axis-and-isolate receipts

Zhang, Yongxian

Let P denote the number of unordered pairs of distinct ordinary 016 lines in a hypothetical Conway 99 graph whose four acute agreements induce a path of length three. This is a population bound, **not** the elimination of the path. It is independent of rank and palette.

In the following sum retain only actual integral fields Z of charge two and squared norm 34 which are unit (six +1 sites) or single-double (five +1 sites and one −2). These are fields, not quotient labels chosen independently of the graph. On the graph induced by the +1 sites let i(Z) be the number of isolated vertices and k(Z) the number of isolated edges (components K2). Then

    2P ≤ Σ_Z min(i(Z), 2k(Z)).

In particular, a charged field cannot finance more than two such paths. The only positive-shore graphs that can pay are listed below, with the maximum number of receipts in parentheses:

* Five positives: K2+3I (2) or 2K2+I (1).
* Six positives: K2+4I (2), 2K2+2I (2), or P3+K2+I (1).

**Proof.** Orient the two ordinary mothers f,g acutely and order their four common sites along the path as p—s—r—q, with p,r positive and s,q negative. Let F=f+g. The earlier [two-field path receipt](https://github.com/mxym/math/commit/9dc44e6ac8a7d34f10de0f54560532c0f7cc0738) proves that Z=d_s+d_q+F and W=d_p+d_r−F are actual charge-two, squared-norm-34 fields of the two allowed types, with product 3. In particular they are different; F has no opposition. We now keep track of just **one** of these two charges at a time, not an assumed inventory of jointly realizable charged pairs.

Z takes value +1 at s,q,p and zero at r. Its remaining positive sites t can only be private f- or g-positive sites: outside both mother nuclei the value is nonpositive, and a private negative cannot be positive. To have Z(t)=1 the private positive must avoid both s and q; it also avoids p, since it agrees in sign with p in the same ordinary mother, whose shore is independent. Therefore sp is an **isolated** positive edge and q is an isolated positive site in Z. The marked pole pair for Z is {s,q}, one end of sp and one isolate, since Z=d_s+d_q−(−F). The symmetric statement for W, by reversing both signs and the order of the path, gives isolated positive edge rq and isolated positive p, with pole pair {r,p}.

For a fixed actual Z its marked pole pairs form a matching, and a fixed pair recovers at most one unordered ordinary mother pair, by the [fixed-charged-field pole matching and inversion lemma](https://github.com/mxym/math/commit/0a1e62801283c94fd3bd1e9aa2b0afe29f01fc86), which explicitly allows the single-double case. Thus every receipt consumes a different isolated positive and a different vertex of an isolated positive edge. This gives the single-field bound and the displayed global inequality. The [positive-shore lemma](https://github.com/mxym/math/commit/cbfd4aebb19486ea87573c59a3dae6c10bb2feed) says its only possible components are I, K2 and P3; enumerating partitions of 5 and 6 gives the list.

**A single-double refinement.** Let x be the unique −2. For a paid path the point x is outside both mothers and sees both selected poles, by the coordinate formula above. Thus when evaluating the minimum one can replace i by the number of isolated positives adjacent to x and 2k by the number of positive K2 endpoints adjacent to x. In particular a five-positive K2+3I payment of multiplicity two forces x to be the **unique triangle cap** of this isolated positive edge. Otherwise each such field contributes at most one. The pure unit case has no x condition.

Run `python3 -IB verify.py` for the exact path roles, possible positive-shore sizes and the integer table.

## Stronger: each isolated edge pays at most once

Suppose two distinct paths using the same charged Z use its same positive isolated edge sp. They cannot choose the same pole on that edge, nor the same positive isolate, by the fixed-field pole matching. Write their selected pole pairs as {s,q} and {p,t}, with q,t distinct positive isolates of Z. Orient all four mothers to be positive at s and negative at p; their sums are

    F=f1+f2=d_s+d_q−Z ;     H=h1+h2=Z−d_p−d_t.

These formulas imply F(t)=−1, H(q)=1 (the isolates avoid the other poles). Also both f families are positive at q, and both h families negative at t. In particular one f (say f1) has f1(t)=−1 and one h (say h1) has h1(q)=1. Because the two mothers *within* either marked payment have no opposition, each such choice exists and is unique.

All four are distinct as unoriented lines. Indeed F−(−H)=F+H=d_s−d_p+d_q−d_t has norm 98: the sole edge among s,p,q,t is sp. With F²=H²=40 this gives F·H=9. Coincidence of any f and h would instead give at least 16+4+4−4=20 (or larger if both coincide), by the general absolute bound four between distinct ordinary lines. Opposite equality is ruled out by the agreed sign at s.

Now (F+H)·f1=7(f1(s)−f1(p)+f1(q)−f1(t))=28, and F·f1=16+4=20. The sum of the two products of f1 with h1,h2 is therefore 8. Both products must be exactly 4. The pair f1,h1 agrees on s,p,q,t, and hence on exactly these four sites with no opposition. But those four induce **just the single edge sp**. The unconditional one-edge obstruction is in the 28/32-site [literal one-edge proof](../2026-12-27-angle4-square-only/README.md) and its [3,600 input panels](../2026-12-27-016-no-star-edge/BLIND.md); see the explicit statement of which steps are unconditional in [the rectangle paper, counting slots](https://github.com/mxym/math/commit/033ae6b9). Only its physical ordinary/true-121 census is used, not the separate earlier no-026 stock estimate. This contradiction forbids two payments using the same positive isolated edge of Z.

Consequently the strongest single-field bound here is

    2P ≤ Σ_Z min(i(Z), k(Z)).

The five table entries above improve to **1,1 and 1,2,1** in their displayed order. Only a genuine 234 with positive graph 2K2+2I can receive two payments.

There is also a direct **actual 026** consequence. For a fixed signed genuine 026 y and a positive internal edge E used by a path receipt, [the labeled reflection](https://github.com/mxym/math/commit/0a1e62801283c94fd3bd1e9aa2b0afe29f01fc86) gives precisely Z=d_E−y. Its positive isolated edge in our notation is that same E. Thus E is used at most once for this y; similarly for each edge of the negative shore by reversal. The earlier rectangle inverse ensures that paths are counted once as genuine unoriented y receipts. For e(y) the number of internal edges on either one shore,

    P ≤ Σ_y e(y) = E026.

This is an actual matching of path receipts on the two internal-edge sets of each field, not an average over fields. It does not say that paths never occur.
