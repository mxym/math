# Conditioning cubic separators without charging separately for cancelled Clifford phases

This note concerns a supplied projected cubic-phase description of a quantum computation. It gives an exact deterministic simulator governed by a *joint* cut rank of the signed check projector and the phases created by conditioning a small cubic separator. The loss from taking the cut widths of those factors separately can be linear. The result does not imply a compiler of small width for general BQP, and does not prove P = BQP.

## Setup and bound

A weighted cubic is a squarefree polynomial modulo 8 with coefficients on monomials of degrees 1, 2, 3 divisible by 1, 2, 4 respectively. Let φ be the equally weighted phase state with amplitudes ζ^p on F₂^(s+n), where ζ = exp(iπ/4). In a supplied invertible binary coordinate system write the bits as separator a (s bits) and residual x (n bits). Assume

    p(0,x) = sum_j p_j(x_j) mod 8,

where x_j are disjoint specified residual blocks. A global constant can go in any one summand. This allows arbitrary weighted cubic cross terms involving a separator bit; quadratic residual terms, if present, must be local or be moved as a known diagonal Clifford to the projector first. An invertible coordinate change is a Clifford and is applied to the checks and observable as well as to p. This theorem does not assume a small separator can be found in an arbitrary description.

Let H = {H(h): h ∈ L} be a commuting signed Pauli subgroup not containing −I, with binary label space L, d = dim L, and Π = 2^(−d) sum H(h). Let O be a Hermitian Pauli readout after projection, with success p_s = <φ|Π|φ> > 0. If O anticommutes with one check, its conditional expectation is zero. Otherwise calculate numerator with O and denominator with I from the formula below; their ratio is the actual normalized conditional expectation. No inverse success probability enters the cost.

For F = I or O, each nonzero endpoint sector (a,b) yields a normalized affine-quadratic tensor on paired residual bits, up to a known nonzero scalar. Its affine support has a direction space W independent of (a,b); the direction is also the same for F = I and O. For each division A|B of the blocks, put W_A = {u ∈ W supported on A}, W_B analogously. Define

    λ(A) = dim W − dim W_A − dim W_B,
    r_(F,a,b)(A) = rank of the quadratic polar on W_A × W_B,
    Δ_j = rank of (x_j,y_j) ↦ x_j + y_j on the projection of W to j.

The normalized sector tensor has exactly 2^(λ+r) nonzero Schmidt coefficients, all 2^(-(λ+r)/2). Let w be the maximum, over the nonzero sectors used, of their minimum branch-decomposition widths for the cut function λ+r. A separate decomposition can be used for each sector; none need be given. The exact probability and the exact conditional Pauli expectation take deterministic time

    2^O(s+w) poly(N) (1 + sum_j 2^Δ_j)

on a binary machine, where N is the input length. An extra empty residual partition is interpreted as a scalar. This includes many-bit blocks of large phase rank but small permitted displacement Δ_j. For given decompositions the corresponding bound uses their widths, with no tree-search step.

## Constructing the sector tensor

Write R(x,z) = X^x Z^z and H(h) = i^κ(h) R(x_h,z_h). Let L_Z = ker(x: L → F₂^(s+n)). Its members have κ(h) even. Use a linear right inverse h_v for the translation v in im(x). The computational matrix M = F sum_h H(h) has the following form. An entry M_{X,Y} can be nonzero only if v = X+Y+x_F belongs to im(x). On this fiber write h = h_v + h_0 with h_0 ∈ L_Z and use H(h) = H(h_v)H(h_0). The sum over h_0 is zero unless

    z_h0 · Y = κ(h_0)/2 mod 2    for every h_0 in L_Z.

If these equations hold it is 2^dim L_Z, and the remaining phase exponent in i is

    κ(F) + κ(h_v) + 2 z_hv·Y + 2 z_F·(Y+v).

All equations are affine; κ(h_v) is quadratic modulo 4 on the independent coefficients of h_v, by signed Pauli multiplication. The dependence on F translates the support and does not alter its direction. Now fix X = (a,x), Y = (b,y), discard empty affine fibers, and let χ_j be the normalized phase state with phase p_j. Set D_a = diag(ζ^[p(a,x)−p(0,x)]). Then

    <φ|F Π|φ> = 2^(-d-s) sum_(a,b) <⊗χ_j | D_a† M_(a,b) D_b | ⊗χ_j>.

