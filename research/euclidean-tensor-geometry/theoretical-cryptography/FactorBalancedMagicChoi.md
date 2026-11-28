# Deterministic Clifford product-marginal simulation from Choi entropy and balanced magic

Fix a rational β with 1/3≤β<√2−1 and 0<ε<1/2. A supplied Clifford isometry V encodes t data qubits into n output qubits; it may append any known pure stabilizer state, including entangled stabilizer ancillas, before applying a Clifford. Every data input is a pure one-qubit state satisfying
```
max{|⟨X⟩|², |⟨Y⟩|², |⟨Z⟩|²} ≤ β.                         (1)
```
For an arbitrary specified subset S of output qubits and arbitrary pure one-qubit vectors φ_i on S, the product-event probability
```
p = ⟨ψ| V† ( (⊗_(i∈S)|φ_i⟩⟨φ_i|) ⊗ I_(S^c) ) V |ψ⟩,
    ψ=⊗_(i=1)^t ψ_i,
```
has a **deterministic** additive ε estimator in poly(n, total input bit length, 1/ε) bit time for fixed β. The output projectors need not be Pauli, all of S may be included, the Clifford depth is unrestricted, and the number t of magic inputs can be linear. Condition (1) includes the cube directions (±1,±1,±1)/√3 on the Bloch sphere. It does not cover the usual equatorial π/4 magic state with square coordinate 1/2. As a special case the full product-to-product transition of a square Clifford is efficient under (1) on either side, by taking the adjoint of the Clifford. This is not a full-distribution sampler, a relative-error estimate, or a statement about P versus BQP.

