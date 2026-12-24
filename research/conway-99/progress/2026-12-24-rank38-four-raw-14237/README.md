# Four absent raw neutral shells force at least 14,237 positive-charge 337 fields at rank 38

Zhang, Yongxian

**Theorem.** In any SRG(99,14,1,2) of native rank 38, assume the four **raw graph-wide** neutral shells of squared norms 16, 20, 24, 26 are empty. Then the actual positive-charge 337 inventory B satisfies
[
 B\ge 53372732/3749>14236,\qquad B\ge14237.
]
In particular the entire subcase in which all four raw shells and 337 are empty is impossible. This is **not** an exclusion of the entire no-016/026/337 face: graphs containing 020 or 024 remain outside this theorem. Absence only of unit 026 is not equivalent to absence of raw 026. There is no assumption about G123, G444, any native marking, or the number of true 018s. No conclusion of nonexistence for the whole rank follows.

**From a maximal extension to actual neutral pairs.** Use the original rank-38 discriminant six-space V over F7, of square determinant and minus type, with the corrected ordinary product of neutral fields reduced modulo seven. There are 17,200 maximal totally singular planes H. An oriented true 018 has nonzero square-four residue. It is eligible in exactly 400 planes (its residue lies in the perpendicular of H). If a fixed nonzero isotropic point K is perpendicular to that residue, exactly eight of those planes contain K. These are the physical incidence numbers established and independently enumerated in the [84-line theorem](../2026-12-24-rank38-018-84lines.md); equivalently there are 2,752 points K on the quadric and 50 planes through each, eight points on a plane. For fixed K the choices in K-perp/K perpendicular to a square-four vector form the eight points of a nonsingular ternary conic. Their per-field average over planes is 400/17,200=1/43.

Fix H. Its nonsingular quotient H-perp/H is an anisotropic two-space, isometric to the ordinary sum of two squares over F7 (minus one is nonsquare). Norm-four points come in four sign-pairs. Choose representatives (2,0),(0,2),(3,3),(3,-3), and take the sign of every eligible actual 018 line by its representative. Write k_i for the four populations and a for their sum. Thus the mean of a over the planes is G018/86. Each actual 018 has squared norm 18; absolute ordinary product of distinct nonantipodal true 018s is at most 10 ([global 018 bound](https://github.com/mxym/math/commit/9f9132db)). Absolute products 10, 8, 6, 5 give an actual raw difference or sum of squared norm 16, 20, 24, 26, respectively, and so are forbidden by hypothesis. Within each signed sector products are 4 modulo seven, hence *exactly* 4 or -3. Between either of the first two and either of the last two sectors, the residue product matrix reads (-1,-1; -1,1); ordinary products are **exactly** these integers, since another representative in the possible range would have absolute value 6 or 8.

Let S_i be the actual real sum of the k_i chosen 018s and let e_i count its unordered real product-four pairs. Then T_i = ||S_i||² = 21k_i - 3k_i² + 14e_i. Put X=k_1+k_2 and Y=k_3+k_4. The matrix M=(-1,-1;-1,1)/sqrt(2) is real orthogonal. Expanding the sum, for i=1,2, of the squared norms of S_i minus the ith row of M applied to (S_3,S_4), gives
[
 \sum_i T_i\ge \sqrt{2}XY.
]
No bound on the within-block off-diagonal products is used. Since the two block sums of squares are at least X²/2 and Y²/2, and XY≤a²/4, this gives
[
 14 e_H=14\sum_i e_i\ \ge\ ((3+\sqrt{2})/4)a^2-21a.
]
There is a simple uniform integer price: **e_H ≥ 9a−349**. Indeed A=437/396=(3+140/99)/4 <(3+sqrt(2))/4, and 4 A·4900>147². Thus A a²−147a+4900>0 for every real a. The displayed bound gives e_H>9a−350, so integrality gives the assertion, without first assuming any lower bound on a.

**Reverse price of a real 028.** For one of these pairs f,g the field h=f−g is nonzero of neutral cost 28, and its residue lies in H (the elements had identical images modulo H). It need not be unit. For fixed h up to sign choose one orientation. Each eligible unordered pair of 018 lines counted above gives a unique unordered decomposition h=x+y as two true oriented 018s of product −4 (one is the negative of the originally chosen source). If a decomposition is fixed, there is at most one same-sector unordered pair of lines at any eligible H. There is no factor of two for permuting the summands, and raw 028 is counted unoriented at this step.

Every summand x has x·h=14. If h=u+v is a different decomposition, neither u nor v can be ±x (the positive choice recovers the same decomposition, and the negative choice has product -14 with h). Since x·u+x·v=14, both summands are between 4 and 10 and avoid 5,6,8,10. The only allowed split is 7+7. Choosing one summand from each decomposition therefore gives **mutually orthogonal nonzero-norm-four residue vectors** perpendicular to h. If h is native, at most six such vectors are possible, each eligible at at most 400 planes H. Otherwise K=<h> is a nonzero isotropic point (h²=0 modulo seven); in K-perp/K, these remain orthogonal norm-four vectors. This quotient is nonsingular four-dimensional of nonsquare determinant (split off a hyperbolic plane of determinant -1 from the square determinant six-space). Four orthogonal norm-four vectors would give a basis of square determinant, impossible. There are hence at most **three** decompositions, each eligible in at most eight H containing K. Count actual pairs at actual H, not all decompositions in an average coset. For C028 the raw oriented native count and G028 the raw oriented all-graph count,
[
 \frac1{17200}\sum_H e_H \le \frac{3(G028-C028)}{4300}+\frac{3C028}{43}
 = \frac{3G028+297C028}{4300}.
]
Combining with the integer price gives the new physical row
[
 (3G028+297C028)/4300 - 9G018/86 +349 \ge 0.
]

**Exact global certificate.** The companion standard-library program uses the previously published original [atlas and unrestricted colored rows](../2026-12-21-rank38-unrestricted-colored-cover/), the same pinned input bytes used in the real-slot certificates. Here the dual uses 45 strictly positive rows (the new row, nonnegative physical marked atoms, nonnegative extension-minus-native pair/triple cells and unit populations) and 29 unrestricted equalities (global colored identities and vanishing raw shells). It verifies exactly in all 138 columns that subtracting the priced rows from G337 leaves the constant 53372732/3749. No optimization tolerance, approximate shell count, or program deciding an unbounded search is used in the certificate. Run `python -I verify.py /path/to/original/data-directory`, where that directory contains `atlas.json.gz` and `unres.json.gz`.
