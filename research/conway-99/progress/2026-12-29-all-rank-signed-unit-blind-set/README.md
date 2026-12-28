# A subset inequality for the entire blind graph of any balanced signed-unit field

Zhang, Yongxian

Let A be the adjacency matrix of a putative strongly regular graph (99,14,1,2), so A²=12I−A+2J. There is no assumption on modular rank, available markings, or the origin of the field. Suppose F=1_P−1_N is a genuine signed-unit field satisfying AF=−4F, with two disjoint shores of size s. A vertex outside P∪N has the same number h of neighbors on each shore. The **blind graph** is the induced graph on the exterior vertices with h=0.

Write e for the number of physical internal edges on **one** shore (both have the same number), and W for the sum of binom(deg_internal,2) over **both** shores. For any t-vertex subset B of the blind graph, write b for its induced edge count, w for the sum of binom(deg_B,2) over B, and d for the number of physical edges from B to blind vertices outside B. Then

    9e + W + 3b + w + d ≤ s(s−7) + t(t+13−2s).                     (1)

Both same-shore and blind-subset wedge counts are unordered. In fact the difference of the two sides of (1) is the sum of the explicit per-vertex slacks below. This applies even if h is greater than two.

**Total excess height budget.** Write E for the exterior of both shores. A positive vertex of positive degree l has 4+l negative neighbors; the sign-reversed statement holds at negative vertices. Counting the same cross edges from the two shores gives e(P)=e(N)=e. Count unordered positive pairs with a common neighbor. The graph contributes 2 binom(s,2)−e, while centers in P contribute W_P, and centers in N contribute Σ binom(4+l,2)=6s+8e+W_N. Thus

    Σ_{v∈E} binom(h_v,2) = s(s−7)−9e−W.

**The subset price.** Put u_v=max(0,h_v−1) for v∈E. Every neighbor of a blind vertex x is exterior, and A²1_P at x is 2s. Since A1_P=h on E and all degrees are 14, its neighbors' u-values sum to 2s−14 plus the number of blind neighbors of x. Summed over B, this is t(2s−14)+2b+d. For v∈E outside B let m_v be its count of neighbors in B; sites in B have zero u and zero binom(h,2). The sum just obtained equals Σ_{v∈E outside B} m_v u_v. Meanwhile

    Σ_{v∈E outside B} binom(m_v,2)=2 binom(t,2)−b−w,

by counting pairs in B with a common neighbor, subtracting the common neighbors inside B. All neighbors of B are exterior. For each v,

    binom(h,2)+binom(m,2)−m u = (u−m)(u−m+1)/2 ≥ 0.

Here binom(h,2)=binom(u+1,2) also at h=0, and the product of consecutive integers is nonnegative. Sum and rearrange to get (1). Equality requires u=m or u=m−1 at every exterior vertex outside B.

**Consequences, as statements about the induced blind graph only.**
* A blind square requires 9e+W+d ≤ s²−15s+52. Even a square with a chord could not evade this bound (and λ=1 already forbids a chord). Hence no blind square for a genuine Fano (s=7), ordinary 016 (s=8), or true 018 (s=9), nor for true 020 or 022 with e≥1, 024 with e≥2, 026 with e≥3, or 028 with e≥5.
* In general any k-cycle in the blind graph requires 9e+W+d ≤ s(s−7)+k(k+9−2s). Chords make the left side strictly larger. At equality zero with e=W=0 the cycle has no chords or outgoing blind edges. Non-blind exterior neighbors are not excluded.
* For true 018 there are no blind cycles of length four or five. Every blind triangle or blind six-cycle must induce an entire connected component. For ordinary 016, all blind triangles, squares and pentagons are impossible. For a genuine Fano even a single blind edge is impossible, taking t=2,b=1,w=0.
* For true 020 with e=0, every blind pentagon and every blind six-cycle must be an isolated component; if e>0 neither cycle can occur.

The C4 specialization, including the genuine 018 blind-square exclusion, was already proved in [the all-rank blind square result](../2026-12-26-all-rank-020-blind-squares/README.md). The new statement here is the uniform bound for **all** blind subsets (including the C5 and isolated-component consequences). The [earlier ordinary-only blind square argument](https://github.com/mxym/math/commit/ca85db483618239cd55dac19cf9c6de7b5de842d) does not assume (1). These are necessary restrictions, not a proof that any of the fields, or the whole graph, cannot exist. Run `python3 -IB verify.py` for independent integer checks of the local slack and examples.
