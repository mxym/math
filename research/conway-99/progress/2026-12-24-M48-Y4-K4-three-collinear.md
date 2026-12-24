# No three collinear in either physical root-pair fiber

Zhang, Yongxian

**Theorem (no-Fano host scope).** Let C be a genuine 22-point Hoffman coclique in the no-Fano setting, with native high partners and the established contact set {1,8}. Put V=ker(Bᵀ mod 3), where B is the actual 22-by-77 cut. Within the high roots, both (i) the unordered pairs having a prescribed sum and (ii) the ordered pairs having a prescribed **norm-two difference** inject into a ternary affine V-coset with **no complete affine line**. Hence for k=dim V equal to 0,1,2 the multiplicity is at most **1,2,4**, respectively. The difference statement is not a bound for arbitrary lengths. It does not require that the roots lie in an A/D component.

**Corollary (additional rank-42 selected-face assumptions).** On the no-018, no-020, no-024 face, a native C has at most **41** high partners, at most **40** if k=2. In an actual 48-host inventory every host therefore has at least six low partners, at least seven at k=2. Attaining 41 requires k=1 and one of two high-root types given below; neither is asserted realizable. This is not an exclusion of the entire rank or zero-edge case.

Use the [physical equal-sums theorem](2026-12-24-M48-Y4-K4-equal-root-sums.md) and its root/contact normalization. For each high D let T_D=D∩C, size eight, and set w_D=3·1_(D outside C)+Bᵀ1_TD−2·1. The norm-two root is w_D/√21, and its normalized Gram with w_F is 3|D∩F|/7+4/7−|T_D∩T_F|. B w_D=0 and w_D has zero sum.

### Difference fibers

For pairs (a_i,b_i) with prescribed normalized root difference u of squared norm two we have r_ai·r_bi=1 and r_ai·u=1. Distinct pairs have disjoint members: a shared aligned endpoint forces equality, while identifying a_i with b_j gives u·a_i=1 and u·b_j=−1. For i≠j, r_ai·r_bj=r_ai·r_aj−1; acuteness now forces same-side dot one, opposite-side unmatched dot zero. Set δ_i=1_Tai−1_Tbi. The common outside difference implies Bᵀ(δ_i−δ_j)=0 modulo three. The δ_i have distinct reductions: balanced digits uniquely lift, and equality on C forces equality of the full pair differences by the w formula; their positive part has at least fourteen sites, too large for two distinct hosts. Thus we have a genuine affine V-coset.

Suppose three reductions make a line; index them u=0,1,2 and write the signed digits as bal(t+uv) at each site, with v the chosen word direction and t the base digit. The direction can be chosen with counts m(v)=(10,6,6) or (7,9,6) for digits 0,1,2. Translations rotate any single low row (or single high row) to its canonical place, so the number b=0,1,2,3 of low matched pairs suffices even after fixing direction sign. A row has digit histogram σ=(12,5,5) for high or (6,8,8) for low matched hosts. The site-type counts are fixed by

    3 c(v,t) = Σ_(u=0,1,2) σ_u(t+uv) − (22−m(v)).

A different direction value appears once among the three shifted digits, while a matching v contributes three or zero. Each matched high pair fills exactly three more common sites from that row's twelve zeros; a matched low pair needs none. Same-side eight-sets must intersect in 0 or 3, opposite unmatched ones in 1 or 4, and all contact indicators annihilate v. The signed product of two distinct rows lies in {−8,−5,−2,1,4}, by subtracting four full Gram identities as in the previous 42 cap. Split only site cells having equal signatures and identical earlier membership, so no labeled completion is lost. In the four weight-12 cases (b=0,1,2,3), this leaves **9,0,1,0** boards; all four weight-15 cases leave zero.

For an exterior site y with four-neighborhood P⊂C choose six membership bits h. A host meeting P in its trace cannot contain y. Across all three matched pairs

    η=3(h_ai−h_bi)+|P∩T_ai|−|P∩T_bi|

