# A secant projection must repeat a label in a marked rank-three case

Author: Zhang, Yongxian.

## Statement

Suppose X is a 118-cap in PG(6,3). Four-spaces have at most 19 points of X and each 19-point four-space lies in hyperplanes of widths 46,43,43,43. Fix the width-46 section H at infinity to be the first marked representative of the low-rank list in mxym/math 5b5421cf4e198aa8faf39171ecad2d2df6d49f89, or one of the eight indexed rows mapping to it. In the representative coordinates the section is the H row of VERIFICATION.txt, and the two distinguished cap points at infinity are

    a = 010120,    b = 122000.

Assume the 72 finite labels x (points (x,1)) have sum T=a and sum of outer products zero, after one common choice of origin. Further assume that at any 18-cut of H with normal s satisfying s·a ≠ 0, its three other hyperplanes have widths at most 43. Only specific such cuts are used below.

**Then the projection of the 72 labels modulo the direction space of the secant ℓ=⟨a,b⟩ is not injective.** This is not an exclusion of repeated-label projections, of the other quadratic class, or of all 118-caps.

common.py uses normalized trits with first nonzero entry one. The exact model is (chart, deletion mask, T index)=(0,21201328,55), as recorded in groups.json (unchanged from the cited computation, zero-based indexing). We check the eight indicated maps on all points and on T, with invertible matrices and full cut transport; the maps extend by leaving the last coordinate fixed. In this chart the section Gram matrix is aaᵀ+bbᵀ. R with rows 000001, 000110, 012122, 101002 projects onto F₃⁴, with kernel the vector span of a,b. There are eight directions in the quotient whose pullbacks cut H in 19 points, thirty cutting it in 16 and two in 10. All are recomputed.

## The nine missing labels

Assume for contradiction that the 72 projections are distinct. The nine missing labels E have zero first and second moments over F₃. Indeed the whole space has zero moments, as do the projections by R a=0 and the quadratic assumption. The row of nine ones and the four coordinate rows on E are mutually orthogonal, including self-pairings. In a nondegenerate space of dimension nine their span thus has dimension at most four. The affine dimension of E is two or three.

If two, E fills an affine plane. The four projective directions annihilating the plane's translation space each have **two** completely filled parallel slices of 27 labels. At least one of the two nonmissing residue values is nonzero.

If three, the evaluations of all affine functions on E give a self-orthogonal ternary code of length nine and dimension four. Its nine generator columns are pairwise independent since each site has constant coordinate one and sites are distinct. Nonzero weights are 3,6,9. On the 40 projective codewords the sum of weights is 9·27=243, and the sum of binomial(w,2) is 36·18=648, by evaluation at one and two sites. Thus the three multiplicities are 3,33,4. Orthogonality with the all-one word forces each weight-three word to be constant on its support. Distinct projective weight-three words have disjoint supports by orthogonality to each other. The three indicators partition the nine sites. A fourth generator must take three different values on each triple because columns are distinct. Consequently, in affine coordinates E consists of three parallel lines with three noncollinear offsets. Indeed the indicators and that fourth generator are evaluations of affine functions, jointly giving an affine embedding of the affine span, with the first three coordinates summing to one.

Of the 13 projective directions annihilating their common line direction, one is constant on E, nine yield residue multiplicities 6,3,0 in some order, and three yield 3,3,3. To see this, send the two independent offset differences to the two coordinate vectors in a three-dimensional quotient. Values on them, up to sign, are zero-zero, one-zero, zero-one, one-one or one-minus-one; there is one direction for the first pair and three for each other pair. Thus **ten** different directions have at least one full 27-label slice.

A direction cutting H in 19 points has exterior counts 24,24,24 by the assumed pencil widths, so cannot have a full slice. At most two directions cut H in ten points. Hence in the plane case at least two 16-cut directions require a nonzero full slice; in the three-line case at least eight 16-cut directions require a full slice of some residue.

## Necessary local tests for a full slice

Fix one of the thirty 16-cut directions u, with h=Rᵀu. Suppose all 27 labels with u·y=r occur. Then the hyperplane G given by h·x=r contains exactly 16 points at infinity and these 27 finite points. Choose a linear section ξ of R. Every lift is uniquely

    x(y) = ξ(y) + i(y) a + j(y) b.

No two finite labels can have difference representing a point of H. For any three distinct coarse labels summing to zero, their lifts cannot sum to zero. These are respectively a forbidden difference of two chosen pairs (i,j) and a forbidden sum of three. The latter uses the linearity of ξ. The cap assumption gives both tests; signs in the difference test are projectively normalized.

There are 121 projective nonzero directions s modulo h. We take the representative with zero in the first nonzero position of h and first nonzero coordinate one. Write m for the number of H points annihilated by both h and s. Each intersection s·x=v within G is a four-space with m points at infinity plus the finite count of that residue. These 121 triples and the section at infinity are all 364 four-spaces of G.

**Nonzero r.** In fact every four-space of G has width at most 18. The ambient Gram matrix is

    S = aaᵀ+bbᵀ+aeᵀ+eaᵀ,

