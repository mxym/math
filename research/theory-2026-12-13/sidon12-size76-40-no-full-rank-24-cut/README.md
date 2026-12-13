# No full-rank 24-point anti-radical cut in the (16,8,8,8) profile

Use the [signed chart and four-cell theorem](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset) for a size-76 Sidon set in binary dimension twelve, affine hyperplane width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical vector, split 36+40, projected 40-side rank two and signed mean λ=0. Assume the profile (16,8,8,8). As in the [adjacent-pair notation](https://github.com/mxym/math/blob/2bf1faef936f51d108b30e3daa5029a0401ba292/research/theory-2026-12-13/sidon12-size76-40-twelve-adjacent-eight-pairs/README.md), label the cells P,A,B,C by 00,01,10,11 with |P|=16. They have sum zero individually, with all directions in the common eight-space E inside X=ker(a)/⟨g⟩. The 40 points project injectively modulo the distinguished two-space W≤E.

**Result.** For either 24-point anti-radical cut P∪B or P∪A, the polar form of the Walsh sum divided by four modulo two has rank at most six. The rank is computed on E*: the extra bit of the nine-space is radical. This excludes only full rank eight, not the (16,8,8,8) profile as a whole.

## 1. The cut and the inverse graph

It suffices by label symmetry to use P∪B. Write v_i(t) for each cell's Walsh sum on E*, g_i=v_i/4 reduced modulo two, and p_i for the number of planes internal to i. The parities are quadratic with zero constant: the linear evaluation weight b is even by zero sum, v_i/4=|i|/4−b/2, and b/2 is binom(b,2) modulo two. The size terms are even here. The polar matrix is the physical second moment ∑xxᵗ, by zero sum. The [cut bounds](https://github.com/mxym/math/blob/3dcd8578f9c256818e21cba5f3a58b04b5000c10/research/theory-2026-12-13/sidon12-size76-q0-40-anti-radical-cuts/README.md) give magnitudes at most eight off zero in P∪A, P∪B, A∪C and B∪C. In particular |v_P|≤8 away from zero by the two extensions v_P±v_B. Denote by F the nine-space spectrum of P∪B, by D its plane count, by G=g_P+g_B its sign exponent on E*, and by J the normalized inverse transform of (−1)^G, supported in E. The last assertion follows since changing the extension bit replaces v_B by −v_B and does not affect G.

For F, writing γ=(−1)^(F/4), we have

    F⁴ = 64F²−384(1−γ) + (24⁴−64·24²)δ₀,
    F³ = (40+24γ)F + 24·512 δ₀.

The average fourth power is 3·24²−48+24D by counting repeated indices and planes. Inverting the cubic at a point x of B gives 70 ordered triples with repeated indices and six times its plane degree d(x) for the remaining triples. Only B contributes to convolution by J there, by the cell bit. Consequently

    D = 2+16J(0),             1+d(x) = 4 ∑_{y∈B} J(x+y).             (1)

Also p_P cannot be one. In fact if w=wt(g_P) and h counts nonprincipal P frequencies of magnitude eight then

    16 w+64 h+16²=256·16,
    256 w+4096 h+16⁴=256·(3·16²−32+24p_P).

Hence h=20+2p_P and w=160−8p_P, giving mean (p_P−4)/16 for the quadratic sign of g_P. The value −3/16 is impossible by the binary quadratic Gauss formula.

Suppose now that G has rank eight. Then J(x)=ε(−1)^Q(x)/16, with ε=±1 and Q the nondegenerate dual quadratic of zero constant. Explicitly for M the polar map of G, completing the square gives Q(Mt)=G(t) and the polar map of Q is M⁻¹. If ε=−1, the diagonal in every row of (1) is negative, so the eight signs have sum at most six. The sum must be 4(1+d(x)), forcing d(x)=0 at every B point. Thus D=p_P=1, impossible.

Hence ε=+1, D=3. By the dimension argument of the adjacent-pair note B has either dimension five with two disjoint planes, or dimension six with no planes. In the former case all d(x)≥1, so all eight signs in each row must be positive. Q then vanishes on all differences of B. Taking differences from one basepoint and their pairwise sums shows that their whole span is totally singular, impossible in dimension five for a nondegenerate quadratic on eight variables. Thus B has dimension six and no planes.

Make a graph on the eight B points by joining x,y when Q(x+y)=1. Each vertex has degree two if d(x)=0 and zero if d(x)=1. Since there are no internal B planes, every plane meeting B has two B points (the cell bit rules out a 3+1 split), so there are 2(3−p_P) isolated vertices. Six isolates are impossible since two vertices cannot have simple degree two; four isolates require p_P=1. Thus the possibilities are an eight-cycle, 5+3 cycles, two four-cycles, a six-cycle with two isolates, or two triangles with two isolates.

## 2. Physical normalization of B and the P fiber sums

Let U be the difference space of B, and choose origins so B⊂U. The only nonzero augmented affine dependency on B is the all-ones word. Hence we can identify U with even words of length eight modulo the all-ones word: an even word x acts by summing the indicated B points. Label vertices by their cyclic order in the graph, placing any isolates last. Represent classes by even words with bit seven zero. Use the ordinary dot product on the even-word quotient for U and its dual; it is nondegenerate since the only even words orthogonal to all even words are the two constant words. Taking the first B point as origin yields the representatives of e₀+e_i for i=0,…,7. The B directions are exactly the 28 vectors having q₀(x)=wt(x)/2 mod two equal to one, each used once. In these coordinates

    Q(x) = ∑_{ij an edge} x_i x_j       for x in U.                      (2)

Indeed the displayed form is unchanged by complementation (even degrees and an even total number of edges). It agrees on all pair words by the graph definition, determining a quadratic by its values on the indicated basis and their pairwise sums.

Every nonzero frequency of U⊥ has |v_B|=8 and therefore v_P=0. Thus P projects uniformly to E/U, four points per label. Also G vanishes on U⊥, including zero. The two-space M(U⊥) is totally singular for Q and its polar orthogonal complement is U. So Q restricted to U has radical R=M(U⊥), zero on R. The sign sum on U is 16: average the unnormalized transforms of (−1)^Q at the four members of U⊥, using their common value 16 by G=0 there. Directly evaluating (2) on the 64 representatives gives

    cycles        8    5+3    4+4    6    3+3
    sign sum     16      8     32   16      0

as checked in cross.py. Write k=8 or 6 for the surviving cycle length. For k=8 there is no mixed plane between P and B. For k=6 the two isolated vertices, positions six and seven, must be precisely the B pair of the unique mixed plane, with represented direction 63. Thus the only B direction used by P in that case is 63, exactly once.

Use E=U⊕F₂². For j in the label two-space of this splitting, let F_j be the four U-coordinates of P above j and s_j their sum. These are inner labels, distinct from the outer labels P,A,B,C. Since ∑s_j=0 the function s_j is affine in j. Moreover M is the sum of the second moments of P and B. On the two coordinate frequencies of U⊥ its columns therefore have U-parts s₁+s₃ and s₂+s₃ and zero outer components in E/U, because all fibers have size four. The former vectors are independent and span R. Thus the four sums are one coset of R in U, with a bijective affine labeling.

Choose the smallest representative x for each coset and place the four sums in increasing order of their differences from x, i.e. s_j=x+R_j with R_j in increasing order. This can always be done by an affine relabeling of the two-space (every permutation is affine). Its linear part is a common map of E fixing U pointwise. A translation of P can be combined with a shear of the outer labels to keep B fixed. More precisely, an affine map on the E-coordinates may add a constant plus a linear function of the outer two label bits. Prescribing the constant for P and the additional value at the nonzero B label can always preserve B while moving P. It transports A,C at the same time. We further require that exactly zero (k=8) or one (k=6) of the s_j have q₀(s_j)=1. Indeed for four points the quadratic value of their sum equals the sum modulo two of its values on the six pair directions, by expansion. All B directions in P must come from pairs in a single fiber.

## 3. The 32-row physical covering table

For each sum enumerate four-subsets of U up to translation by including zero and retaining the lexicographically least translated tuple with zero. Disallow any B direction except the specified one for k=6. Take every combination for the four sums. Check pair capacity with B inside U, including the exact multiplicity of direction 63. One can use the canonical tuples for the first three fibers simultaneously: on inner labels add the affine U-valued function taking the three prescribed translation values at 0,1,2. Its linear part is an E shear fixing U pointwise, and its constant may be compensated on B by the outer shear described above. The last fiber now has an arbitrary shift r∈U; all 64 are covered. Changes in the other cells or the W mark are transported, never frozen in incompatible coordinates.

Let D₀:U→U* be the polar map of (2). On the sixteen restrictions t=D₀x the value G on every extension of t is Q(x): an extension is M⁻¹x, and changing it by U⊥ preserves G since x∈U. For t≠0 enforce this parity and the cut bound on all four extensions. For the remaining t in U* enforce the cut bound alone. At t=0 the principal value and the nonprincipal cases are automatic by the four equal fibers. The four extension values of v_P are the four-entry Walsh transform of the fiber sums, the last multiplied by (−1)^(t·r). This gives the shift filters of physical.py. Check every pair direction of the resulting 24-point cut. The retained rows are verified literally, including their full-rank sign spectrum, by cross.py.

    k   four-tuples   internal pairs    tuples after D₀   shifts after D₀   all cut bounds   literal pairs
    6        5832           3384               12               48                 24              24
    8       25272           5244               16               64                  8               8

These 32 rows are a cover, not 32 asserted inequivalent types. Each has actual P and B positions. No A,C or W has yet been chosen. In frames.txt each line is k, the sixteen P and eight B coordinates, with the low seven bits even and bits seven and eight recording the inner label. All further work drops bit six (determined by the other six low bits), retaining the two inner bits immediately above them, and uses the ordinary dual basis of these eight independent coordinates. This is the same change for the entire row.

## 4. The shared mark and two more cells

For i=A,B,C let H_i be the full subspace of frequencies on which |v_i|=8, including zero. It annihilates the direction span of i, so its dimension m is two or three. For P let H_P denote only its nonprincipal frequencies of magnitude eight. No two cells can have magnitude eight at the same nonzero t. Indeed the four extensions to X are the Walsh transform of the four cell values. Outside the distinguished negative chart all extension magnitudes are 0 or 8. In the negative chart all are 4 or 12, at most two being 12, since attaining 12 forces the other 36-side transform to be zero and hence the chart sign s to be positive; s reverses along either anti-radical label frequency. The sum of squares of the four cell values is therefore at most (2·12²+2·4²)/4=80, strictly less than 128.

For an eight-cell i the squared spectrum and its transform satisfy

    v_i² = 16 g_i + 64·1_{H_i},
    transform(v_i²/16)(x) = 128 at zero, 32 m_i(x) elsewhere,          (3)

where g_i takes values 0,1 and m_i counts unordered pairs of direction x. The principal equation yields wt(g_i)=112 or 96 respectively for m=2 or 3. The function g_i vanishes on H_i and is constant on its cosets, since on these shifts v_i changes by at most a sign.

First enumerate H_A minus zero among t≠0 where v_P=0 and |v_B|≠8, by the cut P∪A and the no-double-high condition. For a two-space take its three elements in increasing order x<y<x+y. For three dimensions use this initial two-space and append the least vector z outside it, requiring the resulting four additional nonzero vectors to be larger than x+y and z the smallest of those four. This covers every subspace: for its least two nonzero vectors x,y, all vectors with leading bit no larger than that of y lie in their span (eliminate the leading bit of y and use minimality). As checks the full unrestricted counts are 10,795 and 97,155. Enumerate every quadratic g_A of zero constant in eight variables (eight linear and 28 squarefree quadratic coefficients), imposing the following linear equations:

* g_A vanishes at every member of H_P by the cut, and at each chosen basis vector of H_A;
* the polar pairing of each basis vector of H_A with every coordinate vector is zero.

Together the latter conditions and the basis values impose vanishing on H_A and constancy on its cosets. The kernel is spanned by setting each free coefficient in turn to one and solving in increasing pivot order, then taking all sums. Test its weight and (3), and enforce m_P+m_B+m_A≤2 in each nonzero direction by the two lifts modulo g.

For each such A table enumerate u<v spanning the same W of the 40-side, with ξ negative at u,v and positive at u+v. Every possibility is covered by such a pair. Exclude any with a direction used by P,B,A, by injectivity modulo W. At t in E* put Δ(t)=(t·u)(t·v). The sign exponent of the 40-side is this bit for every extension, so

    g_C=g_P+g_B+g_A+Δ.

This is a parity equation; no choice of signs for A,C is made. Require g_C=0 on the nonzero high positions of both A and B by the two adjacent eight-cell cuts, then require weight 112 or 96. Compute its polar radical by finite differences. The radical has dimension two or four, respectively, by the nonzero quadratic sign means 1/8 and 1/4. Enumerate every H_C of the corresponding dimension two or three inside this radical, with nonzero members outside H_P and where v_A=v_B=0, again by the cuts and no-double-high condition. Test (3) and require m_C to vanish on nonzero W. No row survives.

    m of A   H_A     quadratic solutions    weight   valid pairs   joint capacity
        2   12560          45144             1008       1008             1008
        3    2328           2760                0          0                0

    marked   C parity at A,B highs   C weight   H_C   valid C pairs   avoid W
    1380768           74240           32784     2184       2184           0

These are necessary tables only. As a separate check on the last step, the number of pairs in C lost on projection by W is

    ( ∑_{t∈W⊥} v_C(t)² − 512 ) / 128

by Parseval in the six-space E/W, retaining multiplicities. Using the stored mask and high positions, **all 2,184 rows give exactly one**, contradicting injectivity. This eliminates the full-rank cut. The same argument interchanges A and B.

## 5. Reproduction

In a working copy, run with assertions enabled:

    python3 -BS physical.py > frames.txt
    python3 -BS marked.py > marked.log
    python3 -BS cross.py > cross.log
    sha256sum -c SHA256SUMS

The script physical.py writes frames.log separately. It takes about 0.6 CPU seconds; marked.py took about three and has a CPU guard at 29 seconds, not a mathematical stopping rule. Only a complete END 32 is counted. The last check used under one CPU second. All three reference processes exited zero. The two explicit eight-cell controls in marked.py separately exercise both dimensions, the quadratic kernel, the C radical candidates, and literal pair recovery with an unused mark. They are positive tests of these operations, not 40-point examples.

The columns of atoms.txt are zero-based frame, within-frame index, m, g_A as a 256-bit integer with bit t for frequency t, then the nonzero H_A elements. Lines of high.txt give frame, A index, u,v, g_C in the same format, terminal reason and nonzero H_C elements. Reason w means failure of W injectivity. The 91 pilot entries of frame zero are included in the full table. The frames.log columns use T for tuples and r for shifts after the D₀ test, magn for shifts after all spectral bounds and real for the literal pair test. In marked.log the five columns after each m value and the first six stats columns are as in the two result tables; the final stats column is the number left after any additional joint capacity test, necessarily zero here.
