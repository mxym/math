# Two-qubit Pauli envelopes, product marginal simulation, and an obstruction at three

Let a Clifford isometry act on an initialized tensor product of mixed or pure input blocks of one or two qubits, with any additional known stabilizer ancilla. Fix **any finite alphabet of such block states**, specified by exact algebraic matrices (or with the finite preprocessing and gap below supplied). For any specified product of positive trace-at-most-one effects on disjoint constant-width output blocks, with identity on untested outputs, the resulting probability has a **deterministic** additive ε estimator in polynomial bit time in the circuit and 1/ε. Constants may depend on the alphabet and the output block width. Entangled states within each pair are allowed, with arbitrarily many data pairs.

The proof extends [the one-site Choi-axis method](./FactorSymplecticAxisExposureChoi.md) using an exact two-qubit identity: the squared Pauli spectrum of every pure two-qubit state is a convex combination of Lagrangian incidence vectors. This identity is false already at three qubits. The failure at three qubits refutes this specific unscaled positive-envelope premise, not the existence of another simulator. The algorithm estimates specified additive probabilities, not a sampler or a resolution of P versus BQP.

## 1. Two qubits: perfect matchings yield the Pauli envelope

For an r-qubit state ρ and an unsigned Pauli label x in F₂^(2r), write w_x=|Tr(ρ P_x)|², with w_0=1 and Hermitian unitary representatives. A Lagrangian is an r-dimensional isotropic label subspace, equivalently the labels of a maximal commuting Pauli group. An envelope means a distribution on Lagrangians Λ with Pr[x∈Λ]≥w_x for every label. For a pure state one must have equality on every label, since both sides sum to 2^r by the Pauli Parseval identity.

For two qubits, identify the four-dimensional symplectic label space with the even subsets of a six-element set, modulo the full set. Intersection parity is a nondegenerate alternating form on the quotient. Every nonzero class has one two-element representative; disjoint two-element representatives commute, and ones meeting in one element anticommute. Thus the 15 nonzero labels are the edges of K₆, and the 15 Lagrangians' nonzero parts are precisely the perfect matchings. This is the standard doily incidence geometry, with the preceding quotient giving an explicit version of the identification.

For a pure state the squared Pauli spectrum is self-dual:
```
4 w_x = Σ_y (−1)^⟨x,y⟩ w_y.
```
Indeed Tr(ρ P_x ρ P_x) is w_x by rank one, and expanding ρ in Paulis proves the identity. We have Σ_(x≠0)w_x=3. Substituting into self-duality gives Σ_(f disjoint from e) w_f=1+w_e for each edge e. This implies the degree weight s_v=Σ_(f∋v)w_f equals one at every vertex: for e=uv the disjoint sum is 3−s_u−s_v+w_e, so s_u+s_v=2, and K₆ contains triangles.