where a,b are extended by zero and e is the last unit vector. For n=(h,−r) we have Sn=−r a. If a four-space in G has width 19, its pencil has all four widths congruent to 118 modulo three. As nᵀSn is the total size minus the width modulo three, each vector in the two-dimensional normal space is singular. By polarization every other normal n′ in it annihilates a; then n′ᵀSn′=(n′·b)² forces n′ to annihilate b too. Thus this four-space contains ℓ. At infinity it has at most eight points (m≤8, directly verified for every such direction). Outside it has at most nine points, since the additional equation is independent on the quotient and there is no repeated coarse label. This contradicts 19. The four-space at infinity itself has only 16. For **zero r** we only use the original bound 19.

**Strips with m=8 and s·a ≠ 0.** For k=0,1,2, the cuts s+kh of H have total size 46+3m−16=54. None can have size 19 because all eight such normals annihilate a. They therefore all have size 18. Use exactly the linear forms as written, without independently renormalizing their signs; the program uses normalized indices only to check membership in the cut list. Their exterior histograms N(k,v) are all the same:

    N(k,v) = 24 + center(−v·s(a)),    center(0,1,2)=(0,1,−1).

Indeed the indicator 1−((s+kh)·x−v)² summed over x gives residue −v·s(a) using the first and second moments. The global width bound on these companions gives N≤25. The three residues at v=0,1,2 are different; the maxima allowed are 24,25,23, whose sum is 72. This forces the displayed counts.

Let A(v) count points with h·x=r and s·x=v. Then

    Σ_k N(k,v+kr) = 3 A(v) + 45.

Points in the slice contribute three or zero, and each of the 45 finite points outside contributes one. If r≠0 the left side is 72, so each A(v)=9. If r=0 the left side is 3 N(0,v), so the counts are 8,9,10 with the indicated phase. For this case we use only the safe relaxation A(v)≤10 in all three residues.

## Search and scope of the certificates

The row labelled 18 in VERIFICATION.txt tests either nonzero residue, with each strip capped at 18−m and the specialized strips at nine. Negating the lifted vectors interchanges the two residues, preserves H projectively, all forbidden differences and sums, and permutes the three entries of a uniform strip. This is a local equivalence, not a claim that negation preserves the prescribed global T. The row 19 uses 19−m and the specialized maximum ten for the zero residue. For that row we translate the full slice to h·x=1 solely to test these permutation-invariant constraints and translate witnesses back. The common translation preserves differences and sums of triples. In both modes a further translation along ℓ fixes the first lift to pair 00; every strip constraint used is invariant under this operation. No translated first or second moment is assumed.

sweep.py builds the actual 27 fibers and nine lift choices each, pair compatibility, third-index and strip tables. Each native input hash is printed. search.cpp picks a smallest remaining domain with a tie-break by accumulated restrictions. It tries every allowed label in that fiber, deleting incompatible choices and, when two members of a triple have been assigned, its unique forbidden third value. It also rejects an assignment exceeding a strip capacity (minimum nine). This is exhaustive, with no deletion by unverified isomorphism. A positive leaf stops that test only; the Python verifier recomputes the native witnesses from the original coordinates. Exceeding the budget is an error, never counted as a zero.

All thirty nonzero tests are empty (2,211,142 nodes). Just two of the thirty zero-residue tests survive the relaxation, directions 0120 and 1102 (total including early exits 2,082,566 nodes). The two 27-vectors lists are actual local lifts satisfying the relaxed condition only; neither is used as a global construction or an exact phase solution. These counts contradict both possibilities for E.

## Separate regression tests on a fixed projected control

The cited low-rank computation also supplied a particular set of 72 projected labels missing the plane p=q=0, where p=0011 and q=0101. control.py independently checks one full nonzero slice for each of p−q,p,q,p+q. In the first, h=012012 in six coordinates, the three specialized strip representatives are 000101,101011,101212. CONTROL.txt lists all 121 representatives. Two weaker lifts demonstrate that the local cap test alone or even the uniform four-space upper bound of 18 alone need not settle this direction. The first has seven width-19 sections. The second has none, but both fail the specialized strip 000101. The bitset verifier works directly on 243 six-coordinate points, with reversed lift order and independent forbidden-pair and triple computations. It reproduces 65,694 nodes in the first constrained slice and 59,081, 76,396 and 82,899 nodes in the remaining three slices using only cap conditions. These four controls are not a replacement for the thirty directions.

## Independent verification

The original `simple55.tar.gz` has SHA-256 `36e7728035954b176f30bece15d687baeda7e5750bfb2a633a45be75abc8443a`. The two checkers were independently rebuilt and rerun, and both outputs matched the original byte for byte. See `independent-replay.log`.

## Replay

Python 3.10+ with assertions enabled, GNU C++17, no third-party modules. In an unpacked directory run:

    sha256sum -c SHA256SUMS
    python3 -B -S -u sweep.py > sweep.out && cmp sweep.out VERIFICATION.txt
    python3 -B -S -u control.py > control.out && cmp control.out CONTROL.txt

The native executable is built in a temporary directory. No previous large census is rerun.
