# A quartic carry test excludes the ordinary 32-point correction

**Theorem.** Let P be a 76-point Sidon set in binary twelve-space. Assume affine hyperplane width at most 45 and sum g≠0. On H=g⊥ let q be half the evaluation weight on P modulo two. Assume its polar form has rank ten and q(a)=1 for the nonzero radical character a. Suppose the side of true sum zero has size 34 and projected polar rank two. Then the ordinary 32-point alternative of [Z §2](https://github.com/mxym/math/blob/563e276b8b6a3bbff00c82e08a6e6043c26d394b/research/theory-2026-12-12/sidon12-size76-zero-side-bent-reduction/PROOF.md) is impossible.

**Consequence.** Let |P|=76, width≤45, g≠0, the ambient polar rank be ten and q(a)=1 on its nonzero radical vector. For the side of true sum zero, the projected rank is at least four for **all** possible sizes. By [G §§1–2](https://github.com/mxym/math/blob/25ebe20c8d29a50b0f1143b1bacb491e7a9fb39a/research/theory-2026-12-12/sidon12-size76-g-side-projected-ranks/PROOF.md), the sizes are 34, 38 and 42: each is 2 modulo four and between 31 and 45. Each projected sum vanishes, so each binary second moment matrix has zero diagonal and is alternating; its rank is even. For precision the exclusions of the only smaller ranks are:

* Rank zero at all three sizes: [Z §1](https://github.com/mxym/math/blob/563e276b8b6a3bbff00c82e08a6e6043c26d394b/research/theory-2026-12-12/sidon12-size76-zero-side-bent-reduction/PROOF.md).
* Rank two at size 34: [Z §2](https://github.com/mxym/math/blob/563e276b8b6a3bbff00c82e08a6e6043c26d394b/research/theory-2026-12-12/sidon12-size76-zero-side-bent-reduction/PROOF.md) gives exactly the two alternatives; the [signed 33-point argument](https://github.com/mxym/math/blob/5e23f5c7d3b3964f1f47246fd447cc4bb1b2bfec/research/theory-2026-12-13/sidon12-size76-zero-side-signed-33-excluded/PROOF.md) excludes one and the theorem here excludes the other, with both multiplicity patterns included.
* Rank two at sizes 38 and 42: [the 38/42 theorem](https://github.com/mxym/math/blob/828b43c9d21506013f5415cf4fa83efec90da1ff/research/theory-2026-12-13/sidon12-size76-zero-side-rank-four-38-42/PROOF.md), which does not even require ambient rank ten.

This is not an exclusion of any side size, ambient rank ten, or size 76. The calculation below only bounds a space of necessary tests; lower ranks passing those tests do not witness actual pairs of sides.

## 1. Two spectra of each side in common coordinates

The evaluation weight of a is 2 modulo four. Width forces sizes 34 and 42 in the case under study. Pairing a against H shows that the two side sums lie in ⟨g⟩, so one is zero and one is g. Translate each side separately into ker a. Project to X=ker a/⟨g⟩, of dimension ten, retaining multiplicities, and choose a lift bit λ along g. Denote the projected lists on the zero and g sides by E,F. Their projected binary sums vanish. Let A,B be their binary matrices ∑yyᵀ, and U,V their ordinary Walsh sums at z∈X*. Use L,K for the Walsh sums with the respective lift signs (−1)^λ included.

Restriction H→X* is onto, with kernel ⟨a⟩. In a sum of products of two character evaluations from H, the translation terms on each side vanish by even size and its sum in ⟨g⟩. Thus A+B represents the descended polar form and has rank ten. Since A has rank two,

    rank B ≥ 8.                                                     (1)

As in [G §§1–2](https://github.com/mxym/math/blob/25ebe20c8d29a50b0f1143b1bacb491e7a9fb39a/research/theory-2026-12-12/sidon12-size76-g-side-projected-ranks/PROOF.md), we have

    U,V,L ≡ 2,     K ≡ 0  (mod 4),
    |U|+|V| ≤ 14 off zero,      |L|+|K| ≤ 14 everywhere.             (2)

The congruences follow by counting negative signs: projected sums vanish and the total lift parities are zero and one. For either kind of spectrum the two extensions to the original space give Walsh values up to signs equal to the sum and difference. Width gives the bounds, with the principal ordinary frequency omitted.

Use Z's normalization: W=im A, j(0)=−1, j=1 on the three other points of W and zero elsewhere. In the ordinary branch, with c the multiplicity function of E,

    D = c−j,       D̂(0)=32,       D̂(z) ∈ {0,−8,8} for z≠0.

D is a 32-point Sidon set containing 0. For e=0 we have D∩W={0}; for e=1 it is {0,w} and E has a duplicate at w. Consequently E consists of R=D∖W, the three anchors W∖{0}, and in case e=1 one more entry at w. The two lifts there must have opposite signs.

A common linear shear of λ on X, and a constant flip on E if needed, make the three anchor signs positive since these anchors are affinely independent. When e=1 we can name either lift the anchor. The shear frequency-shifts both signed spectra together, preserving (2). By the [nonconstant phase lemma](https://github.com/mxym/math/blob/73ac96ef9c1cfb66a0146f0c56a3162f3af15ea3/research/theory-2026-12-13/sidon12-size76-zero-side-32-lift-phase/PROOF.md) we must have

    ℓ = XOR of the projected positions of negative signs in E ≠ 0.  (3)

Indeed subtracting j from the signed multiplicities adds a positive entry at 0, removes the positive anchors, and leaves a negative entry at w in case e=1. Thus the negative-position sum in that lemma is exactly ℓ. The lemma applies in any such gauge.

## 2. Two graphs suffice, with a marked zero

We use David B. Jaffe, [*Optimal binary linear codes of length ⩽30*](https://www.sciencedirect.com/science/article/pii/S0012365X99001351), Discrete Mathematics 223 (2000), 135–155, [DOI](https://doi.org/10.1016/S0012-365X(99)00135-1). Despite the title, its abstract explicitly gives exactly two binary linear [32,11,12] codes. The result used is classification up to coordinate permutation (binary monomial equivalence). Even if Hamming-space translations are allowed they add no further identifications here: a translation taking a linear code to a linear code is by a word of the target.

The affine functions on D evaluate to a binary [32,11,12] code. No nonconstant affine function is constant on D by the spectrum. Weights for nonconstant functions are 12,16,20; magnitude eight occurs by Parseval and complementary words are included. A generator has columns (1,x) for x∈D. A permutation equivalence of such codes identifies the two generators up to a row-basis change. Its first row must return the leading one on all columns, so is the first coordinate functional since the columns span. The row change therefore induces an affine equivalence on X. Conversely affine equivalence gives code equivalence.

In X=GF(32)² use

    D_d = {(x,x^d) : x∈GF(32)},      d=3,5.

The verifier checks all 496 pair directions and the spectrum of each. It encodes x+32y in integer notation for the pair (x,y), using the polynomial basis modulo T⁵+T²+1, binary mask 37. This polynomial has no binary root and is nonzero modulo T²+T+1, so is irreducible.

Here is a proof that the two representatives are necessary and suffice. The affine stabilizer of each graph acts faithfully on its 32 points by affine spanning. It contains the order-31 group (x,y)↦(u x,u^d y), u≠0. Since 31 divides 32! only once, this subgroup is Sylow. An affine equivalence could be adjusted by a stabilizer of the target to conjugate the two displayed subgroups. Their unique common fixed point within each action is the origin, so the adjusted equivalence would be linear. For a primitive field element u, multiplication by u has eigenvalues u^(2^i), i=0,…,4, its five Frobenius conjugates. Write J={1,2,4,8,16} modulo 31. Linear conjugacy of generators would identify J∪3J with a scalar multiple of J∪5J in exponent notation. This would require 3/5 or 3·5 in J; neither holds. Thus the two codes are inequivalent, so Jaffe's two classes are exhausted.

Finally for d=1+2^k the affine maps

    (x,y) ↦ (x+t, y+t^d+t x^(2^k)+t^(2^k) x)

act transitively on D_d. We may take the marked zero of D to zero in its graph, making the entire equivalence linear. Transport W, all lists and the dual coordinates simultaneously.

## 3. Enumerating planes and actual lifted sides

For e=0 enumerate all triples of nonzero vectors p<r<p XOR r outside D_d. This visits each eligible W once before symmetry. Retain the first not yet covered and mark the images of the unordered triple under the 155 linear maps

    (x,y) ↦ (u x^(2^t), u^d y^(2^t)),     u≠0, t=0,…,4.

For e=1 first take w to (1,1), encoded 33, by scaling. Use p=33, enumerate r<p XOR r with r,p XOR r outside D_d, and mark images under the five maps with u=1. These maps preserve the graph, zero and the distinguished duplicate if present. No claim about the full stabilizer is needed. For each d the numbers of eligible planes and retained representatives are

    e     eligible     retained
    0      158875         1025
    1         481           97.

Extend a basis of W to a basis of X by the first independent members of R in graph order. This succeeds since D spans. Make these eight new signs positive by a shear trivial on W. With R in graph order, append the three positive anchors and, if applicable, the extra negative w. The unknowns are the sign bits on R. Enforce even total parity and the eight gauge equations. If more than two of the 561 unordered pairs share a projected direction, discard the plane. At any direction occurring twice, the two lift sums must differ: the XOR of the four sign bits, with multiplicities, is one. This is also sufficient for no repeated pair sum within the lifted E.

The verifier homogenizes these binary equations using bit zero as a constant fixed to one. It reduces by highest pivot, then reconstructs each kernel basis vector by choosing a single free bit and solving upwards. A pivot at bit zero is inconsistent with the required value. Otherwise that bit is the first free bit and its kernel vector is always included. Every consistent plane gives 128 normalized patterns if e=0 and 2048 if e=1. Every lifted pattern is checked again by directly forming the 561 sums in eleven dimensions and checking the true sum zero. Keep only patterns satisfying (3) and |L|≤14 everywhere.

## 4. A common quadratic and its carry

For any possible opposite list F, set

    b=(V−2)/4 as an integer,       P₂=K/4 modulo two.

The multilinear expansion of V is the sum over projected entries y of the products ∏_{i:y_i=1}(1−2z_i). All linear coefficients are divisible by four by zero projected sum. Hence b is an integer polynomial, quadratic modulo two, with polar matrix B. Also

    b−K/4 = (V₋−1)/2,

where V₋ is the ordinary sum on those entries of F with negative lift signs. Their number is odd, so the right side is affine modulo two by the same expansion. It follows that P₂ is quadratic with the **same** polar matrix B. The linear equations on its 56 squarefree coefficients include

    P₂(z)=0 whenever |L(z)|=14.                                     (4)

Indeed then K(z)=0 by (2). For the second test put Ω={z: |U(z)|=10}. There |V|=2 since V≡2 modulo four and (2) applies. Thus b is 0 or −1 and

    binom(b+1,2)=0 on Ω.                                             (5)

For a binary quadratic polynomial Q define C(Q)(z) to be the parity of the number of unordered pairs among its selected monomials taking value one at z. Include its constant and linear monomials. We claim that

    C(P₂) agrees on Ω with a polynomial of degree at most three.       (6)

Indeed write b=b₀+2h modulo four, where b₀ is the integer sum of monomials with odd coefficients in b. Higher degrees in b start at degree three with even coefficients, and terms of degree at least four vanish modulo four. Thus h modulo two has degree at most three. Modulo two we have

    binom(b+1,2) = binom(b₀,2)+b₀+h.

The first term on the right is C(b mod 2). Replacing b mod 2 by P₂ changes only the affine coefficients, so all changed pairs involve a monomial of degree at most one, changing the carry by a polynomial of degree at most three. This proves (6) by (5).

This test couples the signed spectrum through (4) and the ordinary one through (6). It does not give either spectrum an independent frequency permutation. In particular (1) requires a solution to both conditions of polar rank **at least eight**.

## 5. Enumerating the quadratic tests

For each retained lift pattern, the kernel of (4) has a basis B₀,…,B_{k−1} of 56-bit coefficient vectors. Its dimension k in the full runs ranges from 16 to 36. We must allow **every** binary combination h of this basis, not just polar matrices modulo a change of coordinates.

The verifier obtains |Ω|=214 if e=0 and 246 if e=1 for each consistent plane. At each site of Ω form the row of all 176 squarefree monomials through degree three. Row elimination with the row-combination masks attached gives dependencies. Take up to the first 64 of these and explicitly check that each dependency kills each monomial. There are at least 38 checks. Using a subset of dependencies can only weaken the necessary condition (6).

For each x∈Ω let m_x be the word of check bits containing it. The required syndrome

    S(h) = XOR over x of m_x C(∑ h_i B_i)(x)

must vanish. It is quadratic in h; write Q_{ij} for the packed coefficient for i≤j, with diagonal terms linear, and use Q_{ji}=Q_{ij} for lookup. The diagonal coefficient is S evaluated on basis element i. The cross coefficient i<j is the XOR over x of m_x B_i(x)B_j(x). Indeed polarizing the carry pairs gives that product except for terms where both factors select the very same monomial. Each omitted term has degree at most two and vanishes under every dependency. Function `prep` implements these coefficients. For survivors the code also computes the carry directly on individual monomials and checks its syndrome. Polar rank is found by elimination on the ten-by-ten binary matrix of mixed second differences at the origin.

### Full coverage in the packed enumeration

The low nine bits of h give 512 lanes, represented by eight 64-bit words. For check j<16, `low[j]` holds its values on all low-only assignments. For fixed high bits the difference from this table is affine on the low bits, using the mixed coefficients and the high-only syndrome. `aff` holds all such truth tables, with bit nine of the lookup index the constant bit. The union of failures of the first 16 checks is computed by OR of the 16 table XORs. The AVX512 path uses ternary truth table 0xf6 for “first OR (second XOR third)”; the portable path writes the same operations explicitly. Every zero bit is reconsidered with **all** packed coefficients in `evalQ`, including a check of the first 16.

For the high bits use reflected Gray order, with n from zero through 2^(k−9)−1 and high word (n XOR (n shifted right by one)) shifted left by nine. At positive n, bit i=9+ctz(n) changes, where ctz counts trailing zeroes. Toggle the mixed coefficients indexed by i. For the high-only syndrome, its difference at this step is Q_{ii} XOR the Q_{ij} for other currently set high bits j. To see the incremental update in `del`, put

    n = (2t+1) · 2^(i−9).

At this flip the high positions strictly below i are zero except i−1 when i>9, and the bits above i are the reflected Gray word of t. Thus the difference starts at Q_{ii} XOR (Q_{i,i−1} if i>9). Between consecutive flips of this same i the upper word changes only at i+1+ctz(t) for t>0. This proves the recurrence used by the loop. The full high traversal times the 512 lanes exhausts all 2^k assignments.

### Direct comparisons and reproduction

From the directory of this proof, with GCC C++17 and assertions enabled:

    sha256sum -c SHA256SUMS
    sh replay.sh > replay.log && cmp replay.log runs.log

The script runs sequentially. In each of the four graph/duplicate cases, `mini` uses the first lift pattern passing §3. It restricts to a **genuine 16-dimensional subspace** by setting coordinates 16 and above to zero in the same kernel basis. For all 65,536 assignments it directly combines the coefficient vectors, counts the selected monomials active at each site, and XORs the check words if bit one of that count is set. It checks the entire syndrome against `evalQ` and compares the resulting first-16 failure bit with the packed lane, also checking the word-activity mask. For a short portable comparison alone:

    g++ -O3 -DPORTABLE -std=c++17 lift.cpp -o plain
    for d in 3 5; do for e in 0 1; do ./plain "$d" "$e" mini || exit 1; done; done

The four mini runs are separate cross-checks, **not counted** in the following full totals. For each graph the no-duplicate run covers the entire interval [0,1025). In the duplicate case shard j covers [floor(97j/8),floor(97(j+1)/8)) for j=0,…,7, exactly partitioning the 97 representatives. The reference log includes the terminal output and exit code for each run. Its `valid` field counts consistent planes, `normalized` their lifted patterns, `nonconstant` those satisfying (3), and `width` the subsequent |L|≤14 filter. `visited` counts the kernels actually traversed; each k:n in `nullities` accounts for n·2^k assignments.

    d e  valid  normalized  nonconstant  visited  assignments       first16
    3 0    269       34432        34400     1957    33114161152       614312
    3 1     28       57344        57280     4706  2124935069696     33435532
    5 0    270       34560        34511     1971    36239179776       661547
    5 1     28       57344        57276     4446  2007830102016     31536742
    all    595      183680       183467    13080  4202118512640     66248133

Here `first16` counts the lanes passing the first 16 checks. Counts after all selected checks by polar rank are:

    d e       0         2      4    6    8   10
    3 0    1957    105293     58    0    0    0
    3 1    4706    837052    356    1    0    0
    5 0    1971    106868     54    0    0    0
    5 1    4446    811342    355    1    0    0
    all   13080   1860555    823    2    0    0

In particular two rank-six possibilities do survive the necessary checks, but none has polar rank at least eight. This contradicts (1) and proves the theorem.
