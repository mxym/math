# Excluding three planes in either opposite 24-section

Keep all [physical-companion hypotheses and notation](https://github.com/mxym/math/tree/5ac28b07ebac63fdd231ca894d4d89dc2c977dd3/research/theory-2026-12-13/sidon12-size76-q0-40-physical-companions). Specifically, assume a size-76 Sidon set in binary dimension twelve, affine hyperplane width at most 45, nonzero total g, polar rank ten, q(a)=0 at the nonzero radical vector, split 36+40, projected 40-side rank two with image W, signed mean λ=0, and four cell sizes (12,12,12,4). We exclude D_A=3; exchanging the companions gives the same for D_B. Together with the earlier zero-, one- and two-plane obstructions this yields D_A,D_B≥4. The new exclusion does not use those three lower obstructions as filters. It does not exclude the profile or improve the global bound.

## 1. From a cut to a graph

Use labels P=L, A, B, C at 00,01,10,11, with cell points given by their coordinates in an eight-space E of the projected ten-space X. The 4-cell L is linear of dimension two. The cells sum to zero individually. Let T=B∪C in its translated nine-space E⊕F₂, the last bit distinguishing the two cells. The Walsh transform F of T has nonprincipal magnitudes 0,4,8 by the [anti-radical cut](https://github.com/mxym/math/tree/3dcd8578f9c256818e21cba5f3a58b04b5000c10/research/theory-2026-12-13/sidon12-size76-q0-40-anti-radical-cuts). In particular, at any nonzero t of E* the two cell spectra v_B(t),v_C(t) satisfy

    |v_B(t)| + |v_C(t)| ≤ 8,                                     (1)

since their sum and difference are the two extensions. Each cell therefore spans E affinely. The same applies to A via P∪A.

Write g_i(t)=v_i(t)/4 modulo two for each cell. The sign γ=(−1)^(F/4) is quadratic by zero sum of T and is independent of the last bit, since the individual cell transforms are divisible by four. Its normalized inverse J is supported in E and there is the normalized eight-dimensional inverse. By the fourth moment D_A=2+16J(0), so under the assumption D_A=3 we have J(0)=1/16. Completing the square for the quadratic sign in eight dimensions gives

    16J(x)=(−1)^Q*(x),

where Q* is a nondegenerate quadratic on E with Q*(0)=0. Indeed the nonzero bias 1/16 forces full rank, and the polar form identifies each added linear term with a unique translation of the exponent. The unnormalized Walsh transform of 16J is 16γ, and γ(t)=(−1)^(g_B(t)+g_C(t)).

Inverting F³=(40+24γ)F+24·512 δ₀ (the exceptional coefficient is 24³−64·24) and subtracting the 70 repeated-index triples at a point gives

    1+d(x)=4 ∑_{y in T} J(x+y),                                (2)

where d(x) is its plane degree. In the same cell as x put an edge to each other point y with Q*(x+y)=1. With graph degree m(x), the signed row sum of 16J including the positive diagonal is 12−2m(x), as the other cell has zero inverse entries. Thus m(x)=4−2d(x); in particular d(x)≤2.

Initially call the two cells first and second, with internal plane counts p≥p′. At a tie **use B first**, not an arbitrary interchange of their roles relative to P. A plane of T is internal or split 2+2 by the last bit. Hence the first cell has total degree 4p+2(3−p−p′)=6+2δ with δ=p−p′ (here degree refers to planes). At most one of its vertices can have plane degree two, as shown in Section 2. If z counts such vertices, graph degrees 0,2,4 occur z, 6+2δ−2z, 6−2δ+z times. We cover all δ=3,2,1,0 and z=0,1. Although some are redundant, this avoids imposing further plane-placement restrictions.

## 2. The exact linear quotient

Let b_i be the first cell points, N their graph matrix, and D the even words of length twelve. The map f(c)=∑c_i b_i from D onto E has a three-dimensional kernel K containing the all-ones word 1. The quadratic pullback is

    Q(c)=Q*(f(c))=∑_{i<j} c_i c_j N_ij.

Indeed in the sum of the pair quadratics the individual terms occur an odd number of times on support and every polar term occurs once. The polar matrix on D is N, so

    K={c in D: Nc is 0 or 1},         Q|K=0.                    (3)

This uses surjectivity of f, nondegeneracy of Q*, and D^⊥=⟨1⟩. Two isolated vertices would put a weight-two word in K, impossible for distinct points. This proves z≤1.

The weight-four words of K are exactly the internal planes. The code checks no weight two, p′=p−δ≥0, p+p′≤3 and internal plane incidence at each vertex at most d(x). With (3) verified, identify E with D/K. In these coordinates the first cell translated by b_11 consists of the images of e_i+e_11. This translation does not change spectra in magnitude or parity after division by four, nor within-cell pair directions. All our tests are invariant under separate cell translations: we do not use mixed signed values or placements that would depend on the omitted origins.

For implementation, the low eleven bits parametrize D, the twelfth giving parity. The graph program performs elimination on N(e_i+e_11) modulo 1, carrying the source words to obtain the kernel. It then extends K to the whole even space by taking successive basis directions outside the current span and assigning successive output bits, so the quotient coordinates are linear. It fills 16J from Q, checks its sum 16 and transforms it to recover γ. The second-cell parity function is thereby determined from the first one and γ.

For any such 12-cell with p internal planes let H be the set of nonzero frequencies with magnitude eight, called high. One has

    |H|=12+2p,        #{t:g_i(t)=1}=136−8p.                      (4)

This follows from the second and fourth moment sums 256·12 and 256·(3·12²−24+24p), separating the principal value 12, which counts as odd after division by four. The code applies the second equality to the proposed second cell, and by (1) its parity must also be zero wherever the first cell is high.

## 3. Graph coverage and coordinates

The C++ program processes vertices in turn, initially partitioning them by degree. The unprocessed classes distinguish original degree and adjacency to processed vertices. In each such class try every possible count of new neighbors, chosen as its initial segment, then split the class at that segment. Saturated vertices cannot receive a further edge. Reordering inside a class preserves every earlier edge and degree assignment and transports the not-yet-fixed edges; hence the recursion covers every graph up to permutation. In the code a class is indicated by setting the bit of its last vertex. All generated graphs are checked for symmetry, degree and diagonal.

The seven counts after δ,z in core.log are generated, kernel size eight, weight and plane tests, Q-zero, sign sum, second-cell weight, and first-high test:

    δ z    generated  kernel   planes      Q   sign  weight high
    3 0           19      12        0      0      0      0    0
    3 1          195     139        0      0      0      0    0
    2 0         7723    4721        0      0      0      0    0
    2 1        16615   10575      120      0      0      0    0
    1 0       256792  162262     9588   3252   3252   1440 1440
    1 1        49523   30691     1440    415    414     90   90
    0 0       437026  258473    21654   5540   5540   1752 1752
    0 1        20426   11302      750    157    157     28   28

The 3,310 rows of core.out are p,p′, twelve graph row masks and the twelve first-cell coordinates. The Python program finds graph permutations preserving p,p′ to a covering list of thirteen representatives. For every row, maps.txt gives the zero-based representative number then the twelve images of the graph vertices. Every adjacency is checked. No minimality of the covering list is needed.

A graph permutation transports both K and Q by (3), hence induces a **single** linear isometry of the two quotient spaces. It transports the first cell up to translation, and simultaneously transports the other cell, L, W and the character of W. The coordinates of the other cell are not normalized independently. The thirteen cases comprise ten (0,0), one (1,0), one (2,1), and one (1,1). We need only second-cell types p′=0 or 1 for the three-plane assumption.

## 4. Recovering possible high frequencies

This test applies to an unknown 12-cell R spanning E affinely with sum zero, known parity function g_R and a set of allowed nonzero high frequencies. Form its own affine dependency code K_R of dimension three. Modulo the constant words, the evaluation code K_R^⊥/⟨1⟩ identifies linearly with E*: its elements are evaluations of linear functionals up to complementation, by affine spanning. A high frequency is exactly a weight-two word modulo complementation. Also

    g_R(t)=1+wt(c)/2 mod 2     for a representing word c.

Thus any two coordinates giving identical columns of a generator of K_R yield a high pair, and all high pairs arise this way. Use 1 as the first generator row and group coordinates by the two remaining bits. Distinct two-subsets give different frequencies. In particular if two pairs are disjoint, their frequency sum has parity g_R=1; for intersecting distinct pairs it has g_R=0.

* No internal plane. Apart from 0,1, all six dependency words have weight six by complementation and no weight two. Two independent rows modulo 1 and their sum thus all have weight six, giving four groups of three coordinates. Each group gives a triple of high frequencies a,b,a+b. Frequencies in different groups are mutually orthogonal for the polar form of g_R (their sum has g_R=1). Each triple spans a nondegenerate two-space: its two distinct nonzero elements have pairing one, as g_R(0)=1 and all three high values have parity zero. The code enumerates all triples in the allowed set with g_R=0 and all ordered-by-index choices of four mutually orthogonal triples. Checking two basis vectors per triple suffices by bilinearity.

  For this type the actual cell can also be recovered up to translation. All pairwise unions of groups are dependencies (the six weight-six words); hence the four triples of points have the same sum. Translate that sum to zero. Each triple now consists of the three nonzero vectors of a two-space, and these four spaces are a direct sum since the cell spans E. Each high-frequency triple is supported on just one of them: the representing weight-two word has even parity on all four groups, and after translation the linear evaluations themselves have even parity on each group, so they cannot be its complement. Consequently the physical two-space of a group is the annihilator of the other three high-frequency triples. This is the reconstruction in the Python program.

* One internal plane. Choose its indicator and a second row independent modulo 1. The second row and its sum with the indicator both have weight six by complementation. Thus the group sizes are 4,4,2,2. The pairs of each four-group give a six-set a,b,c,a+b,a+c,b+c by taking the three pairs through one coordinate and their sums. The two other groups each give one frequency. All cross-group pairs have parity one at their sum, and the XOR of all fourteen frequencies vanishes: each coordinate occurs an odd number of times, giving the all-ones word. Their rank is seven because the pairs span the words even on each group (dimension eight), modulo 1. The code enumerates all such six-sets, all disjoint pairs of them with the required cross parities, and all remaining singleton pairs with the required XOR, cross parities and rank. It checks a known one-plane cell as a positive control. Only necessity is used.

For the second cell take as allowed high frequencies the zeros of the first-cell spectrum, by (1). Only representatives 3,4,10 have a system of high frequencies, exactly one each. All have p=p′=0, so our first cell is B. The actual second cell C is reconstructed as above, and the program checks the two cell sums and spans, the full cut spectrum, exactly three planes and the physical pair capacity two. The log records both point lists and the three common within-cell directions in E. These are positive controls for the 24-point cut, not 40-point solutions.

## 5. Returning to one common E

It remains to test the two-space L of P and the two-space W with its nontrivial character ξ, in the same E as B and C. For nonzero t in E* write Δ(t)=1 if t restricts to ξ, zero otherwise, and use Δ(0)=0. The four extensions to X have values given by the four-row Hadamard transform of (v_P,v_A,v_B,v_C) at t. From the [signed-coset result](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset) and the choice of the two anti-radical label bits:

* If Δ=0, the four values are 0 or ±8.
* If Δ=1, the four magnitudes are 4 or 12. Only a diagonal pair of slots may reach 12: changing either label frequency reverses the sign s of the signed chart, and s=− forces magnitude four. Thus if h slots have magnitude twelve, h≤2.

By Parseval on the two label bits, the sum of the four squared cell values divided by 16 is at most four in the first case and exactly 1+2h in the second. If one cell is high, in the first case all others vanish. In the second case h=2 and exactly one other cell has magnitude four. The two nonzero cell labels must differ by 11, because the slots at magnitude twelve are exactly those where the two contributions add in absolute value. These slots differ by 11 and their difference is annihilated by the nonzero difference of cell labels.

Consequently at every high C position we must have Δ=g_P=1_{L^⊥}. At every high A position we must have v_C=0, t not killing L, and |v_B|=4Δ. These conclusions use only magnitudes, and are unchanged by the translations used in Sections 2 and 4.

Enumerate all two-spaces of E disjoint outside zero from the within-cell pair directions of B and C. Both L and W must be among these: L directions were already used twice by P, and W must preserve injectivity. For each W choose the unordered two elements u,v where ξ is negative, so Δ(t)=(t·u)(t·v). Index marks by the entire Δ pattern on the C-high set, keeping every mark in a bucket. For each L require that no high B frequency kills it (the P∪B cut has magnitude bound eight), use the identical g_P pattern on C-high to retrieve the allowed marks, and require L∩W=0.

For every retained mark the frequency parities determine

    g_A = Δ + g_P + g_B + g_C.

This also holds at zero. A has 0,1 or 3 internal planes by the physical companion result. The last case cannot give D_A=3: if A has three, then P∪A has four, and its sign inverse has value 4/16 at zero by the 16-point fourth moment. Its other entries are 0 or ±4/16 by the quadratic Walsh formula. Multiplication of its sign by (−1)^Δ gives the sign for T. This convolves the inverse with (δ₀+δ_u+δ_v−δ_{u+v})/2, so J(0) would be a multiple of 2/16 and not 1/16.

Use (4) to require weight 136 or 128 for g_A. Also its weight on L^⊥ must be 40 including zero, by the projected companion spectrum (twelve points in E/L with all nonprincipal magnitudes 0 or 4). Now apply exactly Section 4's high-frequency test to A, allowing only the positions specified above.

    case   W spaces  L after B   marked   weights 136,128   on L^⊥   extensions
       3       1210         62      148             16,52       4,4            0
       4       1194         86      246              0,60       0,0            0
      10       1207         73      275             12,83       0,1            0

All nine final marks are listed in extend.log. None admits a high system for A, without even requiring a numerical bound on D_B. By symmetry neither opposite section can have three planes.

## 6. Replay

Run in an empty working directory with copies of core.cpp and extend.py, with assertions enabled:

    g++ -O3 -std=c++17 core.cpp -o core
    ./core > core.out 2> core.log
    python3 -BS extend.py > extend.log

The Python program reads core.out and produces maps.txt as well as the log. Compare all four generated files to their supplied counterparts. Integers encode vectors in binary, with bit zero the low bit. The search needs one CPU core and no third-party Python modules.