Every weighted triangle has edge sum at most one. Its three Pauli labels pairwise anticommute; for such P_j the square of Σ_j a_j P_j is (Σ_j a_j²)I, and taking a_j=Tr(ρ P_j) gives Σ_j w_j≤1. These are all nontrivial odd-set inequalities on K₆ after the degree equalities: a five-vertex set has internal weight exactly 2 and a singleton has internal weight zero. By [Edmonds' matching polytope theorem](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/2014/Edmonds%20-%20Maximum%20matching%20and%20a%20polyhedron%20with%2001%20vertices%201964.pdf), nonnegativity, these degree equalities and the odd-set bounds place w in the perfect-matching polytope. This is the claimed equality envelope. For mixed ρ, mixing the envelopes from any pure decomposition dominates w by convexity of squared expectation.

### Uniform witnesses for the block states actually needed

Within two qubits, a nondegenerate symplectic plane C describes a one-qubit Pauli subsystem, with complementary subsystem C^⊥. A fixed two-qubit Clifford implements that factorization. If a block has a pure marginal in any such split, positivity puts its support in the product with that fixed pure factor, so the block itself splits into two one-qubit densities. Incorporate this local Clifford into the isometry. Treat a pure one-qubit stabilizer as part of the stabilization ancilla. A one-qubit residual input has ordinary line-envelope witnesses with all line occurrences below one: its three squared weights have total at most one, and assigning any residual mass uniformly among the three lines works unless it was a pure stabilizer already.

For a remaining two-qubit block (no pure marginal in any Clifford split), there is an envelope with both properties
```
Pr[x∈Λ] ≤ 1−η       for every nonzero x,
Pr[C∩Λ={0}] ≥ η     for every nondegenerate two-dimensional C,
```
for some η>0. To see this, first note that for every unsigned Pauli x there exists a unit vector in the support that is not a P_x eigenvector: otherwise the support lies in one eigenspace (a linear subspace cannot be the union of two proper subspaces), and that is a pure marginal on a suitable Clifford subsystem. Second, for each such C some supported pure vector must be entangled in that split. A subspace consisting entirely of product vectors has a common fixed factor. Indeed the sum of two simple tensors with different rays in both factors has rank two; after picking a fixed product vector, all other product rays must share the first factor or all must share the second, since having both distinct types would again give a rank-two sum. Such a common factor would make the corresponding marginal pure.

Include one chosen witness vector for every constraint with sufficiently small positive mass in a pure decomposition of ρ. This is possible since ρ is positive definite on its support (subtract the small rank-one terms and then decompose the positive remainder). Every component admits the exact perfect-matching envelope above. For the witness at x its occurrence is strictly less than one. For an entangled pure witness across C, the sum of its three nonzero w_x in C equals 2 Tr(ρ_C²)−1<1. A Lagrangian has intersection dimension at most one with a nondegenerate plane, so this sum is its probability to intersect C nontrivially. Averaging the component envelopes therefore proves both strict inequalities. All constraints are finite; choose their smallest positive slack as a permitted η, or any smaller rational number.

An alphabet has a fixed positive minimum η after this preprocessing. Proving existence of an envelope does not require using it in the later algorithm. If needed, the gap can be computed offline by constant-size linear programming in the probabilities of the 15 Lagrangians, with the displayed bounds on points and planes and the inequalities (w_x≤Pr[x∈Λ]). Clifford splits and the equality tests for pure marginals are finite algebraic checks. More generally the proof also covers variable input descriptions supplied with a common fixed valid η and preprocessing; no uniform dependence on a gap tending to zero is asserted.

## 2. Blockwise loss of maximal isotropic dimension

Use the symplectic direct sum W=⊕_i V_i of the remaining data label spaces, with dim V_i=2b_i and b_i=1 or 2. Let independent Λ_i in these spaces have the above domination and avoidance properties, omitting the plane property at one-qubit sites. For any subspace L≤W write ℓ=dim L, r=half the rank of its restricted form, and F=ℓ−r, the largest dimension of an isotropic subspace of L. Define m to be the maximum size of an independent set of coordinate functionals on L using at most b_i from each block. Put E=m−r≥0. To see nonnegativity, a Lagrangian condition on each block imposes at most b_i local linear constraints. Their independent rank is at most m, since any independent collection of such local linear combinations can be expanded in the fixed coordinate functionals without increasing a block quota (multilinear expansion of a nonzero minor). Their common kernel is isotropic, so ℓ−m≤F.

For a single reveal of Λ_i, put
```
L₀ = {x∈L : x_i∈Λ_i},    L′ = projection of L₀ onto the other blocks,
p_i = F(L)−F(L₀) ≥ 0.
```
The kernel of the projection is a local isotropic subspace contained in the radical of L₀, of dimension a_i. Deleting the block preserves the induced form modulo this kernel and F(L′)=F(L₀)−a_i. Also E can decrease by at most 2b_i: the coordinate independent set loses at most b_i elements of block i and at most b_i more in the restriction to L₀; all the remaining functionals on other blocks descend through the kernel. The restricted symplectic rank never increases. Over all blocks, Σ_i a_i is dim(L_initial∩⊕_i Λ_i), because every later constraint depends only on surviving coordinates, not on an already deleted local kernel, and hence
```
dim(L_initial∩⊕_i Λ_i) = F(L_initial)−Σ_i p_i.
```

If E>0, we claim that one can reveal at most two fresh blocks with conditional probability at least η² of a total penalty of at least one.

* If L has a nonzero radical, choose a block i where some radical vector has nonzero projection. With probability at least η that projection is not in Λ_i, so L₀ has lost at least one dimension of the original radical. An isotropic subspace of L₀ projects to dimension at most r in the quotient by the original radical. Thus F(L₀)≤F(L)−1 in that event.
* Otherwise L is nondegenerate. For block i let T_i:L→V_i be projection, T_i* its symplectic adjoint, and C_i=L∩V_i. If some T_i*(V_i) is not contained in C_i, the preimage B_i of C_i under T_i* is proper. The event T_i*(Λ_i)⊆C_i implies Λ_i⊆B_i, so a fixed nonzero vector of B_i^⊥ would lie in Λ_i^⊥=Λ_i. This has probability at most 1−η. In the complementary event, S=T_i*(Λ_i) has a vector not localized to i. The conditioned space is S^⊥ in L. If the form on S has positive half-rank c, then F(S^⊥)=r−c<F(L) (use dimensions and rad(S^⊥)=S∩S^⊥). If S is isotropic it is in the radical of S^⊥; its nonlocal vector survives projection off block i and is radical in L′. Use the previous case on a second fresh block. It gives a conditional further penalty with chance at least η. The two-step lower probability bound follows without an independence assumption between the selected block indices.
* If all adjoint images are local, T_i*(V_i)=C_i, because T_i* is the identity on C_i considered as a subspace of V_i. The image of T_i then has dimension dim C_i and contains C_i. This makes L the orthogonal direct sum of its C_i, each nondegenerate. Local factors equal to zero or to V_i contribute nothing to E. So E>0 forces a proper nonzero plane C_i inside a two-qubit block. With probability at least η the Lagrangian avoids this plane, and then the local maximal isotropic dimension drops from one to zero.

These steps produce adaptive batches of at most two reveals. Batches decrease E by at most 8, so there are at least ceil(E_initial/8) before it first vanishes after a batch. It need not decrease monotonically. The next axes always have their prescribed conditional distributions because no unrevealed draw was consulted. Each batch has conditional expected discount 2^(−sum of its penalties) at most q=1−η²/2. Apply the tower rule to the first ceil(E_initial/8) batches and ignore any later nonnegative penalties. The resulting moment bound is
```
E_Λ [2^dim(L∩⊕_i Λ_i)] ≤ 2^F q^ceil((m−r)/8).
```

## 3. Choi entropy and the deterministic estimate

Use the notation and exact tableau algorithm of the [original Choi proof](./FactorBalancedMagicChoi.md), now grouping entire reference input blocks. Let A be an output subset, k_A its supported output code-stabilizer dimension, b_A=|A|−k_A, and L_A the data image of supported output centralizer labels. Its symplectic form embeds into the supported output code quotient of dimension 2b_A, so F(L_A)≤b_A. The Pauli computation, valid for mixed product blocks as well, is
```
Tr ρ_A² = 2^(−b_A) Σ_(x∈L_A) ∏_i w_i(x_i).
```
The Choi entropy on A together with a set T of whole reference blocks is
```
H(A,T)=b_A+Σ_(i∈T)b_i−dim(L_A∩V_T).
```
This follows by counting the signed Choi stabilizers supported on those output and reference positions; ancillary stabilizer labels contribute the kernel of dimension k_A. Define e_A=min_T H(A,T). Matroid intersection applied to the linear rank matroid and the partition quotas b_i gives e_A=b_A−dim L_A+m. In the min formula the rank-side set may be restricted to whole blocks: if its complement in a block has size at least b_i, removing the included coordinates of that block cannot increase the objective; if the complement has size less than b_i, adding them all increases the linear rank by at most their number and lowers the partition rank by that same number. Thus one may change each block to full or empty without increasing the objective. Since e_A=(b_A−F)+(m−r), Section 2 gives
```
Tr ρ_A² ≤ 2^(F−b_A) q^((m−r)/8) ≤ q^(e_A/8).
```
Here (q≥1/2) suffices for the last comparison. A positive product test of trace at most one on A is at most sqrt(Tr ρ_A²), and any larger tested product event is bounded above by its event on A alone.

For clarity, the following checks that the remaining Choi simulation is still polynomial for mixed blocks. Form the chosen binary output tree, with measured output blocks as leaves. For each node A, minimize H(A,T) over whole input reference blocks by deterministic submodular minimization of the entropy rank oracle, with minimum-inclusion tie breaking. Choi entropy is symmetric and submodular, so the minimizing reference sets are nested on descendants and disjoint for disjoint nodes by the same intersection/union and set-difference inequalities in the cited proof. If any e_A≥O_η(log(1/ε)), the purity screen certifies returning zero to accuracy ε. Otherwise all induced stabilizer supports have dimension D_A=2^e_A≤poly(1/ε); the extra reference wires at a merge number at most three times the entropy threshold by subadditivity and Araki–Lieb, because their marginal is maximally mixed. Leaves have bounded output width and at most that width plus the threshold in reference wires. Phase-aware overlaps of logical stabilizer bases give the same exact polynomial-width tree without optimization of the tree itself. Grouping whole blocks ensures every local input density belongs to a single leaf or merge.

At the root let the Choi Schmidt bases be ξ_u,η_u with equal weights 1/D, and let T be its chosen reference set. The desired probability is a sum of D² products divided by D, using matrix entries
```
A_vu = 2^|T| ⟨ξ_v| (E_S⊗ρ_T^T) |ξ_u⟩,
B_vu = 2^|T^c| ⟨η_v| (I⊗ρ_(T^c)^T) |η_u⟩,
```
where the exponents count reference **qubits**, and the matrix superscript T denotes computational transpose. The tree contracts A entrywise, using a ket/bra pair of the polynomial-width supports. The same two marginal bounds as in the pure algorithm show (|A_vu|,|B_vu|≤D): each unit vector's projector is dominated by its Schmidt support projector, whose marginal on the assigned references is D times the maximally mixed matrix. Apply this to the diagonals and use Cauchy–Schwarz for off-diagonal positive-effect entries. The (2^{|T|}) rescaling only costs O(n) extra precision bits in the exact tree.

For B, polarization remains valid with a mixed product density. The diagonal and polarization vectors are stabilizer states on the other side of the Choi Schmidt cut (logical two-word sums with the phases ±1,±i). Tracing out the ignored outputs gives a normalized stabilizer projection whose normalization after the (2^{|T^c|}) rescaling is at most D, by the support bound. Estimate its expectation on the transpose of the product data blocks just as in the cited Choi proof. In the stabilizer-generator average each local Hermitian Pauli expectation is a real function in [−1,1] of at most four binary linear forms, since a block has at most two qubits. It is a convex combination of Boolean signs on those four bits. The commuting-generator phase has Boolean degree at most three by the mod-four phase formula. The product is therefore a convex combination of bounded-degree signs. Enumerating seeds of the [Viola generator](https://www.cs.columbia.edu/~viola/papers/d.pdf) gives deterministic inverse-polynomial additive precision without constructing those convex combinations. Taking per-entry error O(ε/D⁴), plus the at-most-D rescaling for the auxiliary estimates, proves the stated bit bound. Rounding local input states/effects within the requested precision is harmless by telescoping their trace/operator norm errors, exactly as in the earlier tableau algorithm. The purity screen relies on the stated properties of the given states, not on testing entropy by a numerical quantum simulation.

## 4. Three qubits: exact obstruction to an unconditional envelope

Number a binary unsigned Pauli label by x+8z for 0≤x,z<8, with representatives differing from X^x Z^z only by a unit scalar. Take
```
ψ = (1, −1, 1, i, 0, 0, 0, 1)/√5.
S = {3,6,7,9,10,18,19,21,33,35,36,41,42,43,47,49,52,58,62}.
a_j = 2 if j=21, and 1 for the other j∈S.
```
Every Lagrangian in F₂⁶ satisfies Σ_(j∈S∩Λ) a_j≤3. On this state, Σ_(j∈S) a_j w_j=16/5>3, so no convex incidence envelope is possible. Both finite assertions have exact certificates: enumerate spans of three independent pairwise symplectic-orthogonal vectors (or extend isotropic subspaces from dimension zero), giving 135 Lagrangians; then compute the Gaussian-integer expectations before dividing by 5 and sum the squared magnitudes, weighted as above, giving 80 before division by 25. The verifier uses no LP solver. This counterexample does not say that three-qubit product blocks evade every possible high-entropy screen.

## Related work and replay

Unlike the separate [diagonal-quadratic simulator](./FactorBiasedCZCutScreen.md), this argument allows arbitrary Clifford gates, but restricts the block width to two. The doily/Pauli incidence identification is standard; see [the two-qubit geometry review in Holweck's habilitation](https://fredericholweck.github.io/doc/habilitation.pdf), §7.2. Edmonds' polytope theorem supplies the perfect-matching integrality. [Bell-diagonal work](https://arxiv.org/abs/2610.12000) uses convex combinations of affine Lagrangian supports for a separability problem; here the supports are linear, and we compare the particular squared Pauli spectrum of a pure state and its usage in an independent-block simulation bound. [Van den Nest et al.](https://arxiv.org/abs/quant-ph/0608060) give the general low-width stabilizer tensor-network precedent, with the previous Choi method cited at the start. These comparisons do not establish priority.

Normal replay from the research directory:
```
python3 theoretical-cryptography/verify_factor_two_qubit_pauli_envelope.py
```
It checks exact matching and Pauli identities, the complete three-qubit obstruction, quota ranks, and finite mixed-size axis moments. The general simulation bound comes from the proof above.
