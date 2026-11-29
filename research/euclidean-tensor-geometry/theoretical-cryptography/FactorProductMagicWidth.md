# A robust cut-width obstruction to minimum-T product-magic compilers

The exact signed-check tree and joint-cut methods are efficient at low width. A plausible compiler would first minimize T count in a unitary circuit, then put its product-magic Choi description into a good Clifford coordinate system, and compress the check tensor to small tree width. That strategy need not work, even for an explicit family of two non-Clifford layers and a constant-gap output. The obstruction here is to preserving a full check tensor in the specified coordinates, not to simulating the example semantics, and not to P = BQP.

## What is invariant

Consider an n-qubit unitary with a decomposition into 2n odd-π/8 Pauli rotations about independent binary Pauli labels, with possible endpoint Cliffords. Its normalized Choi vector has no stabilizer, and in word coordinates is a product of 2n one-qubit states with two Pauli components of magnitude 1/√2 and the third zero. Indeed, the ordered word basis gives a Clifford from the 2n coefficient bits onto the physical Choi register; see [FactorIndependentPauliCosets.md](FactorIndependentPauliCosets.md). The Choi stabilizer nullity 2n also proves T-count optimality, and every other minimal T decomposition on the same n qubits gives such a product description.

More generally, take *any* Clifford frame on that same Choi register in which the vector is a product of pure one-qubit states. It differs from the first frame only by permuting sites and applying single-site Cliffords. To prove this, the largest nonidentity Pauli expectation magnitude in the original product is 1/√2, attained at exactly 4n labels, with two anticommuting labels per site. Clifford conjugation preserves these facts. In the new product no component magnitude exceeds 1/√2, and every weight at least two gives at most 1/2. Each site can supply at most two maximizing components by its Bloch norm. Therefore every site supplies exactly two, with third component zero. Their anticommutation graph is the disjoint union of one edge per qubit. The Clifford matches whole edges, hence maps the two independent Pauli generators of each site to a single matched site, signs included. After the site permutation the symplectic and sign action is exactly a product of one-qubit Cliffords.

Fix any right-boundary stabilizer input |s>, namely the physical right projector I⊗|s̄><s̄|. Its conjugate in every such product frame is a signed Pauli projector. The cut rank of its normalized operator tensor (each magic site carries both vectorized indices) is invariant up to a site permutation, because the conjugations just proved are local. The same is true after multiplying by any Pauli readout on the physical left: this becomes a product Pauli in the frame and does not change the cut singular values. The exact selection probability in the normalized Choi state is 2^-n, for *every* unitary U and input |s>. In particular, this is a fully gap-preserving normal form with known selection mass: the failure below concerns compiler width, not gap or merely inability to find the denominator.

## An explicit family

Let A be the binary adjacency matrix of a simple bounded-degree edge-expander on k vertices. Write

    B = [[A, I_k],
         [I_k, 0  ]],       n = 2k.

It is symmetric with zero diagonal and invertible over F₂, because B(a,b)=0 gives a=0 and then b=0. Let D_B be the layer of CZ gates supported on the edges of B, and let R be the product of all n single-qubit exp(iπ X_i/8). Set

    U = R D_B R D_B.

This gives two commuting rotation groups in written order. Their axes are P_i = X_i and P_(n+i) = D_B X_i D_B = X_i Z^[B e_i]. All 2n labels are independent: a relation entails equal early and late masks a and then B a = 0. Thus they use exactly the minimum number 2n of T gates without extra qubits. The circuit has O(k) gates since the graph degree is bounded.

For input |0^n>, write word labels in two groups, u and v. Right multiplication by Z^b is a toggle (a,a), a=B^-1 b, up to a known signed phase. Reordering the words gives sign (-1)^(v^T B a): within each group axes commute, and only late axes in the first word cross early axes in the second. Consequently the check-label space of the right projector in product coordinates is exactly

    L = { ( X masks (a,a), Z masks (0,Ba) ) : a ∈ F₂^n }.

The global signs make the checks commute but do not enter their cut width.

On any division C|D of coefficient sites let S be the data indices whose two sites lie in C, T those whose two sites lie in D, and J the split pairs. Let L_C^late and L_D^late be the data indices whose *late* site is in C and D respectively. For checks supported entirely in C, a vanishes outside S and B a vanishes on L_D^late, with the converse also true. Thus the quotient dimension of [FactorSignedCheckTree.md](FactorSignedCheckTree.md) is exactly

    λ(C) = |J| + rank B[L_D^late,S] + rank B[L_C^late,T]
         ≥ |J| + 2 rank B[S,T].

The last step uses symmetry and the complete pairs. The exact flattened tensor rank is 2^λ(C), and its nonzero normalized singular values are all 2^(-λ(C)/2).

## Every small-leaf tree has a large cut