The new phase in each residual matrix entry has the added exponent

    −p(a,x)+p(0,x)+p(b,y)−p(0,y) mod 8.

After a scalar ζ^c this is a quadratic modulo 4 in i: degree-one coefficients modulo 4, even degree-two coefficients. The support direction W is the original direction intersected with both fixed separator planes and then projected to the residual bits. For fixed F, a linear choice of affine representative shows the polar in residual bits depends affinely over F₂ on the separator values. In particular, an off-diagonal sector does not in general permit dropping its Clifford residue.

## Cut rank and exact contraction

Write a nonzero normalized sector tensor as 2^(-dim W/2) times the sum of i^q(v) at coordinates e+v, v ∈ W. A quadratic q of the indicated type has constant binary polar B_q(u,v) = (q(u+v)−q(u)−q(v)+q(0))/2 mod 2. The quotient W/(W_A+W_B) indexes disjoint row and column rectangles. Indeed, sharing one projected row would make the difference belong to W_B modulo W_A+W_B, and sharing one projected column is the converse. In each rectangle the matrix, up to diagonal unitary row and column factors, is (-1)^B_q(u_A,u_B). The characters of u_A coming from u_B span a subspace of dimension r. The nonzero singular values inside the rectangle are equal: the distinct column characters are orthogonal and their multiplicities are equal. Counting 2^λ disjoint rectangles and normalizing proves the stated spectrum.

Here is a way to form the tree without explicitly storing physical tensors. For every subtree A and each rectangle, use as a basis of its row image the normalized row-phase vector multiplied by each of the 2^r distinct row characters. Each such vector is stored by its support affine space, its quadratic exponent and its normalization. The root is a single such vector with its known global scalar. The parent row image is contained in the tensor product of its two child row images, since each child-image projection fixes the full tensor. Every basis-change entry is an overlap of two affine-quadratic expressions, computed by intersecting their supports and evaluating an ordinary quadratic Gauss sum. Binary Gaussian elimination and quadratic elimination suffice, including empty or nonzero-linear-radical cases. There are at most 2^O(w) entries per node in a width-O(w) tree. For tree discovery, the cut function is the base-two entropy of the reduced normalized pure stabilizer tensor, hence symmetric submodular by entropy strong subadditivity. It is also exactly computable by the two binary ranks above. The polynomial-oracle-time fixed-parameter branchwidth approximation of Korhonen and Oum supplies width O(w) when the effective width is w; doubling a trial parameter is enough.

For a leaf j the multiplier in the final contraction is over coordinates (x_j,y_j). Its phase is ζ^[p_j(y_j)−p_j(x_j)] with the usual known factor 2^(-|j|). Each stored leaf basis vector is supported inside the projection of the initial sector support. Consequently there are at most 2^Δ_j possible displacements t = x_j+y_j. Partition its support by t. On each part, p_j(x_j+t)−p_j(x_j) is a weighted quadratic (times a constant eighth root): substituting x_i ↦ 1−x_i for the flipped bits cancels the cubic and all remaining monomials have Clifford weights. The leaf scalar is thus the sum of at most 2^Δ_j exactly computable affine quadratic Gauss sums. This requires no enumeration of the 4^|j| physical pair alphabet, nor of the raw number of checks. The same argument handles affine leaf supports that have fewer allowed displacements.

Every operation can use Z[ζ, 1/2]. Its integer coefficients and denominator powers use polynomial bit lengths here. Each branch has polynomial depth, at most O(N) physical normalization factors per composed expression, and additions over at most 2^O(N²) tuples of basis indices even if formally expanded; each scalar constituent is a normalized Gauss sum or a dyadic multiple with polynomial exponent. In particular the exactly real final comparisons reduce to signs in Q(√2). The conditional gap, if the supplied representation has one, is not replaced by an additive error in an exponentially small numerator.

## A strict separation from the two widths charged separately

Take m ≥ 2 CCZ triples (a_j,b_j,c_j) and one separator z, and put

    p(z,x) = 4 [ sum_j a_j b_j c_j + z sum_(i<j) A_ij b_i b_j ] mod 8,

