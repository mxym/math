# Rank 38: at most 48 actual 018 splittings on a true unit 026; 80 on any 026

Zhang, Yongxian

At every physical unoriented 026 axis q in rank 38 write n(q) for its unordered splittings into genuine 018s. Then n≤80 even for a nonunit axis and **n≤48 if q is unit**, whether or not 016 exists. Without raw 016 these become respectively 38 and 25. This is not an exclusion of the rank.

**Finite setup and the red price.** Orient q once, write a splitting q/2±w/2 with w²=46 and w⊥q. Different splittings do not share endpoint lines: an endpoint has prescribed positive product 13 with q after orientation, and its mate is then unique. By the [full actual 026 angle calculation](https://github.com/mxym/math/commit/5514aa6f9b185959e190334e439f02cab490720f), which uses only integral real endpoint products, forbidden angle nine and upper angle ten, distinct splits have doubled-center products ±14,±6,±2. The corresponding boxes are (16,26,30), (20,26,26), (22,24,26). Let h0,h1,h2 count these respective unordered pairs on this specific q; put r_i=2h_i/n for n>0, so n=1+r0+r1+r2. Every red partner (|w·w′|=14) gives one distinct actual absolute-angle-ten neighbor to a fixed endpoint of the first split. Different partners cannot give the same endpoint line, as just observed. Thus the established real angle-ten degree bound gives r0≤12, the same red-degree budget used in the [old unit-302 price](https://github.com/mxym/math/commit/5b2381267e141566ba75dc7b767c586e09a17808). If 016 is absent then r0=0. No real product in this list is congruent to ±46 mod 7, so distinct centers give distinct original projective rays. Their finite absolute centered relations are 0,1,2; absolute value 3 is forbidden.

Use the square-determinant original six-space over F7 with identity form. Witt extension fixes q=(0,0,0,0,1,2); the perpendicular restriction is (1,1,1,1,5). There are 1176 projective norm-46 rays (with the two normalized signs identified). Define symmetric matrices with entries indexed by absolute centered products 0,1,2,3 off the diagonal, followed by their separate diagonal:
    
    K1=(10,−4,−4,3 ; 150),   K2=(−4,−17,14,5 ; 250).

Both are PSD: K1 satisfies K1(K1²−588K1+67228I)=0 and K2 satisfies K2(K2²−980K2+4802I)=0. All nonzero roots are positive. To verify the polynomial of the entire matrix, fix one ray, whose four relation classes plus diagonal have sizes 175,350,350,300,1. Stabilizer transitivity within each class follows by orienting the finite scalar product and applying Witt extension on the ordered two-vector span; the same argument applies to its degenerate but two-dimensional cases. Therefore the radial quotient gives the exact coordinates of the matrix polynomial on the fixed coordinate vector. Testing zero there proves zero on every coordinate by transitivity. The checker regenerates both radial quotients and their quadratic-times-linear identities, not just a numerical spectrum.

Use indicator of the actual occupied rays in K1. The result is n²≤(77/2)n+7h0. Thus n≤80 by r0≤12, or n≤38 for r0=0. Summing before losing r0 also gives Σ_q n(q)²≤77 E5/2+7 W(16,26,30), counting this box on its unique 026 and E5=Σ n(q).

**Why a true unit 026 costs more.** For this paragraph only, q is a signed-unit neutral 026; both shores have p=13 vertices and the same number e of internal edges, with e≤4 by the unit-026 contact theorem used in the rank-38 four-family lower bound. The [support and real-edge projection proof](https://github.com/mxym/math/commit/98a0c2bafa25911257c2539a15fe5985ec2df7d8) applies with s=26: put t=w/2, A=t²=23/2 and J=Σ(t_i·t_j)²/n² (ordered pairs including diagonal). At every support site t has absolute value 1/2. For the −4 projector P, c_v=P e_v−q_v q/s, S=Σ_supp c_v c_vᵀ, and T=Σ_i t_it_iᵀ/n, we have tr T=A and tr TS=s/4. Put l=4s/9−1, b=(s²+1035s+504e)/3969−1−l²/43, Y=s/4−A l/43. Projection onto the span of I and S gives J≥K0=A²/43+Y²/b and T0=A I/43+(Y/b)(S−l I/43).

When e>0 take one genuine same-shore edge on each shore. Since a unit 018 has independent shores, each edge is split between the two endpoints of *every* decomposition. Its projected symmetric unit trace projector H is onto c_i+c_j, and tr TH=0. The cited formula for the squared length g=40/63−4/s, and the lower bound z for tr SH at that edge, use just edge codegrees and p=s/2. The within-shore degree sum D is ≥2, ≤p−7 and ≤e+1; count its cross-shore common neighbors with c=0 or 1 and p−8−D+c≥0. The checker exactly minimizes the same tr SH expression over these cases. The overlap of opposite edge projectors is at most C², C=max_{0≤k≤3}|(4−9k)/63+4/s|/g, by the actual number of cross edges. For β=A/43+(Y/b)(z−l/43)>0 we get J≥K0+2β²/(1+C²) by testing T−T0 on H₊+H₋. This is not applied in the e=0 case. Across e=0,1,2,3,4 the weakest certified value is 23197710723900587/3392536316680380, strictly greater than K=683/100. All evaluations are exact rational; the old 020/022/024 numerical constants are not extrapolated.

The squared-moment inequality, divided by n and using the three true absolute products of t (7/2,3/2,1/2), reads
     
    (529/4−K)+(49/4−K) r0+(9/4−K) r1+(1/4−K) r2 ≥0.

Add 31/500 times this inequality to the normalized K2 inequality 1−4r0/250−17r1/250+14r2/250≥0. The coefficients of r1 and r2 then agree and are negative. Eliminating them in favor of n and r0 yields n≤61400/1257<49 at r0≤12, n≤32600/1257<26 at r0=0. This proves the two unit bounds.

In particular one may now replace the real population row E5≤302T+216g of the previous whole-rank price by **E5≤48T+216g**, with T the unoriented true unit-026 stock and the *unchanged* nonunit inverse stock 216g. The two parts are disjoint. No assumption about branch 018 or 026 absence is used.

Reproduce: `python3 -I verify.py` (Python standard library).
