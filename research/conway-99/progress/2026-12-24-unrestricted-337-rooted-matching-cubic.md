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

### Physical third moments improve 361 to 306

Let E_p be the full 43-dimensional real space of neutral -4 eigenfields vanishing at p, and let e_x denote orthogonal projection of the coordinate unit vector at site x into E_p. Its Gram K is the deletion of the root direction from the -4 eigenspace projector P=(3I-A+J/9)/7: K_xy=P_xy-P_xp P_py/P_pp, P_pp=4/9. For N=N(p) and F the 84 far stations, the (diagonal, adjacent, nonadjacent) values of K inside N are (20,-8,-1)/49; inside F they are (87,-25,3)/196. From N to F the adjacent/nonadjacent values are (-6,1)/49. Within N each site has one neighbor; within F each has twelve. A near site sees twelve far sites. The sums of e_x over N and over F separately vanish: a field y in E_p has sum zero, vanishes at p, and its near sum is (Ay)_p=-4y_p=0.

Form the two symmetric tensors S_L=sum_(x in L) e_x tensor-cubed for L=N,F. Their traces are zero, because K_xx is constant on each layer and the sum of layer projections vanishes. Their Gram entries are sums of K_xy cubed over the ordered pairs of the layers. For example G_FF=84(87³+12(-25)³+71(3)³)/196³. This gives
    G_NN=2136/2401, G_NF=-720/2401, G_FF=25335/4802.
Writing h3(y) for the traceless projection of y tensor-cubed, its scalar product against S_L is sum_L y_x³. A genuine field centered at p has on N four values 5/7 and ten values -2/7. On F it has one 9/7, 25 values -5/7 and 58 values 2/7 (the second positive root of a 337 is nonadjacent to the first). Thus the two products form the fixed column v=(60,-276)/49. The projection of every h3(y) onto these two actual tensors is the same vector of squared norm
    v^T G^(-1) v=34858/5015.
Since H3(y.z)=h3(y).h3(z), its kernel splits into the indicated positive constant and another PSD kernel. For the *same* f as above, the certified replacement for the constant coefficient is therefore 1668/43+34858/5015, keeping the original diagonal and off-diagonal sign test. The exact quotient is 1513827900/4931957, strictly between 306 and 307. Every root now has at most 306 unmatched fields, with no slot-validity or finite rank hypothesis. Hence U<=15147, and at B=100000 the same matching gives M>=42427, C_M>=29414-floor(b_M/2) and C_M+P_M>=71841-b_M. These numbers strengthen, not supplement, the preceding first certificate.

Independent exact rational arithmetic reproduced the three tensor Gram entries, determinant 541620/117649, projected gain 34858/5015 and final quotient 1513827900/4931957.
