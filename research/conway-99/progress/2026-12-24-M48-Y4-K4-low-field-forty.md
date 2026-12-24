# A genuine low partner improves the high cap to forty

Zhang, Yongxian

Use [the preceding affine-line cap](https://github.com/mxym/math/commit/d49768310ff14838035cf21999479fb505912d44) and its two listed 41-partner alternatives. We retain the selected rank-42 no-Fano face with no 018, 020, 024. In any physical 48-host instance, **at most 40 hosts can meet a given native host C in eight points; at least seven meet it in one**. This improvement depends on the actual low contact.

### An actual low partner excludes both equality types in the 48-host inventory

If a real low partner D exists at C, let x be its singleton trace. Its actual rooted vector is

    ℓ=(3·1_(D outside C)+Bᵀe_x−1)/√21 ∈ U,    ℓ²=6.

For every high partner with trace T and root r, the rooted Gram gives

    ℓ·r=(3|D∩H|−10)/7 − 1_(x∈T) ∈ {−2,−1,1,2}.

In particular it is not orthogonal to any actual high root. In the specified 48-host inventory such a low D always exists (already the 42 cap suffices).

A D₅ component can support at most eight selected roots at k=1. Without double edges nine ordinary edges on five vertices contain K₂,₃: for a missing edge, two of the three remaining complete-degree vertices have all three other vertices as common neighbors. If a doubled edge occurs choose a leaf. With one leaf the ordinary graph has at most seven edges and at most one is doubled. With a≥2 leaves the simple graph has at most binom(5−a,2)+a edges, with at most a doublings, giving at most seven for 2≤a≤3, and eight for a=4. Hence A₁+D₅+E₈ has capacity at most 1+8+31=40.

In the other equality type, each A₁ summand consumes at least 1/2 of ℓ's squared norm since its root pairs integrally and nontrivially. Each A₂ component contains two generating acute roots with Gram [[2,1],[1,2]]; the projection length for their two integral nonzero pairings p,q is 2(p²−pq+q²)/3≥2/3. Thus the four A₁ and three A₂ components consume at least four. The E₈ projection of ℓ is nonzero by its nonzero products with every selected E₈ root, belongs to E₈*=E₈ by integrality, and therefore is itself a norm-two E₈ root e. The 31 required E₈ roots all avoid e-perp. In E₈ there are exactly 56 roots with product +1 against e (verify in the standard coordinates already used), forming 28 complementary pairs {r,e−r}; include their negatives to cover product −1. In each four-element group ±r,±(e−r), acuteness permits at most two actual roots. Selecting two necessarily produces an unordered pair with signed difference e (choose orientation), so at most two groups double by the k=1 norm-two difference cap. If neither ±e is selected, the total is at most 28+2=30. If one is selected, all the other selected roots have the same pairing sign against e and there are no doubled groups, giving at most 29. Both bounds are below 31. Thus the true 48-host maximum number of high partners is **at most 40 for either k**, leaving at least seven low partners per real host. This 40 conclusion also holds for another selected-face inventory at a host C **provided an actual low partner to C exists**; it is not being inferred from formal ADE data alone.

For the no-complementary-edge four-old-host case n₃=0 and all one-small colors are now distinct. Double-count the actual low partners of the four old hosts. Their mutual contacts are high, so n₁+2n₂+4n₄≥28. Substituting the 44 outside hosts gives the joint interval

    22 ≤ n₀ ≤ 30−ceil(n₁/2)+n₄ ≤ 31.

In particular n₀=31 would require exactly (n₀,n₁,n₂,n₃,n₄)=(31,0,12,0,1), and each old host then has exactly 40 high and seven low partners. Opposite two-small channels have equal sizes: their four per-color degrees all equal six, so the three distinct channel sizes sum to six; up to sorting they are (0,3,3), (1,2,3) or (2,2,2). These remaining conditions are necessary, not proof that the endpoint exists.