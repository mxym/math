# A common projection bound for the native labels of many genuine 018 axes

Zhang, Yongxian

**Theorem.** At station 7-rank 38 let G be the genuine 226 count, Q the number of actual reserved-028 splits (contact rectangles), T=Σ bbᵀ/18 over unoriented genuine 018 axes. Select s independent centered original-native Hoffman labels and let W be their real span. Write τ=tr(P_W T). For an upper bound u≥7 on the *positive signed* inner product between distinct oriented true 018 axes (all sign choices allowed), put β=u/18, with u≤18. Then
```
τ ≤ βG + (1−β)s − (2β−7/9)Q.
```
In particular:
* without any missing marker, τ≤5G/9+4s/9−Q/3;
* without ordinary 016, τ≤4G/9+5s/9−Q/9;
* without ordinary 016 and genuine 020, τ≤7G/18+11s/18, even when 026,125,226,337 are present.

The first two permit dropping their negative Q term. These bounds are simultaneous with, not a substitute for, m_selected≤G+2Q≤2G for selected native-label incidences. One may of course also retain τ≤G−11Q/9. No lower bound on the number of native labels is assumed beyond availability of the selected s.

**Proof.** Use the [all-palette singleton/rectangle classification](https://github.com/mxym/math/commit/09bdea30b8c4e3e4037150b545a5b80fa0b65510) and the [exact 7/9 projection on a rectangle](https://github.com/mxym/math/commit/4547e8425ccd8b726e8d3826946237cafbc5e276). An 018 axis with no contact is perpendicular to W. Write p for the total number of singleton axes, so p+2Q≤G. The p singletons are partitioned by their unique native contact label. Each selected label C with p_C>0 has p_C different singleton axes; orient them b_i so that b_i·χ_C=+7. Their evaluations on **all** native labels agree: +7 at C, zero at each other label. Their differences are therefore perpendicular to W, and all normalized b_i/√18 have the same W-projection w_C. Projection is contractive, so
```
p_C² ‖w_C‖² ≤ ‖Σ_i b_i/√18‖²
             = p_C + (2/18) Σ_(i<j) b_i·b_j
             ≤ p_C + β p_C(p_C−1).
```
Dividing by p_C bounds the contribution of the *whole* group to τ by βp_C+(1−β). This also covers p_C=1; no division is made for an empty group. Singletons at unselected labels contribute zero because they are individually orthogonal to every selected label. There are at most s selected nonempty groups. The rectangle contribution is at most 7Q/9 in total. Consequently τ≤βp+(1−β)s+7Q/9, giving the claimed bound from p≤G−2Q. In particular one does not multiply the additive 1−β by G. The projection statement also applies to a smaller subspace of this W with the same bound.

For the three choices of u, the [neutral minimum and the rank-free exclusion of absolute product eleven](../2026-12-24-rank42-centred-five/README.md) give |b·b′|≤10 for distinct actual 018 axes, and [the norm-18 A₂ theorem](../2026-12-24-018-A2-twelve-edge-excluded/README.md) excludes ±9 at all ranks. At positive inner product 10 or 8 the difference is a nonzero integral neutral field of cost 16 or 20, respectively. It must be unit: if some coordinate had |value|≥2, a translated station field in the appropriate sign would have charge ±1 and cost ≤20+23−28=15<21. The norm-16 difference here is ordinary, not an imprimitive double (a nonzero neutral field divided by two would have cost four). Thus the specified absences remove both orientations of these high angles. No restrictions on angles ≤u are imposed. The letter Q denotes splits, not merely distinct native difference axes.

Run `python3 -IB verify.py` for the exact three constants, row signs, and finite extreme checks. The inequality follows from real projection, not a numerical eigenvalue or a search over a floating model.