Use weight one on each of the 2k coefficient sites of the original k core vertices, and weight zero on the leaf-vertex coefficient sites. A subcubic branch tree whose physical leaf blocks each carry at most 2k/3 core weight has a cut with both core weights between 2k/3 and 4k/3. This follows from a weighted tree centroid: each component after removing it has at most half the weight, and one of at most three components must have at least a third; a centroid cannot be a leaf under the assumed bound on its weight. In particular the conclusion holds for every grouping into blocks of size O(log k).

On this cut let S_0,T_0,J_0 be S,T,J restricted to the core vertices. If |J_0| is linear in k, the quotient bound suffices. Otherwise, more explicitly, let d be the degree bound of A and h>0 satisfy e(E,E^c)≥h min(|E|, k−|E|) for all E. When |J_0|≤min(1/6,h/(8d))k, the split-pair count and cut balance give both |S_0|,|T_0|≥k/4. The expander has at least hk/4 crossing edges from S_0; at most d|J_0| can run to J_0, leaving at least hk/8 edges from S_0 to T_0. Repeatedly pick a crossing edge and discard every edge incompatible with an induced matching in this bipartite subgraph. At most 2d² edges are discarded per pick: they have an endpoint in one of the two across-cut endpoint neighborhoods. The selected induced matching is an identity submatrix of A[S_0,T_0] and has size at least hk/(16d²). Since this is a submatrix of B[S,T], λ(C) is Ω(k) in every case.

The constants and circuits can be uniform. For example use the Margulis–Gabber–Galil graphs on (Z/qZ)², q≥3, suppress loops and repeat edges. The spectral gap of the degree-eight multigraph gives positive uniform edge expansion by its Laplacian on centered indicator functions; suppression loses at most a factor of eight in crossing edges. The vertex (0,0) has at least the four distinct neighbors ±(1,0), ±(0,1) in the resulting simple graph. See [Gabber and Galil](https://doi.org/10.1016/0022-0000(81)90040-4) and [Hoory, Linial and Wigderson, §8](https://doi.org/10.1090/S0273-0979-06-01126-8). This constructs the requisite instance list by modular arithmetic, not a search over random graphs.

Across a cut with λ=Ω(k), any operator approximation with Schmidt rank ≤D has squared Frobenius error, divided by the target's squared Frobenius norm, at least 1−D 2^(-λ). This follows by retaining at most D singular values of the flat spectrum. Hence a polynomial-bond tree on small leaf blocks cannot even approximate the full check tensor to a fixed relative Frobenius error less than one. This applies in *every* product-magic Clifford frame or minimum-T word representation on the same n-qubit data register, after transporting the cut by the site permutation.

## The true output retains a constant gap

Take physical left readout Z_i at any core vertex with degree δ_i≥4 in B, e.g. the designated vertex above. Let θ=π/8. Pulling the observable back through the first R gives cos(2θ) Z_i−sin(2θ) Y_i. The diagonal D_B fixes Z_i and multiplies Y_i by Z on those δ_i neighbors. The rightmost D_B fixes |0>, and on R|0> the single-qubit means of Z and Y are cos(2θ) and sin(2θ). Therefore

    <0|U† Z_i U|0> = 1/2 − 2^(-(δ_i+2)/2) ≥ 3/8.

Equivalently the more likely fixed output has probability at least 11/16, outside the usual 1/3–2/3 gap. An opposite fixed output label gives the other sign if wanted. Known exponentially small postselection does not alter this gap. This particular readout is easy to compute directly by the same formula; no semantic lower bound on it is asserted.

## Relation and limitations

The ingredients of graph cut rank and Schmidt-rank-width simulation are known; see [Oum](https://doi.org/10.1016/j.jctb.2005.03.003) and [Van den Nest et al.](https://arxiv.org/abs/quant-ph/0608060). The point here is invariance over *all* size-preserving product magic frames, coupled to a uniformly explicit constant-gap unitary family and the exact signed-check quotient formula. The earlier [independent-axis note](FactorIndependentPauliCosets.md) concerned chronological rotation ranks and whole-unitary Cliffords, not this graph cut obstruction.

The result does not cover arbitrary stabilizer encodings that do not make the Choi state a site product, nonminimum-T circuits, ancillary workspaces, coarse blocks with nonstandard local contraction, readout-specific simplifications, or errors measured only against the eventual product-magic contraction. Nothing rules out a general compiler using such changes. In particular a lower bound in relative Frobenius norm is not a lower bound for constant-gap decision approximation.

Finite replay: run `python3 verify_factor_product_magic_width.py` in normal mode. It compares right-word signs directly by ordered Pauli multiplication, checks 8,464 cuts by exhaustive supported-subgroup counts and an additional 600 cuts from the explicit grids, and checks all small output means by exact Heisenberg expansion over Q(√2). The expander lower bound and the frame-invariance proof do not rely on finite testing.