[Jozsa–Van den Nest](https://arxiv.org/abs/1305.6190) and [Koh](https://www.scottaaronson.com/6s899/daxkoh.pdf) separate differently extended Clifford models and exact strong from weak simulation. For full product-state fidelity, Pauli-distribution importance sampling gives randomized additive estimates, e.g. the framework of [distributed inner-product estimation via Pauli sampling](https://doi.org/10.1103/g53f-z8cr); the conclusion here is deterministic and includes partial product events. The low-Schmidt-width simulation principle itself is standard [Van den Nest–Dür–Vidal–Briegel](https://arxiv.org/abs/quant-ph/0608060). The added ingredients used here are a certified high-entropy rejection condition from maximal independent transversals, a consistent tree of minimizing reference-input sets, and a bounded-normalization treatment of the unmeasured complement.

## 1. An entropy bound on every occupied product event

Use binary Pauli labels, two coordinates per qubit, with the usual nondegenerate symplectic commutation form. Signs of Hermitian Paulis are kept in tableaux but ignored in the dimension calculations. Let P_A denote the output label space supported in A⊆[n], and let V_T denote the data label space supported in T⊆[t]. Let S_code be the output code stabilizer, the image under the Clifford of the n−t independent ancilla stabilizer generators. For an output subset A let
```
k_A = dim(S_code ∩ P_A),
W_A = P_A ∩ S_code^⊥,
L_A = image of W_A on the t data Pauli labels,
l_A = dim L_A.
```
The quotient image is obtained by pulling an output label back through the Clifford and removing its ancilla factor (which must be in the unsigned ancilla stabilizer). Its kernel on W_A is S_code∩P_A. Therefore dim W_A=k_A+l_A. Orthogonality to the k_A local stabilizers inside the 2|A|-dimensional nondegenerate space P_A implies
```
l_A ≤ 2(|A|−k_A).                                           (2)
```

Write ρ_A for the actual output reduced state on A from ψ. In its Pauli purity expansion, a Pauli not in W_A has zero expectation because it anticommutes with a code stabilizer. Each label x∈L_A occurs exactly 2^{k_A} times among labels in W_A, with possibly different signs, irrelevant when squared. With w_i(x_i)=|⟨ψ_i|P(x_i)|ψ_i⟩|² and w_i(0)=1, this gives
```
Tr ρ_A² = 2^(k_A−|A|) ∑_(x∈L_A) ∏_i w_i(x_i).             (3)
```

For the stabilizer Choi state |χ⟩=(V⊗I)|Bell⟩^t with normalized Bell factors, let E(A,T) be the base-two entropy of the union of output sites A and reference data sites T. The supported Choi stabilizer labels on A∪T have dimension k_A+dim(L_A∩V_T): every W_A element has a unique reference label given by its input data Pauli (transposition alters only the sign), and support restricts that label to T. The stabilizer reduced density is the normalized projection onto the joint +1 eigenspace of its supported generators. Hence
```
E(A,T) = |A| + |T| − k_A − dim(L_A∩V_T).                    (4)
```
Put e_A=min_T E(A,T).

Interpret the 2t coordinate columns of a generator matrix of L_A as a binary linear matroid, and intersect it with the partition matroid taking at most one coordinate per site. Let m_A be the largest common independent size. In [Edmonds' matroid intersection formula](https://www.zib.de/userpage/groetschel/pubnew/paper/groetschellovaszschrijver1988.pdf) one may restrict the rank-side set to unions of whole sites: removing a lone included column from a site cannot increase the linear rank or change the partition rank of the complement. With the rank-side set consisting of sites outside T, the linear rank is l_A−dim(L_A∩V_T) and the other rank is |T|. Thus
```
m_A = min_T { |T| + l_A − dim(L_A∩V_T) },
e_A = |A|−k_A−l_A+m_A.                                      (5)
```

Extend a maximum transversal of m_A coordinates to an information set of l_A independent columns. The extension cannot use any unrepresented site: otherwise that column alone could extend the common independent transversal. There are exactly 2m_A−l_A single-pivot sites and l_A−m_A double-pivot sites. Each assignment of pivot bits corresponds to a unique x∈L_A. Drop nonpivot site weights, which are at most one. At a double-pivot site the four weights sum to 2 by purity of ψ_i. At a single-pivot site the weights are bounded by 1 when the pivot is zero and by β when it is one. Consequently (3) gives
```
Tr ρ_A² ≤ 2^(k_A−|A|+l_A−m_A) (1+β)^(2m_A−l_A)
         ≤ ((1+β)²/2)^e_A.                                  (6)
```
The second inequality uses (2) in the form 2m_A−l_A≤2e_A. For any A⊆S, the whole product event is contained in its product event on A. That probability is at most ||ρ_A||≤√Tr ρ_A². Therefore
```
p ≤ q^e_A            for every A⊆S,       q=(1+β)/√2<1.       (7)
```
The pure-data assumption was used at double pivots. Stabilizer ancillas need not obey (1).

## 2. A consistent low-entropy decomposition

The entropy E is the pure-state Choi entropy, hence symmetric under complement and submodular by strong subadditivity. For fixed A, minimize E(A,T) over T by deterministic [submodular minimization](https://homepages.cwi.nl/~lex/files/minsubm6.pdf), with the integer rank oracle (4). Choose the inclusion-minimal minimizer T(A). It is unique because intersections of minimizers are minimizers. Equivalently minimize (t+1) E(A,T)+|T|.

Two consistency facts hold. If A⊆B, submodularity applied to A∪T(A) and B∪T(B) shows that T(A)∩T(B) is also a minimizer for A (the other competitor is T(A)∪T(B) for B). Thus T(A)⊆T(B). If A and B are disjoint, symmetric submodularity implies the inequality with the two set differences in place of intersection and union (apply submodularity to one set and the complement of the other). Hence T(A)\T(B) is also a minimizer for A, and T(A) and T(B) are disjoint.

If S is empty output one. Otherwise fix any binary tree with leaves the sites of S. Each node A denotes the subset of its descendant outputs. Compute T(A) for these O(n) nodes; choose an integer L=O_β(log(1/ε)) such that q^L≤ε/2, e.g. with a fixed rational q'∈(q,1) instead of q. If any e_A>L, return zero, certified by (7). Otherwise let Y_A=A∪T(A) as sites of the Choi state. The child sets are disjoint subsets of their parent. At an internal node its unused sites B=Y_A\(Y_{A_1}∪Y_{A_2}) are all references. Their reduced state is maximally mixed, because the entire input-reference marginal of the Choi is I/2^t. Araki–Lieb and subadditivity give
```
|B| = S_entropy(B) ≤ E(A,T(A)) + S_entropy(Y_{A_1}∪Y_{A_2}) ≤ 3L.
```
A leaf includes its output and at most L+1 reference qubits, by the same inequality. This also handles isometries having many pure output-side ancillas; bounding |T| from below by |A|−e_A would not in general be valid.

For every node, the support of its reduced Choi state has orthonormal dimension D_A=2^{e_A}≤2^L. Choose a stabilizer basis of that support by extending its supported signed stabilizer generators to a maximal commuting set and varying the added eigenvalue bits. Equivalently use an explicit stabilizer code Clifford encoder for these logical basis bits. The support at a parent lies in the tensor product of its two child supports and the full space of B: the complementary projector to each child support annihilates the global state, hence annihilates the parent support. The parent-to-child tensor entries are the overlaps of a parent basis vector with the tensor product of two child basis vectors and a computational basis vector on B. At a leaf use its ordinary computational basis. These are phase-aware inner products of stabilizer states and are computable deterministically by the [binary affine/quadratic normal form](https://arxiv.org/abs/quant-ph/0304125) and quadratic Gauss sums. Fix the phase of each chosen basis consistently across incidences (one construction is an explicit Clifford encoder); global root phase does not affect the resulting probability. The number of entries per node is at most 2^{O(L)}, and this gives exact tree tensors in the small-cut case, not an ansatz.

## 3. Leaving some output qubits unmeasured

Put T=T(S), Y=S∪T and Z=Y^c. The Schmidt rank at the root is D=2^{e_S}. Its nonzero Schmidt weights are uniform, so use
```
|χ⟩ = D^(−1/2) ∑_(v=1)^D |ξ_v⟩_Y |η_v⟩_Z,
η_v = √D (⟨ξ_v|⊗I)|χ⟩,
```
where ξ_v is the logical computational stabilizer basis at the root. The η_v are an orthonormal stabilizer basis of the other reduced support. Set
```
a_v = ⟨φ_S, bar ψ_T|ξ_v⟩,
B_uv = 2^{|T^c|} ⟨η_u|I_(S^c)⊗|bar ψ_(T^c)⟩⟨bar ψ_(T^c)| |η_v⟩,
A_v = 2^{|T|/2} a_v.
```
The overbar is computational-basis conjugation. The Choi contraction identity is
```
p = D^(−1) ∑_(u,v) overline(A_u) A_v B_uv.                   (8)
```
The TTN evaluates the a_v. Multiplication by 2^{|T|/2} is handled by O(n) extra absolute-precision bits. Also |A_v|≤√D, since |ξ_v⟩⟨ξ_v| is bounded by the root support projection, whose marginal on T is D I/2^{|T|}.

To estimate B use the same bounding observation on the other side. For any unit η in the reduced support on Z, |η⟩⟨η| is dominated by its support projection, whose marginal on T^c is D I/2^{|T^c|}. For a stabilizer η the marginal is (2^{-f}Pi), a uniform stabilizer projection of rank 2^f. The scaling (2^{|T^c|-f}) is therefore at most D, even if Z contains exponentially many dimensions. Thus each scaled diagonal product expectation is a factor of at most D times a stabilizer-projector expectation on bar ψ_(T^c). For off-diagonal entries use the polarization differences of the expectations on (η_u±η_v)/√2 and (η_u±iη_v)/√2. These are stabilizer states: the corresponding logical two-word superpositions of ξ_u,ξ_v are stabilizer, and projecting the Choi onto their conjugate-coefficient bras gives the η superpositions with the stated phases. To compute their tableaux, apply the logical encoder inverse and ordinary stabilized projection on Y. All the projected norms are nonzero since the reduced density on Y is uniform on its support. The same bound applies to every polarization term. In particular |B_uv|≤D.

Here is an explicit deterministic additive estimator used in this last step. For a stabilizer projection `Π=2^{−s}∑_{u∈F₂^s}∏_j P_j^{u_j}` and a product input, its expectation is the uniform average of the product of local Pauli coefficients times a phase. The local Pauli labels are linear in u. In the canonical Hermitian convention `P(x,z)=i^{Σ_i x_i z_i} X^x Z^z`, the phase exponent is an affine plus quadratic polynomial in u mod 4 minus `Σ_i x_i(u)z_i(u)`. Each binary linear parity is degree at most two mod 4 with even quadratic coefficients. Hence the latter product has degree at most three mod 4. The total exponent is even on the Boolean cube because the generators commute and are Hermitian; Boolean Möbius inversion makes all its coefficients even, so dividing by two yields a Boolean polynomial of degree at most three. The local coefficients are bounded real functions of at most two binary linear forms, and each such function is a convex combination of Boolean signs on those two bits. Thus the overall integrand is a convex combination of signs of degree-at-most-three Boolean polynomials. The generator of [Viola](https://www.cs.columbia.edu/~viola/papers/d.pdf) for bounded-degree polynomial signs has seed length O(log s+log(1/δ)) for error δ. Enumerating seeds and evaluating the actual integrand, without constructing the convex mixture, gives deterministic polynomial-time additive δ estimation. This step does not require the auxiliary one-qubit coefficients themselves to obey (1). It is the stabilizer-projector special case of the [earlier polybox argument](./FactorDeterministicAdaptiveCliffordPolybox.md).

All D² scaled entries in (8) therefore admit deterministic inverse-polynomial accuracy. For example approximate every A_v and B_uv within ε/(100 D⁴), using O(n log(D+1)+log(1/ε)) precision bits for the TTN (a direct sum-of-products error bound suffices), and use scaled stabilizer-projector estimates with another factor D in inverse precision for polarization. Equation (8) then gives additive error below ε by the triangle inequality and factor bounds |A_v|≤√D, |B_uv|≤D. The arithmetic circuit tensors have 2^{O(L)} entries, and their stabilizer data and Choi entropy oracle have polynomial bit complexity. Local amplitude and Pauli inputs need only be efficiently given to the stated polynomial number of bits. In particular this is a uniform algorithm, not an existence of a small representation without a search procedure.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_balanced_magic_choi.py
```
The checker tests exact transversals, subset entropies and purity formulas for small Clifford isometries, verifies laminar minimizing reference sets, and replays the localized Choi contraction including nontrivial unmeasured complements. The asymptotic algorithm uses deterministic submodular minimization rather than the checker's finite subset census.
