# A Hellinger cut screen for arbitrary fixed-width Clifford input blocks

**Theorem.** Fix a finite alphabet of algebraically specified pure or mixed qubit states, each on at most b qubits, for any fixed b. An input is a tensor product of arbitrarily many such blocks and a known stabilizer ancilla. For an arbitrary supplied Clifford isometry and a specified product of positive trace-at-most-one effects on disjoint constant-width output blocks, with identity on all other outputs, the event probability has a deterministic additive ε estimate in polynomial bit time in the description and 1/ε. Constants may depend on the alphabet and the output block width. No decomposition of the circuit, geometric locality, entangling-depth bound, or bound on the number of nonstabilizer blocks is required.

This removes the two-qubit width bound of the [positive Pauli-envelope approach](./FactorTwoQubitPauliEnvelope.md) without assuming its envelope at larger width, where that note gives an exact counterexample. The new high-cut screen bounds a two-copy Hellinger affinity and uses an off-diagonal rank dichotomy. The low-cut deterministic Choi algorithm is as in the prior notes. This estimates a requested additive probability, not a relative probability, general sampling, adaptive magic-state computation, or the unrestricted BQP decision problem.

## 1. Primitive pure blocks and their characteristic distributions

A mixed block may first be purified within an enlarged constant-width block. Extend the Clifford by the identity on these new qubits and leave them untested. A finite algebraic mixed alphabet gives a finite algebraic pure alphabet, using principal square roots of its densities. Thus it suffices to treat pure blocks, with possibly a different fixed bound b.

For each pure alphabet element, split off any factors which become separate after a Clifford on that one block. A Clifford split corresponds to a decomposition of its symplectic Pauli space as C⊕C^⊥ with C nondegenerate and proper; a split is allowed precisely when a corresponding marginal is pure. Repeat until no such split remains. This is a finite algebraic preprocessing, and the inverse changes of coordinates can be incorporated into the input Clifford. Move any remaining single-qubit stabilizers into the known ancilla. If a pure block were an eigenstate of a nonidentity Pauli, a Clifford taking that Pauli to a single Z would split off a known stabilizer; so every remaining block has
```
w_i(x)=|⟨ψ_i|P_x|ψ_i⟩|² < 1 for x≠0,    w_i(0)=1.
```
Call these residual blocks primitive. All estimates below have constants uniform across their finite alphabet. If there are no residual data blocks, the stabilizer Choi contraction below applies with no reference inputs.

Let P_i(x)=2^(−b_i)w_i(x) on the block's F₂^(2b_i) label space, and P=⊗P_i. This is a probability distribution by the Pauli Parseval identity. Its support spans the whole local space: for a pure density the symplectic Fourier transform gives E_(x~P_i)(−1)^⟨u,x⟩=w_i(u), from expansion of Tr(ρ_i P_u ρ_i P_u). A proper span of the support would imply w_i(u)=1 for a nonzero annihilator u. Each P_i has a unique largest atom at zero. Fix for each type a binary basis chosen from its positive support.

## 2. A two-copy affinity controls a virtual marginal

Let M be a **nondegenerate** subspace of the entire data Pauli space. It defines a virtual tensor subsystem, realized by some Clifford of the data, with complement M^⊥. Let π be the symplectically self-adjoint projection onto M along M^⊥. Let σ_M be the virtual marginal of the actual product pure data state. Write
```
m(M)=max number of independent coordinate restrictions on M, using at most b_i per block,
r(M)=dim M/2,     E(M)=m(M)−r(M).
```
The quota rank is independent of the choice of coordinate bases per block (expand a nonzero minor in their spans). It is at least r(M): impose one arbitrary local Lagrangian constraint in each block with quota b_i; the common kernel in M is isotropic and hence has dimension at most r(M).