must be the same; a host pair cannot co-occupy y once it has exhausted its total contact on C. Enumerate every compatible (P,h) column. Use the shared physical equations: each C-pair has two exterior co-neighbors; Ση=0, Ση²=42, Bη=0; each host has fourteen exterior sites, sees all C-sites outside its trace four times and the others zero times; every exterior pair overlap equals its prescribed full overlap less its trace overlap. In addition Σ_y η h_ai=7 and Σ_y η h_bi=−7, by η·w_ai=21, η·w_bi=−21 and Bη=0. Each triple of C-sites occurs in at most one genuine exterior column because two exterior vertices cannot share three neighbors. The first verifier explicitly checks signs of all upper-bound multipliers, nonnegative price on every allowed column and negative price on the combined target. The ten exact positive margins are 8,132624,22104,6,88416,6,6,1,5,10. All ten boards are impossible.

### Sum fibers

Pairs of high roots with equal sum already yield distinct physical reductions p_i=1_Tai+1_Tbi in a single affine V-coset by the [equal-sums theorem](2026-12-24-M48-Y4-K4-equal-root-sums.md). Within a repeated pair the root dot is zero; every cross root dot is one. If three reductions form a line, the cited theorem shows its direction has weight twelve; every native pair among the six true hosts has contact eight; the three traces of matched pairs have overlap four, all others overlap three. The 22 sites are exactly six constant zero, four constant one and two copies of each of the six permutations of (0,1,2). These multiplicities do not assume k=1.

For each row p_i, both hosts contain its four double sites. Split its eight singleton seats into four plus four, impose all four cross intersections of three with every previous pair and the actual directional word's orthogonality to each eight-trace. Only split equal current site signatures, exactly as in the first verifier. This gives **eight** boards. The common exterior field here is

    ζ=3(h_ai+h_bi)+|P∩T_ai|+|P∩T_bi|−4.

Its squared norm is 84, and Bζ=0, Σζ=0, Σ_y ζ h_D=14 for every one of the six hosts. Apply the same shared exterior equations, now requiring total intersection eight on **every** pair. On six boards an integer price has gap 6; the other two have gaps 3,456 and 864 (minimum column value zero in every case). All eight are excluded. Neither calculation assumes the 77 column choices independent or counts these boards as whole graphs.

An affine cap in F₃² has size at most four: if five points contained no line, their ten pairs occupy four directions. Three parallel pairs would be forced in one direction, impossible on five points as parallel pairs without a common third are disjoint. The analogous bounds in dimensions zero and one are immediate. The theorem follows.

### The selected-face corollary

As in the previous 42 cap, any sufficiently large high neighborhood spans rank at most 19; at 35 or more k≥1. For A/D two-step bounds use the new g=2 or 4 because each common support neighbor is a representation of the *same norm-two difference*. In exceptional components any equal sum has multiplicity ≤2/4, and any unoriented norm-two difference class has at most this many unordered pairs (orient to a fixed u). The additional finite E checks actually use only the earlier, weaker sum bounds 3/5 and the new difference bounds, so do not rely on the second checker for this corollary. Weyl seed extension as in the 42 cap gives ≤16 actual sites in E₆ and ≤35 in E₈ for k=2. For k=1 retain the established E₆/E₇/E₈ caps 14/22/31. Apply exactly the previous full orthogonal determinant, Gram-rank, discriminant character, index, and Hermite tests to every ADE partition of r=1,…,19. At target 42 there are no survivors for either k; at 41 there are none for k=2 and precisely **A₁+D₅+E₈** and **4A₁+3A₂+E₈** for k=1. This is a genuine global cap on high partners at any true host of the stated face, not a conclusion that either formal root sum occurs.

All three companion Python programs require only the standard library. Coefficients were found separately; only integer comparisons and rational bounds decide the assertions.
Run the adjacent `2026-12-24-M48-Y4-K4-three-collinear-differences.py`, `2026-12-24-M48-Y4-K4-three-collinear-sums.py`, and `2026-12-24-M48-Y4-K4-three-collinear-ade.py` with `python3 -IBu`.
