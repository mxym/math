# Every common-positive short-337 maximum matching leaves at most 17,869 fields

Zhang, Yongxian

In an SRG(99,14,1,2) let B count actual charge-three norm-37 fields (two positives, 35 negatives, the other 62 zero). In the graph joining two distinct such fields if they share a positive site and r=37-b.c<=19, take any maximal matching; maximum cardinality and minimum parallel count may additionally be required as in 2fe701bd. Write U=B-2M for the number of unmatched fields. These form an independent set. No restriction on the four-zero-neighbor set at either root is used here.

For a root p set w=(3d_p-2*1)/7. A 337 positive at p has b.w=w.w=15: d_p.b=7+2(3)=13 and 1.b=-33, d_p²=23, 1.d_p=-11. Its centered vector y=b-w is neutral, zero at p and has squared radius 22. It belongs to the real -4 adjacency eigenspace (dimension 44) with one nontrivial coordinate set equal to zero, so the ambient dimension is at most 43. These are the projection computations of cf4b7756, regardless of whether the root's slot is valid. On the unmatched residents of p a distinct pair has integral x=y_i.y_j=22-r<=2.

On this sphere the three monic zonal harmonic kernels H1=x, H2=x²-484/43 and H3=x³-(484/15)x are positive semidefinite. For instance, they are the Gram kernels of the traceless parts of y, y tensor-square and y tensor-cube in 43 dimensions, up to positive normalization (the leading coefficient here is one). An embedding into 43 dimensions works when the span is smaller. Now
    f(x)=(x+4)(x+5)(x-2)
        =H3+7H2+(514/15)H1+(1668/43).
On all integers x<=2 the first two factors have nonnegative product and the last is nonpositive. Since f(22)=14040, summing f on all ordered pairs of m residents yields (1668/43)m²<=14040m. Thus m<=361, as 361<603720/1668<362. Every field is counted at its two real positives, whether or not either yields a slot, hence
    2U<=99*361=35739,   M>=max(0,ceil((B-17869)/2)).
This does not assert that the highest possible unmatched population is attained. No finite-rank-seven condition or shell absence enters this spherical estimate; the original-rank-38 labelling is only needed if additional rank-specific prices are used.

For B=100000 the same matching has M>=41066. If it is chosen to minimize double-good parallel edges P_M among maximum matchings, the physical direction caps of 2fe701bd and the slot/rotation restrictions of 6970cf95 apply without changing any edges. In the notation of 80ae2cab, with b_M bad endpoints among the matched fields and C_M duplication across matched packets in the original slots, this implies
    C_M >= 26692 - floor(b_M/2),
    C_M+P_M >= 67758 - b_M.
In particular when no true 026 exists b_M=0. Generally one may substitute b_M<=4N026. This is a single rooted-pair matching; it is not combined by addition with the narrower same-two-positives matching, nor are these ticket counts added to the independent lower bound for R'.