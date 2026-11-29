# Small redundant magic-word kernels and a logarithmic-overhead width obstruction

This strengthens the fixed-register full-unitary observation in [FactorProductMagicWidth.md](FactorProductMagicWidth.md). It treats general e redundant word relations, not only an independent or one-extra-rotation list. It is a lower bound on representing the joint input-and-word check tensor in certain exact encodings. It does not lower-bound the difficulty of evaluating an individual readout, and does not prove P ≠ BQP.

## A structural kernel theorem

Take m product magic qubits μ, each with X expectation zero and both Y and Z expectation magnitudes 1/√2. A signed rank-e commuting Pauli check group H is *unbiased* if all nonidentity checks have expectation zero in μ. Write ψ for its normalized + projection, of success exactly 2^-e. Suppose ψ is Clifford-equivalent to a product of e stabilized qubits and m−e magic qubits of the same type. Then there exists a subset J of coefficient sites (of size j) such that

    j ≤ (2e+6)(5^e−1).

The normalized state is made as follows: use a Clifford supported on J to encode e stabilizer qubits and j−e magic qubits, leave the remaining magic sites alone, then apply at most e Pauli quarter turns (a turn can touch sites outside J). Equivalently, there is a product-to-ψ Clifford decoder which is the composition of one J-local Clifford and at most e operators of form (I+P)/√2 with P an anti-Hermitian Pauli. The statement includes e=0 with J empty. It is a structure theorem; searching the local J system exactly need not be efficient for growing e.

### Selecting the core and a uniform exactness margin

Start with J empty. While some h in H has outside weight between 1 and D(j)=4(j+2e+6), add its support to J. The subgroup supported on J gains at least one independent check at each step, so at most e steps occur. The recurrence j_new≤5j+8e+24 proves the claimed bound. Write H0 for the checks supported on the final core, B for its complement. Any h outside H0 has outside weight strictly larger than D(j). Projecting H0 first leaves the normalized state φ_J ⊗ μ_B; let S0 be the full signed Pauli stabilizer of φ_J considered on J. For any Hermitian Pauli Q on J the local expectation α=<Q> on φ_J is either zero (if it anticommutes with H0) or the sum of its signed product-magic expectations over H0. In particular

    α ∈ 2^(-ceil(j/2)) Z[√2],
    |conjugate(α)| ≤ 2^e.

If |α|<1, the quadratic field norm of α−1 or α+1 gives the bound 1−|α| ≥ δ:=2^(-j-e-2). Indeed the nonzero norm is at least 2^(-2 ceil(j/2)) and the conjugate factor is at most 2^e+1. This uses the exact finite alphabet of local magic Pauli expectations, not a continuity approximation.

### Every remaining check consumes a core stabilizer coherently

The hypothesis on ψ implies that H is its entire signed stabilizer (up to labels), and that the quotient H^⊥/H has precisely 2(m−e) maximizing nontrivial Pauli cosets of expectation magnitude 1/√2. They form a symplectic basis with anticommutation graph a disjoint union of edges. Take a Hermitian representative Q of one of them. The normalized expectation of Q can be evaluated as a signed sum over h∈H/H0 of expectations of Qh in φ_J⊗μ_B. This follows by projecting H0 first, since each remaining nontrivial check still has zero expectation there.

Two such choices Qh differ outside J by a check of weight greater than D. Hence at most one term has outside weight at most D/2. The total absolute magnitude of all other terms is at most 2^e 2^(-D/4)=δ/16, since each nonzero outside expectation of weight w has magnitude 2^(-w/2), and each inside factor has modulus at most one. To attain 1/√2, the distinguished term must have outside weight zero or one. If its outside weight is one, it is Y or Z, and its inside factor has expectation exactly ±1 by the margin δ: an inside factor of modulus ≤1−δ and a tail at most δ/16 cannot attain 1/√2. Thus choose a maximizing-coset representative supported in J alone, or in a member of S0 on J times a single Y or Z on B, allowing an overall sign.

Project the labels of these 2(m−e) representatives to B. They are independent before the projection because their quotient labels are independent. The projected span therefore has dimension at least 2(m−e)−2j=2(|B|−e). Each nonzero projected label is a single Y or Z. Thus at most 2e individual single-site directions are missing, and at most 2e sites fail to have both directions represented. If h∈H commutes with all S0, it must act trivially at every B site with both directions: h commutes with all the chosen representatives and already commutes with their J factor. Hence such h has outside weight at most 2e, and by construction belongs to H0. Conversely H0 stabilizes φ_J and commutes with S0. The centralizer of S0 inside H is exactly H0.

Use the commutation pairing to choose h_1,...,h_r∈H spanning a complement to H0, and dual signed g_1,...,g_r∈S0 with [h_i,g_j]=δ_ij over F₂. The map from H/H0 to the dual of S0 is injective by the centralizer result, so this dual choice is possible. The h_i commute, and so do the g_i. On a +1 eigenstate of g_i, (I+h_i g_i)/√2 implements the normalized + projection of h_i; the two components are orthogonal. The different turns commute and preserve the other g_j. They consequently implement all remaining projections, including the correct chosen signs, with r≤e. Nothing is postulated about implementing them by single-site gates.