Vectorize the pure data density as a unit Hilbert–Schmidt vector. In the normalized Pauli basis its coordinate magnitudes are √P(x). Clifford changes of symplectic coordinates are signed permutations of that basis. The reduced purity of the vectorized density across M|M^⊥ is (Tr σ_M²)², by its product of the original Schmidt probabilities in ket and bra. Take absolute values term by term in the swap expansion of this purity. The swap of the M-coordinates between labels x,y is
```
(x,y) ↦ (x+π(x+y), y+π(x+y)).
```
In characteristic two this map leaves their difference d=x+y unchanged. Consequently
```
(Tr σ_M²)² ≤ H(π)
 := Σ_(x,y) √(P(x)P(y)P(x+πd)P(y+πd))
  = E_d ∏_i g_i(d_i,(πd)_i).
```
Here the d_i are independent with law D_i(d)=Σ_z P_i(z)P_i(z+d), the conditional law of x_i given d_i is R_(i,d)(z)=P_i(z)P_i(z+d)/D_i(d), and
```
g_i(d,c)=Σ_z √(R_(i,d)(z) R_(i,d)(z+c)).
```
Values at zero-mass d can be defined arbitrarily in [0,1]. Each g_i lies in [0,1] by Cauchy–Schwarz. Since R_(i,0) has a unique maximum at zero, for every nonzero c it is not invariant under translation by c. Thus a common constant ζ>0 satisfies
```
g_i(0,c) ≤ 1−ζ for c≠0,      D_i(0) ≥ u > 0
```
on the finite alphabet. For every chosen local basis direction v, D_i(v)≥2P_i(0)P_i(v)>0. A common τ>0 allows each such difference law to be written as a mixture of the uniform pair {0,v}, of weight τ, and a residual law.

### If a cross-block rank is high

Let h be the maximum rank of π's submatrix on rows in a set of blocks and columns in its complement, using the positive-support input coordinate bases. Take an invertible h-minor across such a cut. Thin its independent columns to at most one per block, then thin independent rows to at most one per block, then take another independent set of columns on those rows. This gives an invertible s-minor, s≥h/(2b)², using disjoint row and column blocks and at most one coordinate per block.

In each selected column block, expose whether the difference was drawn from its uniform pair {0,v}. Condition on the set J of active columns and choose |J| independent rows of the thin minor on those columns. Their blocks are all distinct and disjoint from the active columns. Now expose the differences in those row blocks and all nonactive coordinates, keeping only chosen rows whose block difference is zero. Let K be the remaining rows. The active binary bits make these projected row coordinates independent uniform bits, since the restrictions to J were linearly independent. For each such row a nonzero projected coordinate implies a nonzero local shift, and contributes at most 1−ζ rather than 1. Drop all other factors. This bounds the conditional affinity by (1−ζ/2)^|K|. Before exposing row differences, each chosen row block has zero difference independently with probability at least u. Averaging rows and then column activations yields
```
H(π) ≤ (1−τ u ζ/2)^s ≤ exp(−c₁ h)
```
for a positive alphabet constant c₁. Independence of which rows were selected from row differences is why the selection is made just after column activation.

### If all cross-block ranks are small

An elementary rank-completion argument gives a block-diagonal linear map of rank distance O_b(h) from π. If h=0 this is immediate. Otherwise take row and column index sets I,J of an invertible h-minor of maximum cross-block rank, with disjoint block supports. Let K₀ be the union of their occupied blocks, of size at most 2h. Form the residual
```
Q = π − π_(·,J) (π_(I,J))⁻¹ π_(I,·).
```
Any entry of Q outside K₀ on two distinct blocks is zero. Indeed, augment the h-minor by that row and column; their blocks are still disjoint across row and column supports, so a nonzero Schur complement would increase h. Keep only the diagonal blocks of Q outside K₀, setting all K₀ blocks to zero; the resulting block-diagonal map D differs from π by rank at most s₀=(8b+1)h. The removed Schur term has rank h and a matrix supported on the rows or columns of K₀ has rank at most twice the number of those coordinates.

Since π is self-adjoint and idempotent for the symplectic adjoint, rank(D−D*)≤2s₀ and rank(D²−D)≤3s₀. A block which is not self-adjoint or not idempotent contributes to one of those ranks, so there are at most 5s₀ such blocks. Set them to zero. This gives a block-diagonal symplectically self-adjoint projection π₀ at rank distance at most
```
s₁=(1+10b)(8b+1)h
```
from π. Its image M₀ is a direct sum of nondegenerate local spaces (the image of a self-adjoint projection is complementary to its orthogonal space).

