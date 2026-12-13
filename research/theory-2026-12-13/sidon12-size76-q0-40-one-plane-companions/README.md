# Both physical companions have exactly one plane

Keep all [physical companion hypotheses](https://github.com/mxym/math/tree/5ac28b07ebac63fdd231ca894d4d89dc2c977dd3/research/theory-2026-12-13/sidon12-size76-q0-40-physical-companions). In binary dimension twelve suppose a size-76 Sidon set has affine hyperplane width at most 45, total sum g nonzero, polar rank ten, q(a)=0 at the nonzero radical vector, and split 36+40. Assume rank two on the projected 40-side with image W, signed λ=0, and cell profile (12,12,12,4). Write P=L, A, B, C for the cells in their common E coordinates at labels 00,01,10,11. Let p_i denote internal planes of cell i. Let D_A count planes in B∪C and D_B count planes in A∪C.

We prove **p_A=p_B=1**, hence D_A,D_B are in {4,6}. The exclusion uses neither a change of coordinates on one cell while keeping another mark fixed, nor a census of unmarked projections treated as physical extensions. It does not establish nonexistence of the profile.

## 1. Bounds from the inverse signs

We use [the rank and four-plane obstruction](https://github.com/mxym/math/blob/684aaec7479d293348add54ef848cc08736974e4/research/theory-2026-12-13/sidon12-size76-q0-40-companion-rank-at-most-four/README.md) and [the lower bound D_A,D_B≥4](https://github.com/mxym/math/blob/69dd60a4b50d3b0890a6d154d02bae9b63df59c7/research/theory-2026-12-13/sidon12-size76-q0-40-no-three-planes/README.md). For each cell i let v_i be its Walsh sum, g_i=v_i/4 modulo two and M_i its binary second moment, the polar tensor of g_i. Their sums are zero individually. The frequencies are in E*, with dim E=8.

Let J₀,J be the normalized inverse transforms of the signs for P∪A and T=B∪C respectively. Both sections have one further cell bit; since the Walsh sums of individual cells are divisible by four, the signs are independent of that bit and their inverse transforms are supported in E. The signs on E* are (−1)^(g_P+g_A) and (−1)^(g_B+g_C). For each section of size n=16 or 24 the spectrum F has magnitudes 0,4,8 off zero and satisfies

    F⁴=64F²−384(1−γ)+(n⁴−64n²)δ₀,       γ=(−1)^(F/4).

Average over 512 frequencies, using the fourth moment 3n²−2n+24p for p planes, and note that no A pair uses a nonzero L direction. This gives

    J₀(0)=(1+p_A)/16,         D_A=2+16J(0).

The sign multiplier changing one cut into the other is negative precisely when the frequency restricts to the distinguished ξ on W. If u,v are the two W elements with ξ negative, its inverse is (δ₀+δ_u+δ_v−δ_{u+v})/2. Therefore

    J(0)=[J₀(0)+J₀(u)+J₀(v)−J₀(u+v)]/2.                     (1)

For either companion the physical lift classification gives p_i in {0,1,3}. All nonzero values of J₀ have magnitude J₀(0) by the quadratic Walsh formula. Thus D_A≤2+2(1+p_A)≤10. As D_A≥4 and J(0) is a positive power of two with integer exponent, the possibilities are 4,6,10.

If p_A=0, the physical support of M_P+M_A has dimension eight. Equality D_A=4 in the upper estimate forces 16J₀ at u,v,u+v to give +1,+1,−1 respectively. Hence W is nondegenerate for the inverse symplectic form: completing the square identifies those three sign bits with the dual quadratic, giving polar pairing one at u,v. The restriction of the original polar form to W^⊥ is then nondegenerate of dimension six, since this annihilator identifies with the symplectic complement of W. This contradicts the bound four on the projected tensor. Thus neither companion has zero planes.

It remains to exclude p_B=3 for the possible values of D_A. The case D_A=4 is already excluded by the rank and four-plane obstruction. We now cover 6 and 10. Only the geometry of T will be needed.

## 2. Cut equations

Both 12-cells of T span E affinely because their transform sums **and** differences have magnitude at most eight off zero. Suppose B has three planes. They are disjoint and their two-dimensional directions U₁,U₂,U₃ form a direct sum U of dimension six, with the relative offsets independent modulo U. Indeed the augmented affine-dependency code has dimension three, contains the all-ones word, and its three complementary pairs are exhausted by the three plane indicators and complements. An intersection in one point would give a weight-six word, and sharing a pair would give three physical representations of one direction, impossible since a nonzero direction has only two lifts along g. Affine spanning gives the direct-sum and offset assertions.

Thus we may use the common coordinates

    U_i=⟨a_i,b_i⟩ with basis pairs (1,2), (4,8), (16,32),
    B = U₁ ∪ (64+U₂) ∪ (128+U₃).

Integers are binary vectors with bit zero least significant, and addition is XOR. The linear coordinates on C and all direction data transform by the same map. The separate origins do not enter the tests, which use within-cell directions, even-frequency parities after division by four, and magnitudes. Each permutation inside a plane is affine in its two coordinates; independent changes of basis in each U_i and shifts of its origin are realizable by the common linear part on U and the two relative offsets plus a translation. Permutations of the three planes are likewise allowed.

Write H for the linear support of J. From J(0)=(D_A−2)/16 it has dimension four or two, respectively. On H write S=2^(dim H/2)J and extend it by zero. This is a nondegenerate quadratic sign on H with S(0)=1, by completing the square. The sum of S is 4 or 2 since the original sign at frequency zero is positive.

Inverting F³=(40+24γ)F+24·512 δ₀ for T and subtracting the 70 repeated-index triples gives for each x in B its T-plane degree d(x):

    1+d(x) = 4 ∑_{y in B} J(x+y).                                (2)

Only B contributes because of the cell bit. Every d(x) is at least one by the three B planes. The total is 12+2(D_A−3−p_C), since mixed planes are split 2+2. Consequently

    p_C = D_A+3 − (1/2)∑_{x in B} d(x).                         (3)

It must be between zero and three, the latter by the dimension-three augmented dependency code. The computation below checks that all surviving cases have p_C equal to one or three.

## 3. Four-dimensional supports (D_A=6)

By (2) each occupied H-coset contains at least two B points. The quotient has dimension four and is affinely spanned, so there are five or six occupied cosets. In the five-coset case they are affinely independent, so their counts are even by zero sum and even size. Hence the two profiles are six twos or one four and four twos.

Here are the six templates, each row giving a basis of H. A split plane uses a_i as its within-half direction.

    1:  1   4  16  96
    2:  1   4  16  10
    3:  1   4  16  42
    4:  5  10  64  16
    5:  1   2   4  16
    6:  1   4  16  64

For six twos, either all planes split as two pairs, or a plane projects to four different points. In the second case its four projected points form an affine dependency. The six occupied points have just one nonzero dependency by affine spanning, so every plane with four distinct images uses exactly this same four-set. As the counts are two, there must be exactly two such planes, with a bijection of their points in the four fibers; the third splits. Permute the first two planes internally to align the matched coordinates. Their two linked basis differences, the offset difference and the split direction in the third plane give template 4.

If all split, H contains ⟨a₁,a₂,a₃⟩. Modulo these three directions its remaining generator, if inside U, must use two or three b_i (one alone would collapse a plane), giving 2 or 3. Otherwise its offset part is a difference of two plane origins, say 64. Shifting those two origins absorbs their own components. The b₃ component must remain, or the two split planes would share a fiber of size four. This gives 1.

For five occupied points, affine independence prevents any projection to four distinct points. An unsplit plane gives 5 with the other two split. Otherwise two split halves share the unique fiber of size four. Shifting their origins to the matched halves gives 6.

The checker also verifies this coverage without relying on the template argument: enumerate all 200,787 four-spaces by binary reduced echelon bases, keeping exactly those with every occupied fiber of size at least two. This set of 999 actual spaces is compared by exact set removal to the closures of the six templates under the generators in Section 4. Their respective sizes are 324,81,27,216,27,324.

On each representative enumerate all quadratic exponents with zero constant on its ordered basis: four linear bits followed by six cross terms in lexicographic pair order. Require sign sum four and every Walsh magnitude four, giving 280 sign choices per template. All are tested, not just choices invariant under any stabilizer.

## 4. Two-dimensional supports (D_A=10)

Here S has three positive positions including zero and one negative. Every unordered pair of distinct nonzero E vectors a,b therefore describes one possible pattern with positives 0,a,b and negative a+b. There are 32,385 pairs before taking coordinates into account.

The program lists explicit generators of direction maps: swap or shear either basis of each plane, independently shift its origin by each basis vector, and swap adjacent planes. For each generator it checks bijectivity on all 256 vectors, linearity by testing addition of every basis vector at every point, and that a common translation of the resulting B set equals B. In particular a direction map acts on the whole sign, not just its support. In the two-dimensional case it transports the ordered roles of the positive and negative positions by applying the same map to the unordered positive pair. Closing each still-unseen pair under these generators yields 46 covering representatives, with each representative and closure size in the log. All pairs are visited. No claim about a larger automorphism group is needed.

## 5. The unknown cell in the same E

For either support dimension the Walsh transform of S equals 2^(dim H/2) times the cut sign. This fixes g_C since that sign is (−1)^(g_B+g_C). At nonzero t, |v_B(t)|+|v_C(t)|≤8. The usual two moments for twelve points (squared sum 256·12, fourth-power sum 256·(408+24p_C), principal value 12) give

    wt(g_C)=136−8p_C,         #{t: |v_C(t)|=8}=12+2p_C.

Also g_C vanishes at every B-high position. For either surviving plane count its polar rank is six. For three planes this follows from their direct-sum directions; for one, the dependency code is self-orthogonal, with a basis of 1, a plane and a weight-six word meeting it in two positions. The dual augmented evaluation code then has rank six for its dot product, and its constant row is radical. The checker tests rank six by the 64 nonzero entries of the transform of the sign of g_C.

### High-frequency systems

Use the [high-frequency principle](https://github.com/mxym/math/blob/69dd60a4b50d3b0890a6d154d02bae9b63df59c7/research/theory-2026-12-13/sidon12-size76-q0-40-no-three-planes/README.md). For completeness, group the twelve positions by equality of the columns of a generator of the affine-dependency code K_C. The frequency space identifies with K_C^⊥/⟨1⟩ via linear evaluations modulo the constant word. The cell has sum zero, so g_C=1+wt/2 modulo two on these classes. The frequencies of magnitude eight are exactly the weight-two representatives, one for each pair within a group. Each must lie in the allowed set v_B(t)=0, g_C(t)=0. Distinct pairs give distinct frequencies.

* With three planes the three block indicators span K_C, giving three groups of size four.
* With one plane, use the above self-orthogonal basis. The plane has two positions of each bit of the weight-six word, and the other eight positions have four of each bit, giving groups 4,4,2,2.

Four positions give a six-set a,b,c,a+b,b+c,a+c by taking the three pairs through a chosen position and the remaining pairs. Two positions give a singleton. All cross-group frequency sums have g_C=1 (weight four). The XOR of the whole system is zero since each position occurs an odd number of times. Its rank is eight or seven respectively, since the pairs span exactly the words even on each group, modulo 1. The checker enumerates every six-set from allowed triples, then disjoint systems subject to these constraints; the final six-set or singleton pair uses the required XOR. These are necessary systems, not assumed realizable.

For each system R, the spectrum squared is fixed:

    v_C² = 16 g_C + 64·1_R + 128 δ₀.

The unnormalized transform of the right-hand side has value 256·12 at zero and 512 m_C(x) at each nonzero x, where m_C is the physical unordered pair multiplicity in E. This must give integers 0,1,2, and m_C+m_B≤2 at every nonzero direction by the two lifts along g. The checker recovers the high systems and actual pair tables for known one- and three-plane cells as positive controls.

## 6. Results and scope

Run `python3 -BS check_companions.py` with assertions enabled and compare its output to companions.log. The columns headed "counts" after the template number (0 indicates the two-dimensional case) are: sign candidates, (2), (3) with p_C in range, weight check, parity/rank checks, high systems, individually invalid pairs, excessive combined multiplicity, and surviving systems.

    1  280  52  52  0  0    0    0   0  0
    2  280  52  52  4  4    0    0   0  0
    3  280  52  52  0  0    0    0   0  0
    4  280  12  12  0  0    0    0   0  0
    5  280  57  45  6  6    0    0   0  0
    6  280  24  24  4  4    0    0   0  0
    0   46  32  11  2  2  212  180  32  0

The log gives each of the fourteen four-dimensional surviving sign masks explicitly, all failing at the high-system test. In dimension two the only signs reaching this test have positive pairs (1,20) and (1,192), respectively with 32 and 180 systems. The first 32 fail combined capacity; the other 180 already fail the individual table test.

This excludes p_B=3 at D_A=6 and 10, and hence in all cases by Section 1. The symmetric argument excludes p_A=3. Only p_A=p_B=1 remains; then (1) makes D_A,D_B≤6. These are necessary conditions only.
