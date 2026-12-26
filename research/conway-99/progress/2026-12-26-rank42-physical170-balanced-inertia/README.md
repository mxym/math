# The physical price-170 defect has balanced inertia (2,2)

Zhang, Yongxian

On the selected rank-42 determinant-49, no-Fano N333=412, (M,S)=(0,1) station face, assume the **physical** price E=170. The [real-rank theorem](https://github.com/mxym/math/commit/1cd23a808cd7bdc2e28196001a74a7c43f9d652b) gives a four-dimensional integral defect supported on one container of at most 28 sites, and its [determinant floor](https://github.com/mxym/math/commit/28bfbfd62ca405e70610d60f043b7da0fdd335ab) already excludes positive semidefiniteness. We exclude both unbalanced indefinite signatures, so **K has exactly two positive and two negative eigenvalues**. The balanced case is not excluded; neither is the whole physical price or the graph.

## Small true fields on the common support

All fields in W=(im_Q K)∩Z⁹⁹ are neutral integral −4 fields supported on the same at most 28 sites. Their squared lengths are even, nonzero minimum is at least 22, and square 24 is absent. The 022,026,030,032 fields are unit: a double translates by a station to charge ±1 with square 17,21,25,27 respectively, all impossible; larger entries violate the same floor. Thus W has no vectors of square 30 or 32 since signed unit fields of those norms need 30 or 32 sites.

Every 028 is either unit or has just one double. Indeed a double, oriented positive, translates to a negative charge-one square-23 field, so the original is d_p−d_q or d_p−s. The station differences have square 42 or 56 for distinct stations. In the latter case square 28 requires s(p)=1. The six positives of s are independent, so there is a single double and 24 odd sites. For the unit case there are 28 odd sites. These use the same [short-shell and unique-extra inputs](../2026-12-25-rank42-412-real-two-022-axes/).

For any two different unoriented fields of squares at most 28, their odd supports have symmetric difference at least eight. If equal, change one sign to make their dot product nonnegative; their half difference would be a nonzero integral neutral field of square ≤14, impossible. Otherwise the difference modulo two is a nonzero 0/1 support S with every vertex seeing an even number of its sites (A g=−4g). Take p∈S: each of its 14 neighbors must see a second S point; each other S point shares at most two neighbors with p. Hence |S|≥8. Two 026s, or a 026 and a 028, cannot fit: their odd support weights are 26 and 26/24/28 on ≤28 sites, giving distance strictly less than eight in each case.

Distinct 022 fields within the common support have absolute product **at most five**. The global upper bound is nine. Orient a pair to product j≥6. Their support intersection is at least 44−28=16, yet their difference has square 44−2j=32,30,28,26 for j=6,7,8,9. These differences have at most one double (only the 028 case can have one). Each opposite-sign overlap contributes a double, so the total overlap equals j+2·(opposite overlaps)≤10. Contradiction.

## Real and modular necessary spectrum

Use the saturated basis H, G=HᵀH, integral symmetric even L with K=HLHᵀ, and B=(F−56I)|W. Thus B is G-self-adjoint and B²−49I=LG. The last matrix shares the four nonzero eigenvalues of K. Also tr B²=366, det G≥65450827/968, and G,L have rank two modulo seven. Indeed W mod seven contains the physical plane im Φ, and all pairings of neutral integral fields factor through the two-dimensional native residue, so the dot restriction has rank exactly two. Its native radical consists of h with Qᵀh=0 mod 7, since the true 022 residues span the native plane. Therefore **Fh=0 there**; on im Φ, F acts as −I. This last radical argument is needed in dimension four: B²=0 on a two-dimensional radical is not alone enough to conclude B=0 there. Thus B mod 7 has two 0 and two −1 eigenvalues, with both eigenspaces of dimension two.

Write f(x)=x⁴−h x³+p x²−c x+t for the characteristic polynomial of B. The remaining 40 dimensions of the whole real −4 space have B eigenvalues ±7, and its full trace is −44. Hence h+44 is divisible by 14, |h|²≤4·366 and 2p=h²−366. Arithmetic/geometric mean and Cauchy give |t|≤366²/16 and |c|≤4(366/4)^(3/2): for the latter bound use the elementary symmetric mean of order three of the four squared roots. We also have c≡0 mod 7, t≡0 mod 49 and f(−1)≡0 mod 49 by the two respective modular nullities. In fact c is even. Over F₂ the block matrix [[xG,I],[I,L]] is alternating, so its determinant det(I−xGL) is a polynomial square (Pfaffian). Thus the characteristic polynomial of LG is a square mod two. In characteristic two the characteristic polynomials of B² and B have identical coefficients, and x↦x+1 preserves squares, proving the claim for f.

The checker iterates all h,p,c,t with these bounds. To reject nonreal-rooted choices it checks positive semidefiniteness by exact Schur complements of the 4×4 Newton-sum matrix (s_(i+j)) for i,j=0,…,3. This test is necessary since the actual real roots give a real Vandermonde Gram. For real roots the number of positive roots of char(LG) is exactly its coefficient sign variation (Descartes on the polynomial and its reflection; all roots are nonzero). That polynomial is [(x+49)²+p(x+49)+t]²−(x+49)[h(x+49)+c]². For either unbalanced signature det(LG)=f(7)f(−7)<0. Enumerate all its factorizations det G·det L with the preceding floor, both factors divisible by 49 and congruent to 0 or 1 mod 4: the determinant of a symmetric even-diagonal 4×4 integral form mod four is the square of its signed Pfaffian (expand the determinant, or pair the determinant terms). To see the implemented bound |det L|<1100 covers all cases, negative eigenvalues of K have absolute value ≤49 since K|W=B²−49I. With three negatives the positive eigenvalue ≤317 and |det K|≤317·49³. With one negative the three positives sum to at most 219, giving |det K|≤49·73³. Divide by the lower bound for det G.

## A complete four-dimensional basis domain

Choose a projected-shortest successive basis, by recursively taking a shortest vector in each projected lattice and lifting, size-reducing all Gram–Schmidt coefficients to absolute value ≤1/2. Signs of the last three basis vectors can make their first inner products f,e,g nonnegative. Each squared Gram–Schmidt length is at least 3/4 times the preceding one, since the lifted vector in the preceding projected lattice is no shorter than its shortest vector. Thus for prefix Gram
```
 T=[[a,f,e],[f,b,d],[e,d,c₀]],   V=ab−f²,   W₃=det T,   D=det G,
```
we have 3⁶a⁴≤4⁶D, 27V³≤64a²D, 3W₃²≤4VD, 4aW₃≥3V², 2|ad−fe|≤V. Also a≤b,c₀ and f,e≤a/2. The finite loop endpoints 50,120,200 cover the ranges: the enumerated D values are <180000; the first two inequalities bound a<33 and V/a<27, hence b<36. The third bounds W₃/V<27 (V≥3a²/4); adding the two squared projection corrections ≤a/4+V/(4a) leaves c₀<43. The test may deliberately retain non-shortest prefixes.

For a fourth column of pair products r=(g,h₀,j), the size reductions are 0≤g≤a/2, 2|ah₀−fg|≤V, and
```
  2|aVj−Veg−(ad−fe)(ah₀−fg)|≤aW₃ .
```
The fourth diagonal is determined as (D+rᵀadj(T)r)/W₃. Test the evenness, minimum and stated absent short squares, and the necessary modular Gram conditions (rank ≤2, its binary principal minors squares or zero). Test the short physical constraints above on the ±1 linear combinations in each candidate basis; nothing is assumed when a test vector is not included.

For signature (1+,3−), 52 (polynomial,det G) pairs and 40 different determinants enter. First using only the previous unrestricted 022 pair cap nine, there are 92 ternary prefixes and just 15 quaternary Grams, of determinants 126224,127596 or 169344. Each has all basis norms 22 and contains a pair of absolute product eight, impossible by the actual support overlap above. Repeating directly at cap five retains 37 ternary prefixes, zero full Grams. For signature (3+,1−), the 127 (polynomial,det G) pairs, 102 distinct determinants, yield **no ternary prefix** at cap five. Search is entirely necessary-condition overcoverage, using no assumed graph automorphism. Together with the earlier exclusion of semidefinite K this leaves only the balanced inertia.

Run `python -I -B verify.py` (NumPy; no numerical eigenvalue tests or optimizer).

Independent complete cold replay: PASS. (1+,3−) weak domain 52/40/92/15; strong actual-overlap domain 52/40/37/0. (3+,1−) strong domain 127/102/0/0. Only (2+,2−) remains.
