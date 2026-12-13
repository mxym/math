# The (16,8,8,8) four-cell profile is impossible

Let S be a binary Sidon set of size 76 in dimension twelve, of affine hyperplane width at most 45. Assume its point sum g is nonzero, the second weight bit q on g⊥ has polar rank ten, and q(a)=0 on the unique nonzero radical vector a. Assume the split is 36+40 and the projected 40-side in X=ker(a)/⟨g⟩ has binary second-moment rank two. Use **λ=0** for the mean on the signed chart of [the coset and four-cell theorem](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset).

**Conclusion.** The profile (16,8,8,8) is impossible. Together with [the exclusion of (12,12,12,4)](https://github.com/mxym/math/blob/86c70cdb52e112d9c03e25e762a5cad5f11f25e6/research/theory-2026-12-13/sidon12-size76-40-no-four-cell-of-size-four/README.md), this leaves only (12,12,8,8) under these hypotheses. The other means, the general rank-two 40-side, and size 76 itself are not ruled out here.

The proof has three distinct kinds of witnesses: physical coordinates for translated eight-cells, linear contradictions using their signed Walsh sums, and small sets of planes blocking the lift back to the original eleven-space. The very last test is essential: sixteen projected configurations actually pass the direction and spectral magnitude tests.

## 1. Inputs, including the original point sum

The required pre-projection fact is from [R, §§1–2](https://github.com/mxym/math/blob/3dda7ecbdc9639507fc3509affe1b80912d5db46/research/theory-2026-12-12/sidon12-size76-rank-ten-hyperplane-incidence/rank-preliminaries.md), specifically the last distinction in §2. Each original section sum is 0 or g because a is radical; translations do not affect it. The rank-two 40-side **must have original sum g**. For clarity, R gives bias 1/2 for the projected sign β in rank two at size 40. If the original sum were zero, its eleven-space spectrum F would be divisible by four with quadratic sign γ=(−1)^(F/4) and |F|≤12 off zero. Indeed both lifts of any nonprincipal eleven-space frequency have ambient magnitude at most 14, and the section spectrum is half their sum or difference. The normalized inverse J₀ of γ would satisfy J₀(0)+J₀(g)=1/2. Restriction to the frequencies killing g has rank two, so the rank upstairs is two or four. With η the indicator of the original section's unordered pair sums, averaging

    F⁴=(112−48γ)F²−1152(1−γ)+2048·1200 δ₀

and using the Sidon fourth moment 3·40²−80 gives

    16J₀(0)+2∑ηJ₀ = −4.

In rank two the nonzero inverse entries have magnitude 1/2 and J₀(0)≥0; in rank four the magnitude is 1/4 and J₀(0)=1/4. The total inverse sum is γ(0)=1 and the absolute masses are 2 and 4, respectively. Hence the displayed left side is at least −1 or 1, a contradiction. We use the original sum g in §6, not a projected sum assumed to survive a quotient.

Suppose now the profile is (16,8,8,8). Use the anti-radical labels of the [cut lemma](https://github.com/mxym/math/blob/3dcd8578f9c256818e21cba5f3a58b04b5000c10/research/theory-2026-12-13/sidon12-size76-q0-40-anti-radical-cuts/README.md), translating so the sixteen-cell is at 00. In a binary eight-space E the four cells P,A,B,C have outer labels 00,01,10,11, respectively. They are zero-sum individually. The forty projected points are distinct even modulo the distinguished two-space W≤E. Every nonzero X direction occurs at most twice among unordered pairs, because there are only two lifts along g. In particular this applies to directions in E using all four cells together.

The sections P∪A, P∪B, A∪C, B∪C each have nonprincipal spectral magnitudes at most eight in their nine-space. We use the [absence of full-rank 24-cuts](https://github.com/mxym/math/blob/4c6a717534c41eb838841ea7448a877bb55d5669/research/theory-2026-12-13/sidon12-size76-40-no-full-rank-24-cut/README.md) for P∪A and P∪B. The size-16 cell can be fixed to one of the [33 representatives](https://github.com/mxym/math/blob/f53c2a3d4f6a8ef8ee477f9ff029aa4fb7520010/research/theory-2026-12-13/sidon12-size76-40-thirty-three-sixteen-cells/README.md). Their centres.txt is the only input table, included byte for byte. Every affine change used on P acts on the whole common space. The positions over a label l transform by

    x ↦ T x + b + h(l),                                                 (1)

where T is a common invertible linear map on E and h is a linear function of the two label bits. In particular T transports W and induces the dual change on frequencies. Taking h arbitrarily permits arbitrary shifts of A and B while P stays fixed, but forces the corresponding shift of C. Once A and B are put in their translated representatives, every remaining shift of C must be covered.

Write v_i for cell Walsh sums on E*, g_i=v_i/4 modulo two. The cell sums and sizes give quadratic g_i of zero constant, as in the 24-cut note. Write H_P for the nonprincipal P frequencies of magnitude eight and H_i for the **whole** subspace of magnitude eight for i=A,B,C (so including zero). H_i is the annihilator of the within-cell direction span. No two cells can both have magnitude eight at one nonzero t. Indeed the four extensions to X give a four-entry Hadamard transform of the cell values. On the positive sign sheets of β all four extension magnitudes are 0 or 8; on the negative sheet they are 4 or 12, at most two being 12. The last assertion uses the other side: 12 forces zero spectrum on the 36-side, hence positive signed-chart sign there, and the sign reverses along each of the two extension bits. Thus the sum of squares of the four cell values is at most (2·12²+2·4²)/4=80<128.

## 2. One adjacent eight-cell

Use A; B has the same input conditions. By [the eight-cell dimension lemma](https://github.com/mxym/math/blob/2bf1faef936f51d108b30e3daa5029a0401ba292/research/theory-2026-12-13/sidon12-size76-40-twelve-adjacent-eight-pairs/README.md) the direction span dimension is six with no planes, or five with two planes. Write m=dim H_A, thus two or three. For an eight-cell define m_A(x) as the number of unordered pairs of direction x. With g_A also read as a 0/1 function,

    v_A² = 16 g_A + 64·1_{H_A},
    transform(v_A²/16)(x) = 128 at zero, 32m_A(x) otherwise.          (2)

Hence g_A has weight 112 or 96, respectively. It vanishes on H_A and is constant on its cosets, since v_A changes at most by a sign there. By the two extensions in P∪A, H_A minus zero is in the zero set of v_P, and g_A vanishes on H_P.

Enumerate these two- and three-spaces and solve the homogeneous binary equations for g_A in the eight linear and 28 squarefree quadratic coefficients: impose its zero values on H_P and on the chosen H_A basis, and zero polar pairing of this basis with every coordinate vector. The binary kernel in arms.py pivots on the highest set bit, sets one free bit at a time and solves upward, giving all sums of the free generators. For a two-space the nonzero elements are x<y<x+y. For a three-space take the two least nonzero elements x,y, then the least z outside their span. Every label with leading bit no higher than that of y is in the span of x,y by eliminating that bit and using minimality. Thus z>x+y, and the three other translates of z exceed it. These are precisely the enumeration rules.

Check the weight, nontrivial radical of g_P+g_A (the cited rank obstruction), integrality and capacity from (2), and the 24-cut plane identity

    2 + (1/16)∑ (−1)^(g_P+g_A) = p_P + 2(m−2) + ∑ m_P(x)m_A(x).

This is the fourth moment on the left and the two internal plane numbers plus all mixed 2+2 pairings on the right. Here p_P counts internal P planes. Finally reconstruct A and test the actual cross-cell pair bound in P∪A.

### Why the physical recovery is unique up to translation

In dimension six the only nonzero augmented dependency is the all-ones word. The 28 pair directions are the edges of a complete graph on the eight points. The sum of two different directions belongs to the list if and only if the edges share an endpoint. In fact disjoint edges would give an equality between a four-set sum and a pair sum, a forbidden nonempty dependency of size at most six. Translate one vertex to zero: the remaining seven points are a star of edges. To recover such a star, choose any adjacent pair a,b of edges via the sum test. The common neighbors are the other five edges through the shared vertex and the edge a+b opposite it in the triangle. Discard that last edge. Adjoining 0,a,b to the five neighbors gives a translated copy of the cell, for *every* realization of the table.

In dimension five the two planes are complementary by the dimension-two dependency code. Their direction spaces have trivial intersection, since a shared nonzero direction would have multiplicity four. Their relative offset is outside the sum of their direction spaces by affine dimension five. The twice-used directions therefore consist of the two triples of plane directions, recovered by testing sums within these six elements; no cross sum belongs to the six. Every once-used direction is an offset between the two planes and can be used to place the second relative to the first. This recovers the cell up to translation and an immaterial interchange of the planes.

In both cases physical() checks that the recovered eight points have the input pair table. Thus there is no discarded choice of a second cell with the same spectrum squared but different geometry. The same recovery is used later for C.

    m    spaces   quadratics   weight   rank   capacity   planes   physical
    2     21201        67939     3036   3001       3000     3000       1030
    3      9098        13631      905    905        819      819        819

## 3. One common symmetry group for an ordered pair

For each fixed P the generator columns of its seven-dimensional dependency code are distinct and span the seven-space. As P is given with the last nine positions the coordinate vectors of E followed by zero, the generator in the form [I₇ | T] is recovered by reading the eight bits of the first seven points and completing the ninth tail column by zero XOR. Every affine automorphism of P permutes its positions and so corresponds to an invertible linear map on the seven-space preserving this column set. Conversely any such map permutes the columns and preserves the dependency code, hence preserves the orthogonal augmented evaluation code and acts affinely on P.

The program aut.cpp assigns images of the seven basis labels in sequence, trying each of the sixteen labels at each step. On each enlarged span it requires injectivity and the exact membership equivalence for the column set. The map on the previous span has already been checked; on the translated half it suffices to exclude zero and enforce membership point by point. Any overlap of the two halves would put zero in the translated half. Every full assignment therefore gives an automorphism, and none is missed. It is converted to a physical affine map using the eight coordinate points and the origin, and checked on all sixteen points and for bijectivity. The 33 group sizes sum to 16,552. In particular models 24 and 32 have groups of orders 6,144 and 5,760.

The coordinates in arms.txt fix a translation representative. Stabilization of an arm here means stabilization of its **translation class**, not pointwise fixation. Its unordered pair-direction multiset is a complete key by the recovery above. For each P, first enumerate orbits of A under its full actual group, then for each fixed A representative enumerate B under the stabilizer of A. Formula (1) allows their two translation adjustments simultaneously. There is no independent choice of linear basis and no quotient by exchanging A and B. Every image is recorded with a group element. direct.py verifies the stored actions on actual points up to the allowed shifts, including the fixed arm at the second layer, and checks complete coverage at both layers.

The 1,849 A rows yield 52 first representatives. There are 1,382,191 raw ordered pairs with the two cells chosen on the same P, represented by 1,892 second-layer rows. Reject nonzero common high frequencies (1,424 rows), then joint over-capacity within the three cells (30), then over-capacity among A+B directions (57). This leaves 381. These checks concern the three known cells only; the same full pair test is also checked literally on the 32 known points with their labels.

## 4. Common W and the missing cell

For each retained pair take every unordered u<v with u,v,u+v unused by P,A,B. This is the complete enumeration of marked W for which the nontrivial character ξ of the signed chart is negative at u,v, since these are exactly its two negative points and W is their span. Unused directions are necessary by injectivity modulo W. Put Δ(t)=(t·u)(t·v). Since all extensions of t have the same restriction to W and Walsh signs disappear modulo two after division by four, the negative locus of β gives

    g_C = g_P + g_A + g_B + Δ.                                      (3)

Require g_C to vanish at the nonzero high positions of A and B by the two cuts A∪C,B∪C, and check its weight 112 or 96. In these cases the polar radical has dimension two or four by the quadratic sign means 1/8 and 1/4. The corresponding H_C has dimension two or three; enumerate every such subspace in the radical whose nonzero members have v_A=v_B=0 and are outside H_P. This uses the same cut and no-double-high arguments, without choosing any phases for C. Apply (2) to C, require its pair table to vanish on W minus zero, and test joint capacity inside all four cells. For every survivor the physical recovery gives an actual eight-cell with the specified table, parity and high positions.

    P     AB    marks   high zeros   weight     H_C   C recovered
    0      4     9096         1320     1008       0             0
    5      2     3936          356      104       0             0
    11     1     1542           87       49       0             0
    24    33    57363         1937     1627     234            20
    25    19    33129         1502     1032      32             0
    26    36    51978         2759     1656       0             0
    32   286   419673        36148    32890    3340          3024
    all  381   576717        44109    38366    3606          3044

Among the 3,606 systems, 468 fail projection by W and 94 more fail combined capacity. The checks in direct.py also use Parseval on W⊥ for the former and scalar character sums on occupied directions for the latter. The resulting 3,044 rows contain recovered point coordinates, but C is still only fixed up to translation. They are not solutions to the physical problem.

## 5. Actual relative positions

Keep P,A,B at their specified positions. All remaining placements of the fourth cell have form C+r for r in E, by (1). In particular no arbitrary phase is introduced for an individual frequency. For each t with

    |v_P(t)|=|v_A(t)|=|v_B(t)|=|v_C(t)|=4

we have Δ(t)=0 by (3), and t is nonzero. The four extension values are the four Hadamard sums of v_P,v_A,v_B,(−1)^(t·r)v_C. If the product of their four input signs were positive, that sign vector would be a Hadamard row or its negative (exactly the eight even patterns). One extension would have magnitude 16, contradicting the bound of eight on the positive sheets. Thus the product has to be negative, i.e.

    t·r = 1_{v_P(t)v_A(t)v_B(t)v_C(t)>0}.                             (4)

The program writes a contradiction for each inconsistent system as a list of frequencies with XOR zero and right-hand-side XOR one. All twenty rows from P=24 and 3,008 from P=32 fail. On each of the remaining sixteen rows there is precisely one shift satisfying (4); the separate scalar checker recomputes all right-hand sides directly from the physical points, checks every contradiction list and tests all 256 positions on each non-rejected row. For example on input row 212 the frequencies 31,44,51 have right-hand sides 0,0,1; on row 384 the frequencies 6,128,134 give 0,1,0. In both triples the frequency XOR is zero.

## 6. The lift obstruction

Each remaining row in aligned.txt gives forty actual points of X. Their directions have multiplicity one 624 times and two 78 times, yielding 26 planes. Their absolute Walsh values in X have counts

    magnitude       0     4     8    12    40
    count         312   208   455    48     1

and the marked sheets give the required magnitude ranges. These checks alone cannot reject the configurations.

Take a linear section of ker(a)→X. The lifts of the forty points differ from the images under this section by bits b_i times g. As the original section has sum g by §1, the sum of all forty bits is one. For **every** four-point plane in X the sum of the four bits must also be one: the four lifts sum to zero or g, and zero would violate the Sidon condition. These statements are invariant under all affine re-coordinatizations of the projected points, since the sets in these equations have even sizes.

For each of the sixteen aligned rows, plane-certificates.txt gives twelve concrete planes with this property: thirty-six points occur once and four points occur three times. In particular every point occurs oddly. Adding the twelve plane equations therefore gives the sum of all forty bits equal to zero, a contradiction. The terminal checker enumerates the planes directly from unordered four-subsets; it verifies both the actual plane equations in X and the odd coverage without relying on the elimination code which found the certificates. This is the only step that uses the forced original sum rather than the projected sum, and completes the exclusion.

## 7. Replay

Use a working copy in an empty directory with Python 3 supporting int.bit_count and a C++17 compiler. Keep assertions enabled. Run `bash replay.sh`; it rebuilds all stages from centres.txt, including the two small pilot comparisons, and verifies SHA256SUMS. Reference scripts are single-process; the main Python stages used roughly 2.6, 0.5, 3.1, 2.6, 0.5 and 0.6 CPU seconds respectively for arms, pairs, cw, direct, linear and align. The generator aut.cpp took about 0.3 seconds after compilation. The guard in cw.py at 19 CPU seconds is a failure guard, not a stopping rule; the complete run ends with END 381. The terminal parity certificates alone may be checked with `python3 -BS check_planes.py` using just aligned.txt and plane-certificates.txt. All reference processes exited zero.

Binary vectors and masks use bit zero least significant. In the complete X coordinates the inner eight bits are E and labels P,A,B,C contribute 0,256,512,768 respectively. All indices and line indices below are zero-based.

* centres.txt is the fixed input of the 33-model theorem. arms.txt gives P index, local arm index, m, 24-cut plane count, parity mask, eight positions, and the nonzero high positions. In arms.log each P index and p_P is followed by the seven columns of §2 for m=2 and m=3. The checks use the exact input hash.
* aut.txt gives P index, origin image, and the eight images of basis vectors under the linear part. aut.log gives the P index and counts at depths zero through seven. In maps.txt each row is P index, layer, fixed A (−1 if none), representative, target and global zero-based aut.txt row. The group element maps representative to target up to translation and preserves the fixed A class when present. a-reps.txt gives P, A representative, orbit size, stabilizer size.
* ab.txt gives P, A and B indices, first and second orbit sizes and outcome. In pairs.log the columns are P, arm count, group order, first and second representative counts, common-high, internal-capacity, cross-capacity failures, open pairs and open pairs weighted by both orbit sizes. No coverage is merged across P indices.
* cw.txt uses stage rows with P,A,B indices followed by their actual 16+8+8 positions. A hi row gives those indices, u,v, g_C as a bit mask, status and the nonzero C-high positions. A pass row is immediately followed by cell with those indices, u,v and the eight positions. In cw.log the three indices are followed by the five columns after AB in §4. The two pilot entries use the same convention as this full run.
* relations.txt and solutions.txt give the cw.txt line number of the cell, P,A,B indices, u,v, number of equations, number of following entries and the entries (frequencies giving a contradiction or the actual solution shifts). The optional pilot on rows 212 and 384 archives the first failing frequency and signed values at each of their 256 shifts. Only the full pass supplies coverage.
* aligned.txt gives the cell line number, P,A,B indices, u,v, shift and all forty encoded X points. The points rows in plane-certificates.txt repeat the line number and the same forty points. Each plane row supplies the line number and four distinct zero-based point indices. The physical verification uses these point indices, not the order in which a direction table happened to enumerate its pairs.