### Why the core can be decoded by a Clifford on J alone

After reversing those turns, the previous pure state φ_J⊗μ_B must have e independent stabilizers, so S0 has rank e. Decode S0 on J by a Clifford to e fixed bits and a state on j−e local logical sites. The magnitude of any nonstabilizer logical expectation is at most 1/√2, by the Clifford-invariant full-product hypothesis. The global maximizing cosets away from J are exactly the paired Y,Z labels on the unchanged B sites: a nontrivial factor on both logical parts has magnitude at most 1/2. Removing these pairs leaves 2(j−e) maximizing cosets on J, with disjoint-edge anticommutation graph. They give a symplectic basis for the local logical space. A further Clifford on J sends their generators to coordinate Y,Z pairs. Each single-qubit reduced state then has two components of magnitude 1/√2, so is pure and of the required magic type. A pure marginal is a product factor; applying this to all local logical qubits proves the exact local decoding. The full decoder is as claimed.

## Consequence for the exact joint check tensor

Let U act on a fixed n-qubit data register with a full independent length-2n Pauli word as in [FactorProductMagicWidth.md](FactorProductMagicWidth.md). Take any equivalent exact representation on the same register by m=2n+e Pauli rotations with odd π/8 angles, and endpoint Cliffords. As in [FactorRedundantMagicChecks.md](FactorRedundantMagicChecks.md), the coefficient Pauli map is surjective, its kernel yields the unbiased rank-e word check group H, and a word-space Clifford E maps its code subspace to the physical Choi register times a fixed e-qubit stabilizer state. Under E, ψ maps to the actual normalized Choi vector times those fixed qubits. Consequently H satisfies the full-product hypothesis above.

Let K be the *combined* coefficient-space projector onto both the word relation eigenspace and a specified physical right-boundary stabilizer input. These two checks commute because the latter is physically on the Choi register and the former on the e extra coordinates. For the decoder C just constructed,

    C† K C = |0^e><0^e| ⊗ Π_canon

with the fixed bits placed on sites in J, and with Π_canon locally Clifford-equivalent and site-permutation-equivalent to the check projector from the independent word. To see this, E C maps the fixed-spectator code to the fixed-spectator Choi subspace, and its induced Clifford on the logical qubits takes a literal one-qubit product of magic states to the same Choi state. The whole product-frame rigidity of the earlier note applies to that induced Clifford, independently of its global synthesis.

For a cut of the m coefficient sites, a unitary on J has operator Schmidt rank at most 4^min(|J∩A|,|J∩A^c|) ≤ 2^j. Each Pauli quarter turn has operator Schmidt rank at most two. Operator Schmidt rank is submultiplicative under operator products, by multiplying the Kronecker decompositions. Therefore conjugating any tensor by C changes its log Schmidt rank by at most 2j+2e, and preserves its Frobenius norm. This argument applies equally to any proposed approximation on the same sites, with no assumption that the approximation is a stabilizer tensor.

For the explicit expander circuit from the earlier note, a subcubic tree with O(log n)-size leaves has a cut whose canonical check log rank λ is Ω(n), using the inherited core weights on the magic sites and zero weight on the e fixed spectators. The exact combined tensor K has log rank at least λ−2j−2e there. In particular, if (e+1)5^e=o(n), including any e≤(1−η) log_5 n with fixed η>0, this remains Ω(n). If a proposed approximation has bond dimension D at this cut, its relative squared Frobenius error is at least

    1 − D 2^(2j+2e−λ),

by conjugating to the canonical projector with flat singular spectrum. It tends to one for polynomial D in the stated e range. The true normalized output gap and the physical right selection probability 2^-n after relation normalization were unchanged; the combined success in the original word product is exactly 2^(-(n+e)). This rules out a logarithmically small redundancy budget as a universal remedy for the full-check small-leaf word compiler; it does not say that this particular circuit is hard to decide, that arbitrary polynomial redundancy is impossible, or that a simulator must approximate the full projector in this norm.

## Comparison

The turn (I+h g)/√2 for a measurement anticommuting with an available stabilizer is standard; see [Beverland et al.](https://arxiv.org/abs/1904.01124), and its one-/two-site application in [FactorMagicProjectionFusion.md](FactorMagicProjectionFusion.md). The new step is finding a uniformly bounded core so that the relative tail bound and the discrete local separation force *all* remaining checks to be of this type. The conclusion depends on the **exact** full logical magic product of the target and the unbiased word map. It has not been extended to approximate unitary synthesis or general quantum decision compilers.

Exact finite verification: run `python3 verify_factor_small_magic_kernel.py` here in normal mode (it reuses the two preceding exact checkers). It checks 1,280 exact signed Pauli moment identities for long-support residual checks and 400 stabilizer cut-rank comparisons, plus all moments of independent small test cases, including ten complete product signatures. The long-support tests exceed the actual core stopping threshold and exercise the coherent turns, not merely the finite support placed inside the core.
