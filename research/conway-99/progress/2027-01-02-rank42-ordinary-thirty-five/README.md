# Rank 42: at most 35 ordinary 016 axes

Zhang, Yongxian. Conditional on an SRG(99,14,1,2) of Seidel rank 42, the **whole graph contains at most 35 ordinary 016 axes**, regardless of palette. No existence or obstruction for the remaining 35 is claimed.

By the [heavy-edge dichotomy](../2027-01-02-rank42-ordinary-heavy-bank/README.md) at 24 or more all ordinary fields can be put into two mutually perpendicular families of pairwise real product +2. The [coherent eighteen bound](../2027-01-02-ordinary-cut-cap18/README.md) gives at most 18 in each family. It is enough to exclude eighteen in both. Use the [central weight theorem](../2027-01-02-ordinary-eighteen-central-weight/README.md): at least 37 of the 99 sites lie on exactly three fields in **each** family. Call these sites central.

## The residual projector and its integer rows

Write m,n≤6 for the two multiplicities and e,f for the signs of the corresponding coherent orientations at a site. At unoccupied sites of either family complete that sign arbitrarily. Write s=em,t=fn. For each family separately the sign sum has absolute value at most three, there is at most one empty vertex and at most one six-site; see the [edge ledger](../2027-01-02-ordinary-eighteen-edge-ledger/README.md). The cross-family scalar product gives Σst=0. Each family also gives Σm=288, Σm²=900, Σs=0 and the respective n,t equations.

Let P=(27I−9A+J)/63 be the physical rank-44 orthogonal projector. Project off the 36 independent fields, whose Gram is two blocks 14I+2J. In the eight-dimensional rational residual space let Z be the Gram of the resulting 99 site projections, using the ambient form multiplied by 3150. Then Z=3150 times the residual orthogonal projector, Z1=Zs=Zt=0, Z²=3150Z, and
```
Q(y) = Zyy = 25(56−9(m+n))+9(m²+n²).
```
For a central site x, let (a,b) be its signs in the two families. For a *different* site y let h denote adjacency, and let i,j be the two numbers of fields present at both sites. Then
```
Zxy = 50−450h−225(ae i+bf j)+27(as+bt).
```
This is the direct projection formula using (14I+2J)⁻¹=(I−J/25)/14. Here i≤min(3,m) and j≤min(3,n). Along an actual edge no common field has the same sign at both sites. On a nonedge with equal signs in a family there can be at most two common fields: a repeated same-shore pair must be a private diagonal in both fields, using different common neighbors, and the nonedge has only two common physical neighbors. See the [rank-free no-light theorem](../2027-01-02-all-rank-ordinary-no-light-pair/README.md). We impose no correspondence between these choices at different anchors. For y=x the diagonal 212 is included by allowing the numerical off-diagonal option h=i=j=0; this is only an inclusion of its dot product, not an assertion about its actual intersections.

All central points have squared residual length 212. Two in the same sign class either have the same residual vector (dot 212) or dot −13. This follows from their dot congruence modulo 225 and Cauchy. Equal residual in one sign class forces h=i=j=0: the shared triples of either family are disjoint. **At most six physical sites** can give that same residual vector. A single sign flip between two central points gives dot 50 or −175, two flips give −112 or 113. Thus a residual vector at length 212 cannot appear under two different central sign patterns.

## Enumerating the central span

Let r be the actual real dimension spanned by the central residuals, 1≤r≤8. Choose a basis of r actual central sites and keep its ordered two-sign patterns; the sign flips of entire families and their interchange act on the four patterns. The generator retains a lexicographically maximal count tuple under these eight symmetries, processes patterns in decreasing population order, and sorts each class by its bit mask of products against **earlier classes only**. This can always be done successively: a permutation inside the current class does not change products within it (all nonidentical residuals there have product −13); it merely permutes the still-free coordinates of future classes. It does not assume that every resulting basis is canonical; extra representatives are harmless. Extend the basis only when its next leading determinant is positive. The adjugate update is exact fraction-free Schur complementation, starting with empty determinant one.

The eight-dimensional rational residual has square determinant class. Indeed, the [44-site minor identity](../2026-12-22-point-gram-square-minors/README.md) gives a square determinant for any nonsingular 44-site principal block at Seidel rank 42. The scaling in dimension 44 does not change that class. The perpendicular sum of the two 18-field blocks itself has square determinant (the two determinants are the same), and scaling in dimension 36 again preserves squareness. Taking rational orthogonal complement gives the assertion. Consequently, at r=8 only bases of square positive determinant are eligible. At r=7, appending *any* site has either zero or positive-square determinant. No square test is imposed in dimensions six or smaller.

For each basis Gram G and test site y, enumerate the dot row v from the formula above. Every prefix must be positive semidefinite with that site. The computed numerator
```
q = Q(y) det(G) − vᵀ adj(G) v
```
is nonnegative. Since r is the actual dimension of the **whole** central span, q must be zero when y is central, even if r<8. With G nonsingular, v uniquely determines a central residual inside the span. Hence each central candidate column is usable at most six times. At r≤4 the complete enumeration gives at most 1,2,4,6 possible central residues respectively, not enough to account for 37 sites. In the remaining dimensions the same count sometimes finishes the case.

## Whole-graph integer certificates

For the other bases retain all possible (m,n,e,f,v) column types for each of the 99 physical sites, with repetitions allowed in the integer demands. For anchor i define
```
H_i(y) = (50+27(a_i s(y)+b_i t(y))−v_i(y))/225.
```
The dot formula, including the anchor diagonal, makes this an integer. The projector identities give
```
ΣH_i=22,    Σs H_i=108a_i,    Σt H_i=108b_i,
ΣH_i H_j = (3150Gij+247500+656100(a_i a_j+b_i b_j))/50625.
```
For the last line use Σv_i v_j=3150Gij, Σs²=Σt²=900, and Σst=Σs=Σt=Σv_i=Σs v_i=Σt v_i=0. No conjectural bound on a multiplicity or graph realization enters. Include the two sign-sum bounds, empty and six-site caps, at least 37 central sites, and the six-per-central-column bound. A certificate is an integer row price which is nonnegative on every site column, has nonnegative coefficients on the upper-bound slack coordinates, but has a strictly negative target value. There is no solver in verification. In particular no inert-prime, numerical tolerance, guessed extension, or duplicate-feature assumption is used.

`python3 -IBu verify.py` regenerates every Gram, physical site row and integer price check (Python 3.10+ and C++17 with 128-bit integer support). Optional `--rank 1` through `--rank 8` replays just the specified **central-span dimension**, not the Seidel rank. Integer square roots in C++ are corrected on both sides by exact multiplication. The lengths 1,5,13,52,85,35,31,1 are the complete basis enumeration after the stated reductions, not a sample. Each table row is only a necessary condition; no arithmetic survivor is asserted to be realizable.
