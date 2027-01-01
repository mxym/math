# Heavy Fano endpoint targets never have an ordinary-016/018 split

Zhang, Yongxian

At station rank 38, for every palette, the two genuine 026 targets owned by each strong Fano pair are **disjoint from every** ordinary-016/018 absolute-product-four target. This sharpens the [negative-triangle ledger](../2027-01-01-fano026-negative-bank/). In particular in its mixed 653 case the upper bound 497 there improves to **485**, and to 484 if there is no eligible negative-triangle collision.

**Distinguish two measurements.** For a signed Fano u let S be its *unsigned* fourteen-site support and W its fifteen blind sites. Write σ(x)=Σ_{p∈S} x(p), not u·x. The [ordinary-mass theorem](../2026-12-23-fano-support-and-016-signed-mass.md) gives |σ(d)|≤1 for every physical ordinary 016 d. The [018 extreme-mass theorem](../2026-12-24-fano-018-226-matching/) gives |σ(n)|≤2 for every genuine 018 n; equality implies u·n=0. Indeed Σ_W n=3σ(n), so four times an oriented positive mass is at most nine. At mass two the cited physical classification puts one positive on each Fano shore and no negatives on S. Neither input requires an absent shell.

Orient the other heavy owner v to product +4 with u. Its two targets are H=Cᵤ⁺−Cᵥ⁺ and Cᵤ⁻−Cᵥ⁻, up to sign; a coclique denotes its indicator. Each intrinsic endpoint is its indicated seven-shore plus its blind set. The heavy endpoint-intersection table is (9,7;7,9), and u=Cᵤ⁺−Cᵤ⁻, so |u·H|=7−(9−7)=5 for either. But S contains 7 vertices of either u endpoint; it meets each v endpoint in two vertices of the central square on that shore and two vertices of S blind to v. Hence |σ(H)|=7−(2+2)=3. If the target had an oriented split H=n+d with n·d=−4, the triangle inequality gives |σ(n)|≥2. The preceding theorem forces u·n=0, so |u·d|=|u·H|=5, contrary to the physical [Fano/ordinary bound four](../2026-12-31-026-mixed-owner-multiplicity/). This argument also applies at any rank whenever the actual endpoint pair has the stated heavy geometry.

**Combined counts.** Use the notation of the preceding ledger: C=a+2h+ν+M₂+A₃ distinct genuine 026 targets; N,T are the genuine 018 and 026 counts, X₄ counts ordinary-016/018 absolute-four contacts. For each unoriented n let κ(n) count strong pairs {u,v} with |n·u|=|n·v|=4 and (n·u)(u·v)(v·n)<0. Only a negative-triple target can still be reused. The previous proof showed that any such collision has u·v=−4, u·n=v·n=4 after orientation, and **at most one** can occur for the given n and strong pair. No more than ν are available. Distinct X₄ splits at one target have distinct 018 parents and multiplicity at most three. Consequently, for N>0,

    X₄ ≤ Σₙ min(ν,κ(n)) + min(3,N)·(T−C).

If the strong pairs are a matching, Σₙ κ(n)≤floor(A₄/2), where A₄ counts Fano/018 absolute-four contacts; for each fixed n its eligible pairs have disjoint endpoints.

At [T+13N=653](../2027-01-01-ordinary-two-way-21-653/) with N=1, we have T=640, F=26, a=130, h=13 a matching and M₃+A₄≤2, as in the preceding ledger. Therefore

    M₂+A₃+ν+max(0,X₄−min(ν,κ(n))) ≤ 484,
    M₂+A₃+ν+X₄ ≤ 485.

Any collision attaining the extra unit needs A₄=2, M₃=0 and the two absolute-four neighbours of n must be endpoints of a single eligible matching edge. Without these conditions all the receipts are distinct and the last upper bound is 484. This does not exclude the 653 endpoint.

    python3 -IB verify.py
