# The 412 equitable sets seen by the unique actual Hoffman coclique

Zhang, Yongxian

**Scope.** This is the rank-42 face with unit support contained in {026,228,230} and the [explicit raw absences](https://github.com/mxym/math/commit/6ad3a9280a5985dbae804b68117bade9b9cf786c) 016,018,020,024,121,125,127,226,337, and the universal 224 exclusion. In the numerical assertion take its no-Fano minimum N=G333=412, M=1,S=0 and G335=G444=0. Write C for the unique actual 22-point Hoffman coclique. Thus the only true 123s are the 99 station fields. These results do not exclude this endpoint.

* Each 333 is minus the indicator of an equitable 33-set T meeting C in 5 or 12 points. The number J with intersection 12 is divisible by four and at most 372: **at least 40** meet C in five points.
* At least **41 distinct unoriented actual unit 028 fields** have absolute product seven with the indicator of C. Orient each for positive sum on C. Its restriction to C has either seven plus and no minus, or eight plus and one minus.
* Project the 412 negative indicators onto the real 22-dimensional space of neutral minus-four fields vanishing on C. At least **364 different projections** occur (at least 400 or 412 if the actual ternary kernel has dimension one or zero). The norms, collisions and their physical exchange interpretation are specified below.

## Exact marked identities

Put h=−1_C. For any true field g of charge a and cost t=||g||² set k=(h·g−4a)/7. This is integral since h has zero seven-residue (anisotropic plane). Denote the actual population at (a,t,k) by L(a,t,k); k is not a physical coordinate. For a 333 its intersection is 12+7k. The norm inequality or 33-set size gives possible 5,12,19 (26 is outside C). Intersection 19 is impossible because an induced 2-regular graph on 33 vertices has independence number at most 16. Thus J=L(3,33,0). Write Z=L(0,22,0), R=L(0,28,−1). The following are four exact identities:
```
 L(4,48,−2) = 308+2Z−2J;
 4L(4,46,−2) = 44+4L(4,46,0)−3J;
 Z+2L(0,22,−1) = 220;
 4R = 316−J+2Z.
```
The checker reproduces these, including all constants, by rational elimination from the [pinned native harmonic source](https://github.com/mxym/math/tree/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich), with its former selected face replaced explicitly. It uses only the ordinary rows and their even 48-dimensional auxiliary harmonic identities in degrees 2/4/6/8/10/14, not an LP. For clarity, the centered vector h+(2/9)1 has squared length 154/9 and its scalar product with centered g equals (7/9)(9k+2a). On the first summand divided by √7 the marked direction is (9/√7)(h+(2/9)1), squared 198. Hence adding X times this direction adds X(9k+2a) to the harmonic scalar and 198X² to its direction norm. For isotropic averaged inventories divide coefficients by the actual orbit size 1 or 8 as in the [named-sector source](https://github.com/mxym/math/commit/4e9f2e1081a3a3d8e1e36f8f0980f466936a93fb). No eightfold division is made in the tally of the resulting actual marked fields.

In the short-orbit enumeration g → g+i h+c1 sends the triple to (a+2i−9c, t+22i²+2i(7k+4a)−22c(a+2i)+99c², k+2i+2c); negation reverses a,k. Each translate is tested only against necessary bounds, including the least integral sum of squares on the 22 and 77 pools with sums −7k−4a and 7(k−a). The projection bound is 7(9k+2a)²≤22(9t−11a²); over all input shells 9t−11a²≤378, so the loop |k|≤9 omits none. Equal reduced triples genuinely have equal multiplicities by the displayed translations. The 123 bins are 22 and 77 at k=−1 and 0, and the sole 222 is h at k=2. The surviving system has 109 variables, 105 rationally independent rows. A prime is used only to choose independent original equations; all four asserted target rows reduce to zero over the rationals.

Nonnegativity gives Z≤220, J≤374; divisibility gives J≤372. Also R≥79−J/4 and 4R=8+J+L(4,48,−2)≥8+J, so R≥41. Negation pairs opposite nonzero angles, hence R counts *lines*, not both signs. Every actual neutral cost-28 field is unit here: an entry ≥3 makes subtraction of the station field too short, an entry 2 would give a charge-one cost-23 field with value +1 at that site, not any station field. Reverse the sign for negative entries. Thus each shore has 14 points. For sum_C g=7 the field w=g−1_C has charge two and cost 36. If z,z' in C are two negatives of g, w(z)=w(z')=−2. The stations are nonadjacent. Hence w+d_z+d_z' has charge four and cost 36+50−40=46, but both displayed coordinates are +1, impossible since the sum of f(f+1) over all coordinates is only 46−44=2. This proves the stated shore alternatives.

## What the actual projection remembers

Let B be the 22×77 exterior cut incidence matrix: BBᵀ=12I+2J. Let W be the neutral real −4-eigenspace zero on C, of dimension 22. Its exterior projection satisfies 21P_W=9I−3K−BᵀB+J, K the exterior adjacency ([actual station-lattice proof](https://github.com/mxym/math/commit/b56040dc051a2decbd07f7be84c9ea39f953eb56)). For any g define Y=3P_W g_out. Direct substitution of the two parts of Ag=−4g−2a and sum g=−11a gives
```
 Y=3g_out + Bᵀg_C + (a+k)1,
 ||Y/√21||²=(3t+a²)/7−||g_C||²+2ak+k².
```
For the norm formula one may equivalently subtract the projection of g+(a/9)1 onto the 22 centered stations: its principal Gram is 21I+(7/9)J and its products with the centered g are 7(g_C+(a/9)1). If U=√21 W* is the actual station lattice, Y/√21 belongs to U*, and seven times it belongs to U: its products with station generators are the integral coordinates Y, and 7Y/√21=√21P_W g_out.

For g=−1_T the two resulting squared norms are 38/7 (five) and 24/7 (twelve). With j fixed, write s=1_{C∩T}. Equal projected vectors imply s−s' modulo three is in V=ker Bᵀ over F3. Equality on C would imply equality also outside, so different preimages give a nonzero word. In this no-Fano setting every nonzero word has weight 12 or 15 and dim V≤2 ([weight proof](https://github.com/mxym/math/commit/a42db8e773537c78a6666478f5e5e6ace09f515b), [dimension-two bound](https://github.com/mxym/math/commit/97cc348673709c0ddc573b88ad628a1032f9c118)). Equal-size binary footprints have even symmetric difference. Thus equal projections of distinct marks require a 12-coordinate difference: impossible for two five-subsets. For three twelve-subsets in a fiber, take their two differences from the first. Each support has size 12 and their common support has size 6 because the difference of the other two also has weight 12. On that common support the signs agree (both changed the same bit of the first binary subset). The sum of these words modulo three then has weight 18, impossible. Thus the fibers have size at most two.

For a double fiber, its physical difference is determined by its balanced six-plus/six-minus ternary word z up to sign: on C the signed difference is the unique lift to {−1,0,1}, outside it is −Bᵀz/3. Its squared norm is 12+(12·12)/9=28; the exchange consists of 14 positive and 14 negative sites. At most four projective words are available. By the [physical halfweight-14 exchange capacity](https://github.com/mxym/math/commit/5a28ca0d8f22befa255c80d29c0e0a82652e497a), each supports at most 12 pairs of actual equitable marks on this specified face. There are at most 48 double fibers, or at most 12 if dim V=1. Subtract these counts from 412; this is a lower bound on distinct vectors, not an upper bound on the kissing number or a contradiction.

Reproduce: `python -I -B verify.py rank42-one-fano-rich.tar.gz` (NumPy and SymPy).

Input archive: [rank42-one-fano-rich.tar.gz](https://github.com/mxym/math/blob/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz). Independent cold replay: 109 variables, 105 independent rows, all four identities PASS.