for a symmetric binary matrix with zero diagonal, connected support graph, and with rank Ω(m) on every balanced cut of the vertices. Such matrices exist for all sufficiently large m: on each cut with sides between m/3 and 2m/3, its cross matrix is uniform among 2^(|S||T|) matrices; rank ≤ m/10 allows at most 2^(m²/10) factorizations, and the union bound over 2^m cuts is o(1). A random graph is connected except with probability at most the sum over 1 ≤ k ≤ m/2 of binom(m,k)2^(-k(m-k)), which tends to zero. Every binary branch tree has a cut in this balance range. The phase controlled by z alone, as a state or a vectorized diagonal Clifford on these data blocks, therefore has branchwidth Ω(m); this is just the mixed bilinear rank formula.

Take H generated by X_(a_j)X_(a_{j+1}) and O = X_(a_1). Acting on a separator sector never changes z or any b_j, and the two identical highly entangling Cliffords cancel *before* computing the cut ranks. The nonzero sectors have the width-one even-parity check code, and every local displacement rank is at most one. One way to see the width is to change each paired block locally to the Bell basis: the resulting vector of Pauli coefficients is an affine translation of the even binary parity code, with λ = 1 and no mixed phase; the local change of basis preserves every cut rank. On the other hand, the unsliced cubic phase has no nontrivial linear direct-sum atom decomposition. To see this, let T be its alternating third-moment tensor. For a centroid endomorphism E, T(Eu,v,·) vanishes whenever T(u,v,·) vanishes, since it can be moved to the last argument. Applying this with u=a_i and v the two leaf directions a_k,c_k in every other triple kills all output coordinates in those triples; v=a_i kills b_i,c_i; v=b_k for a neighbor k kills the z coefficient. The same argument fixes the line c_i. For u=b_i the other triples vanish the same way, and v=b_i restricts its image to the line b_i (using its neighbor for the z coordinate). For u=z, v=a_i and c_i in each triple remove all data coordinates. Thus E is diagonal; the CCZ triple relates its three entries and every z b_i b_j term relates them to the z entry. This gives only scalar centroid, and a nontrivial direct-sum projection would lie in the centroid. The tensor has no radical either: the CCZ pairs isolate all data coefficients, and a graph edge isolates z. The joint-width theorem is not just direct decomposition of the unsliced cubic.

The true postselection success is (3/4)^m + (1/4)^m and the true conditional expectation of O is (3^m−1)/(3^m+1). Indeed each independent CCZ triple gives X_a mean 1/2, and the checks select equality of all the X_a signs; the z-conditioned Clifford commutes with those measurements. The example separates the cost bounds on a constant-gap readout, rather than hiding a vanishing answer.

## Prior method and scope

Affine-quadratic Clifford states, exact Gauss sums and low-entanglement tree tensor simulation are established tools; see [Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0304125), [Van den Nest, Dür, Vidal and Briegel](https://arxiv.org/abs/quant-ph/0608060), and [Korhonen and Oum](https://arxiv.org/abs/2601.04756v2) for the rank-oracle tree search. Exact phase network width is studied more generally by [Unifying and Extending Strong Simulation of Quantum Circuits](https://arxiv.org/abs/2610.00547). The specific observation here is to combine the postselection coefficients with both endpoint Cliffords *before* computing an affine support/mixed polar cut rank, then use a fixed-displacement derivative for large nonstabilizer leaf blocks. The unsliced projector-only case with phase atoms is treated in [FactorSignedCheckTree.md](FactorSignedCheckTree.md). No assertion is made that all third-level phases have a small separator, that all resulting checked sectors have low joint width, or that finding or optimizing a source-to-description compiler is efficient.

Exact finite verification: run `python3 verify_factor_joint_separator_cuts.py` in this directory in normal (non-optimized) mode. The checker constructs the projected matrix both by direct Pauli action and the affine formula, then checks the paired-sector contraction against independent projected-state evaluation, including exact cut Gram identities. Normal replay checks 120 projected matrices and 692 nonzero paired sectors, plus the normalized gap of a two-block cancellation example. Finite checks are not used in the proof.