If a local component of π₀ is proper and nonzero, there is a uniform fixed gap in
```
E_(d_i) g_i(d_i,π₀,ᵢ d_i + c) ≤ 1−γ
```
for every fixed translation c in that block. For c≠0 use the event d_i=0 and the gap ζ. For c=0, the expectation is the Hellinger affinity of P_i×P_i with its virtual subsystem swap. Equality would make those two distributions equal, equivalent to all rank-one rectangle identities P_i(a,b)P_i(a′,b′)=P_i(a′,b)P_i(a,b′) on the virtual split. Thus P_i, and with w_i(0)=1 also w_i, would factor across that split. The sums of w_i on the two nondegenerate component spaces are at most the respective subsystem dimensions (they equal dimension times the reduced purity). Their product is the full sum 2^b_i, so both marginals would be pure. That contradicts primitive preprocessing. There are finitely many types and symplectic projections, so the strict gap is uniform. If no such local type has any proper split, only the c≠0 clause is needed and the following bound uses zero proper blocks.

For any d, the correction (π−π₀)d ranges in at most 2^s₁ vectors. Dropping the constraint that selects which correction occurs and summing over all possibilities, then using the independent local difference variables, gives
```
H(π) ≤ 2^s₁ (1−γ)^N,
```
where N is the number of proper nonzero local components of π₀. Other blocks contribute at most one. Finally, M and M₀ intersect in codimension at most s₁ in either (restrict π−π₀ to their images), so the two quota ranks differ by at most s₁, and the two half-dimensions differ by at most s₁. E(M₀)≤b N because a full or empty local space contributes zero to the defect, and any proper local space contributes at most b. Thus E(M)≤b N+2s₁.

Combining the cases, H(π)≤exp(−c₂ E(M)) for some fixed c₂>0. For example take α=γ/(6b). If s₁≤α E(M), then E(M)−2s₁≥0 and the last bound has logarithm at most s₁−γ(E(M)−2s₁)/b≤−γ E(M)/(2b). Otherwise h=s₁/[(1+10b)(8b+1)] gives the high-cut bound. No maximum-cut optimization is needed in the simulator: the dichotomy only proves an inequality. Taking the square root bounds Tr σ_M².

## 3. Degenerate label spaces and the Choi screen

For any subspace L, let r be the half-rank of its form, F=dim L−r, and E(L)=m(L)−r for the same quota m. As above E(L)≥0. Split L=M⊕R into a nondegenerate part of dimension 2r and its radical of dimension d₀. In a Clifford normal form the quantity
```
ν(L) = 2^(−F) Σ_(x∈L) ∏_i w_i(x_i)
```
is the purity of the classical–quantum state obtained by measuring the commuting labels of R and keeping the virtual subsystem M. This follows by expanding that state in the Paulis on M and the diagonal characters of the R register. If the outcome probabilities are p_z and the conditional M states are σ_z, then ν=Σ_z p_z² Tr σ_z². Two upper bounds are max_z p_z and Tr(Σ_z p_z σ_z)² (cross terms are nonnegative).

Put β=max_(i,x≠0)w_i(x)<1. The maximal R-outcome probability is at most the uniform average over labels in R of their absolute Pauli expectations, by the commuting projector expansion. Choose a binary information set of d₀ coordinates of R and keep one pivot per occupied block, at least d₀/(2b) pivots. Those bits are independent uniform. A one in one of them forces a nonzero label of that block and contributes at most √β. Hence
```
max_z p_z ≤ ((1+√β)/2)^(d₀/(2b)).
```
If d₀≥E(L)/2, use this bound. Otherwise m(M)≥m(L)−d₀ by restriction, so E(M)≥E(L)/2 with the same r. Use the nondegenerate marginal bound of Section 2. Thus for some common q<1,
```
ν(L) ≤ q^E(L).
```

