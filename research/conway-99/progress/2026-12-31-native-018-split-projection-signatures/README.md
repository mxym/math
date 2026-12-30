# A native 028 split consumes only 7/9 of the 018 projected trace

Zhang, Yongxian

This concerns a hypothetical rank-38 Conway graph, with **no palette restriction**. Take all J original-native Hoffman 22-sets C. Write c_C=χ_C−(22/99)1 and V=span{c_C}, of real dimension r. For one representative b of each genuine 018 axis let T=Σ bbᵀ/18. Let G count the positive-charge genuine 226 fields. In the [actual 018/226 contact graph](https://github.com/mxym/math/commit/09bdea30b8c4e3e4037150b545a5b80fa0b65510) write p for its isolated edges and Q for its K₂,₂ components. The Q counts actual splits, **not** distinct native 028 axes. We use p+2Q≤G; the two orientations of an 018 line are never counted separately.

**Exact projected trace of a rectangle.** Let C,D be its labels with |C∩D|=8. Take the canonical signs b′=b−X where X=χ_C−χ_D, so b²=b′²=18, X²=28, b·b′=4. The contacts of b are +7 with C and −7 with D; those of b′ are −7 with C and +7 with D. There are no others for either axis. Consequently b+b′ is perpendicular to **every** c_Z and X belongs to V. Thus P_V b=X/2, P_V b′=−X/2. Together the two unit axes contribute 28/36=7/9 to tr(P_V T), exactly, without any assumption on the other fields. For every W⊆V,
```
τ_W = tr(P_W T) ≤ p+(7/9)Q ≤ G−(11/9)Q.
```
The m_selected incidences for *any* selected native labels satisfy m_selected≤p+4Q≤G+2Q. The potentially opposite correction in the incidence count must not be dropped on its own.

**Which pairs and labels can get receipts.** For any third native label Z, X·χ_Z=0: the two actual 018s have no contacts there. Thus C,D are adjacent true twins in the graph on native labels that joins sets meeting in 8; their intersections with each other are 8 and their intersections with each third label coincide. Non-twin 8-intersection pairs can never own a genuine 018 split. Also, if a singleton contact at C exists, b has nonzero pairing with c_C and zero with all other centered labels. Hence c_C cannot be spanned by the others. In matroid language C is a coloop.

There is also an exact way to count the number of independent constraints on V. Make an auxiliary graph on the J native labels and a distinguished vertex 0. Insert edge 0C for every singleton contact labelled C and edge CD for each rectangle with labels C,D; multiplicity is immaterial here. Let k count its connected components **including isolated vertices**. The evaluation matrix with entries b·c_C/7 has, up to sign, rows e_C for singleton contacts and e_C−e_D (twice) for a rectangle. All other rows vanish. This is an oriented graph incidence matrix with the distinguished column suppressed, up to repeated/signed rows. Its real rank is J+1−k: a column input is in its kernel exactly when it is constant on each component and zero on the component of 0. The column map onto V is surjective, so the subspace of V perpendicular to every genuine 018 has dimension exactly **r−J−1+k**.

For explicit Gram charts let A be the adjacency matrix of the native 8-intersection graph and M=27I+9A−5·11ᵀ; the centered label Gram is (7/9)M. Put M⁺ for its Moore–Penrose inverse. A singleton at C contributes exactly (7/2)(M⁺)_{CC} to tr(P_V T), by evaluating the norm of its projection from its label pairings 7e_C. For a rectangle M(e_C−e_D)=18(e_C−e_D) by true twinhood, giving 7/18 per line again. In particular this calculation does not require that the native family be linearly independent.

**Coupled-price corollary.** In the notation of the [paired-frame inequality](https://github.com/mxym/math/commit/98d50abc0e52a6017853a88d711fa0ca8599e48a), write s=dim W, d=44−s, τ=tr(P_W T), α=7/44, x≥0, t≥0 and z=44t/s. Here W is spanned by the s selected independent labels. Completing the square in τ in the expression 2Nτ−44τ²/s+2dx(αm_selected−τ) gives an upper bound
```
zt + 2(N−dx−z)τ + 2dxαm_selected .
```
If A0=N−dx−z≥0, this is at most
```
zt + 2(A0+dxα)G + 2[2dxα−(11/9)A0]Q .
```
In particular if L≤N and L−dx−z≥18dxα/11 the Q coefficient is nonpositive and may be omitted: the positive terms with the two traces can jointly be priced at G, though m_selected alone can be 2G. If this condition fails, keep the signed Q coefficient and use 0≤Q≤G/2, rather than discarding a positive term. As usual NG≤LG+K(N−L) when G≤K and N≥L. The formula is a necessary inequality, not an assertion of any graph's existence or exclusion.

Run `python3 -IB verify.py` for exact rational checks of the reciprocal projections, Gram eigenvalue and the signed linear correction.
