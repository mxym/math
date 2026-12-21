# An eightfold 228 divisibility and a Hoffman requirement on the 018/024/228 triple

Zhang, Yongxian

Suppose 018, 024, 228 are the only three of the twelve selected genuine types in a hypothetical Conway graph. For each maximal determinant-49 extension H the actual eligible 228 count is exactly 8w with w in {1,2,3,4,5,7}; no oriented 014 field can exist. The 018 count eligible in H is 8n with 49≤n≤55. These are pointwise constraints, not an exclusion. At rank 40 the graph-wide numbers satisfy
* N228∈[56,350]∩7Z and N018∈[2450,2744]∩14Z;
* the number G222 of distinct 22-cocliques is 2 mod 7 (in particular at least two);
* N024 and the genuine 335 count are multiples of 7. The extra, non-station unit 123 total is a multiple of 7.

1. **Fixed H.** Use the exact 120-coordinate W-only chart in the [published rank-independent three-point census](../2026-12-20-conway-allrank-three-color-census/README.md). The 13-term dual, checked on every coordinate, gives 8U228≤63. All nine absent unit types enter only as equalities. The run tag 42 does not occur in the arithmetic. The earlier theorem requiring three true types in every extension ensures U228>0. Norms 018,024 and 228 are genuine-only. In a nonzero residual norm the folded W counts are the sum divided by eight; in the zero class no division is made.

2. **Sector equations and normalization.** Use the four rank-48 gluings, sixteen changes of the anisotropic mod-7 reference plane, and ten quadratic harmonics of unpublished-neighbor-sieve/shared-norm-18/two-type-residue-balance.md. In its source restore the (2,28) column and do not delete any additional column. This is valid because nonunit raw026/125 require 121/016 (absent); all raw127 on this face are the class-preserving ninefold translates of 018, there being neither genuine 127 nor 226. For each shell let its four opposite-class pairs be sorted lexicographically by the smaller residue. Write X for the average of the population at the two signed classes in an opposite pair. X is integer for a neutral marking by negation. Write Y=2X on positive-charge 228; this is the integer count in the *whole* opposite pair. Set d_i=Y_i−Y_0. Indices in the following vectors are 1,2,3.
    
    96 ΔX018 = 7(d1−d2, −d3, d1−d2−d3)
    
    192 ΔX024 = (−34d3, 127d1+161d2−161d3, 161d1+127d2−161d3).

The first forces Y1=Y2 and Y3=Y0, since no difference in the first two equations can exceed 63 in absolute value. Thus n=X018 is constant over the four pairs. For d=Y1−Y0, the second gives ΔX024=(0,3d/2,3d/2). In particular d is even, w=W228=(Y0+Y1)/4 belongs to (1/2)Z.

3. **Nine scalar short-shell identities.** Use only the nine universal rows constructed by rank36_three_types.short_equations, not its rank-36 inequalities. Write B=W014, M=W222, T=W123−99−7B, all nonnegative integers. These count the eligible oriented Fanos, Hoffman sets and genuine nonstation 123 fields respectively: one station per graph point and seven negative-site lifts per eligible oriented Fano account for the nongenuine 123 labels. Scalar elimination gives
     
     6n = 291+16B+5M+2T+3w,
     W234 = 189−49B−42M−9T−24w,
     6(W024−W335) = 45+B+34M+13W123+3w,
     2W232 = 765+15B+6M+7W123+11w.

Here W234 is the raw nonnegative count (its nonunit terms on this face do not affect the inequality). The first equation improves w∈(1/2)Z to an integer. Thus 1≤w≤7. An eligible Fano would give B≥2 by negation and M≥2 by its two distinct eligible Hoffman endpoints ([exact same-extension endpoint identity](../2026-12-21-every-extension-three-types/README.md#2-the-two-hoffman-endpoints-of-a-fano-root-are-eligible-in-the-same-preselected-h); it does not require the other shells to vanish). This makes W234<0. Hence B=0 in every H, and no Fano exists anywhere (every isotropic vector lies in a maximal isotropic subgroup). The enumerated 27 integral possibilities for (w,M,T,n) yield w≠6, 49≤n≤55, M≤3. This enumeration is a necessary outer list, not realizability of its entries.

4. **Rank 40.** Use the universal mod-7 tangent-line incidence lemma in unpublished-neighbor-sieve/shared-norm-18/rank40-two-type-tangent-deck.md: whenever the four line sums on opposite pairs of a fixed nonzero radius are equal within each H, to L_H, then Σ_H L_H≡0 mod7. This works for signed integer combinations of different shells on the same radius; it does not assume equality between different H. At rank40 there are 50 H; an anisotropic field is eligible in eight, hence summing folded W over the 50 H yields its graph-wide actual count. An isotropic field of nonzero original class is eligible once; a zero original class is eligible 50 times. Thus Σ_H M≡G222 and Σ_H T≡(global nonstation unit123), modulo seven.

The 018 line counts n are integral and constant, so 7 divides N018. Other three-shell combinations are needed: as checked in verify.py, the radius-6 sector population Y of 228, after transporting by c↦3c from the radius-3 plane, has differences (0,d,d) in the ordering of 024,335,232. This is an intrinsic scaling of the original quadratic space (9*3 ≡6), so it is consistent across all H. On the same sectors
     
     ΔX024=(0,3d/2,3d/2),  Δ(2X335)=(0,−3d/2,−3d/2),
     Δ(2X232)=(0,−9d/2,−9d/2).

Integer sector arrays with zero differences are therefore 2X024−3Y, X024+2X335, 4X232+9Y. Their common per-H line sums are 2W024−6w, W024+2W335, 4W232+18w. The factor of two in positive-charge integer arrays counts the signed pair; no equality between a class and its negative is assumed for positive charge. All denominators involved are powers of two and invertible modulo seven. Write A=ΣW024, S=ΣW335, Q=Σw, m=ΣM, t=ΣT. We get A=3Q, 2S=−3Q and Σ(2W232)+9Q=0 mod7. The first and third scalar rows give 4(W024−W335)=26n+M−373−11w; hence m−Q=2 mod7 (50≡1). The last scalar row gives m+Q=2 mod7. Thus Q=0, m=2, A=S=0 mod7, and t=0 follows from the first row. Combined with sign symmetry of neutral fields and 50≤N228≤350, this gives the stated bounds. Independent rank42 per-H consequence: its sole H has true N228∈{8,16,24,32,40,56}.

**Replay:** run python verify.py, optionally passing the public allrank-trip-joint-reduced.json.gz. This checks original mother rows and the fixed 120-coordinate dual, regenerates all 640 exact homogeneous equations with Fraction, tests the 12 residue formulas, tests the four scalar identities, and prints all local M possibilities. source.py is an unmodified public copy of two_type_residue_balance.py. Regenerate short.json by running the public rank36_three_types.short_equations() and saving [keys,rows,sorted(UNIT)]; no branch-specific LP/float is trusted. The actual selected triple is not eliminated.


**Prior-result cross-check.** The [earlier all-rank four-type exclusion](../../unpublished-neighbor-sieve/shared-norm-18/nearface-four-exclusion.md) already rules out every support contained in {018,024,228,337}, including this triple. The residue and incidence constraints here are an independent necessary-condition calculation, not a claim that this triple is still open or newly excluded by this package.