For an output subset A of the Clifford isometry, let k_A be the dimension of its supported code stabilizer and put b_A=|A|−k_A. The supported centralizer pulls back to a Pauli label image L_A on the data, after removing ancilla stabilizer labels. As in the [blockwise Choi argument](./FactorTwoQubitPauliEnvelope.md), F(L_A)≤b_A by its embedding in the 2b_A-dimensional symplectic quotient, and the output purity is
```
Tr ρ_A² = 2^(−b_A) Σ_(x∈L_A) ∏_i w_i(x_i) = 2^(F(L_A)−b_A) ν(L_A).
```
Minimizing Choi entropy over unions of whole reference blocks gives
```
e_A = b_A + min_T (Σ_(i∈T)b_i − dim(L_A∩V_T))
    = (b_A−F(L_A)) + (m(L_A)−r(L_A)).
```
The second equality is the same linear/partition matroid intersection formula with quotas b_i. The rank-side set in its min formula can be taken as whole blocks: when at least b_i coordinates of a block are outside that set, deleting the included ones leaves its complement quota unchanged; when fewer are outside, adding those remaining ones loses as much complement quota as it can gain in linear rank. Thus Tr ρ_A² ≤ q_0^(e_A) for q_0=max(q,1/2)<1. If A is a union of tested output blocks, the queried event on A has trace at most one and probability at most ||ρ_A|| ≤ √(Tr ρ_A²). The full event is bounded by this subevent. A large e_A therefore certifies that zero is a sufficient additive answer.

## 4. Deterministic low-cut computation and scope

The low-cut computation is the [original Choi algorithm](./FactorBalancedMagicChoi.md) with the block grouping in [the two-qubit proof](./FactorTwoQubitPauliEnvelope.md). On any binary tree of the tested output blocks, minimize e_A by deterministic index-space submodular minimization of the integer stabilizer entropy. The inclusion-minimal reference minimizers are nested and disjoint for descendant and disjoint output branches, respectively, from symmetric submodularity. A large e_A is handled by Section 3. Otherwise e_A=O(log(1/ε)) at every used node, and the Choi tree support dimensions are polynomial in 1/ε. Extra reference qubits at a merge number at most the sum of the three cut entropies, by their maximally mixed reduced state and Araki–Lieb plus subadditivity. Stabilizer overlaps give exact tensors via signed tableaux. Local reference states are contracted on whole input blocks, and extra algebraic precision O(n) accounts for the Choi normalization.

The unobserved side of the root contributes scaled logical stabilizer-projector expectations and their polarization differences. Their scale is bounded by the root support dimension, since the support marginal on its reference side is that dimension times the maximally mixed state. In the stabilizer-generator average, each local Hermitian Pauli expectation is a bounded real function of at most 2b binary linear forms, a convex combination of Boolean signs of degree at most 2b. The generator phase has degree at most three by the ordinary mod-four Pauli formula. The product is in the convex hull of signs of bounded-degree polynomials. [Viola's small-seed generator](https://www.cs.columbia.edu/~viola/papers/d.pdf) therefore gives deterministic inverse-polynomial additive error in polynomial bit time; explicit convex decompositions are not required. This also establishes the claimed bit-time bound for fixed algebraic alphabets and polynomial-time specified output effects. Input purification is internal to the reduction and does not add measured registers.

[Jozsa–Van den Nest](https://arxiv.org/abs/1305.6190) and [Pashayan–Bartlett–Gross](https://arxiv.org/abs/1712.02806) distinguish exact marginal computation, randomized additive partial estimation, and sampling for extended Clifford families. [Bu–Koh](https://arxiv.org/abs/1902.11257) give other approximation techniques with Pauli-rank and circuit ensembles; [Van den Nest et al.](https://arxiv.org/abs/quant-ph/0608060) give the low-width tensor-network precedent. The present result is a worst-case deterministic specified-event theorem for fixed block alphabets, using the rank-to-Hellinger estimate above in place of an a priori width restriction. The proof uses the unchanged difference under a binary swap; it is not an extension to arbitrary odd-prime Clifford blocks, a claim about uniformly varying alphabet gaps, or a solution of P versus BQP. These comparisons do not establish priority.

Normal replay from the enclosing research directory:
```
python3 theoretical-cryptography/verify_factor_pauli_hellinger_screen.py
```
Finite checks use exact stabilizer-label ranks and rational lower/upper square-root intervals for the Hellinger expressions. They do not substitute for the analytic contraction or complexity argument.
