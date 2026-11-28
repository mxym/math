# Affine entry slicing of Clifford kernels and a two-layer simulation regime

There is a useful simulation parameter for two diagonal magic layers that is measured on a **Heisenberg matrix kernel**, not on the number of gates or path branches. Fix prime p and a finite algebraic alphabet of constant-width input blocks as in the [Clifford Hellinger estimator](./FactorPauliHellingerScreen.md). For clarity the main example is binary: in
```
C₂ D₂ C₁ D₁ C₀,
```
the C_i are arbitrary Cliffords, and (D_i|x⟩=(-1)^{f_i(x)}|x⟩) for supplied Boolean cubic-or-lower polynomials. Let Q be a specified measured Pauli. Compile the Clifford
```
V = C₁† D₂† (C₂† Q C₂) D₂ C₁.
```
Let A be the affine computational **entry support** of V, whose coordinates are the input/output pair (x,y). If one is given O(log n) affine tests on A such that the phase (f₁(x)+f₁(y)) restricts to degree at most two on each test fiber, the expectation of Q can be estimated to additive ε by a deterministic polynomial-bit algorithm. The input may be a product of any number of the fixed mixed or pure blocks. The condition is verifiable; no general algorithm for finding a minimum such set of tests is asserted. There is also an automatically recognizable case with logarithmic **displacement rank**, even for a very long supplied Clifford circuit. This is not a simulator for all two-layer circuits.

## 1. A norm-controlled affine mask

For any fixed prime p, let K be a contraction from n input qupits to n output qupits. Given k affine forms in its joint computational indices, let (K_t) be the matrix obtained by keeping precisely entries with test value (t∈F_p^k) and zeroing the rest. These are entry masks, not a projection measurement with a subsequently divided probability. With L(x,y)=A_x x+A_y y+c, character orthogonality gives
```
K_t = p^(−k) Σ_(u∈F_p^k) ω^(u·(c−t))
                 Z_out^(A_yᵀ u) K Z_in^(A_xᵀ u).
```
Each diagonal factor is unitary, so ||K_t||≤1. There is no norm increase even if the input and output indices appear together in the tests. Also K=Σ_t K_t, so summing the norms costs at most p^k.

Suppose K has constant entry magnitude on its affine support, and on each supplied test fiber its phase, after removing a known common scalar, is a stabilizer phase on an explicitly described affine space. In odd prime dimension this is a quadratic polynomial in affine coordinates in the fixed p-th-root convention; in binary it is a mod-four quadratic with even cross coefficients, with a possible fixed scalar phase. Then the vectorized normalized nonzero K_t is an explicit stabilizer state. Its norm and signed tableau are obtained from the uniform support size and the phase. A form initially specified only on the affine support extends to the full joint index space, so the mask proof still applies.

## 2. Evaluating a normalized stabilizer kernel

For a matrix M whose normalized vectorization is a stabilizer state, the bipartite stabilizer Schmidt normal form gives
```
M = γ L_out (I_e ⊗ |0…0⟩⟨0…0|) L_in†
```
with Clifford unitaries on each side, e Bell pairs and n−e projected wires, and (|γ|=||M||=|M|_F p^{-e/2}). This is the constructive [stabilizer entanglement normal form](https://arxiv.org/abs/quant-ph/0406168); it uses local symplectic elimination on the two parties. The common phase γ is fixed by matching one nonzero entry of M, using a phase-aware stabilizer endpoint amplitude as in [the Clifford amplitude note](./FactorPhaseAwareCliffordAmplitudes.md). The normalized stabilizer amplitude at the chosen support word has a known nonzero magnitude p^(−O(n)); compare phases after separating the supplied common entry scale of M. In the two-layer application that scale is itself a known power of p. Only O(n) extra precision bits are needed for the normalized phase comparison, with no division by an unknown almost-zero entry.

The middle projection is a **Clifford matrix element** with extra standard computational input/target factors: initialize one fresh zero per projected wire, add the corresponding data value into it, and take the zero bra on the added output. This implements the projector on the original data in the matrix element, without changing the amplitude by a postselection normalization. Thus the previous phase-aware Clifford amplitude algorithm applies even to a kernel of deficient rank. For a fiber M=K_t, (|γ|≤1) by Section 1. Estimate every piece to additive ε/p^k (and its scalar to comparable precision); summing yields ε. If k=O(log n) and each fiber phase description is efficiently supplied or computed, this is deterministic polynomial bit time on the same finite input-block alphabets. For mixed states use the local purification and ignore the purifiers by extending K with identity; equivalently evaluate its expectation between the same product of enlarged pure blocks. The affine tests then ignore the new coordinates, and the same stabilizer-kernel and norm statements persist.

## 3. Two diagonal layers and automatic displacement certificates

The last diagonal cubic derivative maps the Heisenberg Weyl to a Clifford: translating the input of a cubic-or-lower polynomial and subtracting reduces the degree to at most two. With the surrounding Clifford conjugations this gives the phase-specified V above. The required expectation is the matrix element of
```
K = C₀† (D₁† V D₁) C₀.
```
For the slicing use the central unitary (D₁† V D₁); move C₀ and C₀† outside the eventual Clifford factors, so its input remains the supplied product blocks. The normalized Choi tableau of V gives A and its stabilizer phase in polynomial time. The modified phase on each entry is the stabilizer phase times ((-1)^{f₁(x)+f₁(y)}). Substitution and reduction of the cubic into binary multilinear coordinates verifies the certificate. Equivalently its top exterior three-form must vanish on the common direction kernel of the tests; the top part is the same for all the parallel fibers. The argument also works over any fixed odd prime with polynomial phases (omega^{f_i(x)}) of degree at most three: reduce the substituted polynomials as functions on F_p before checking degree two, especially if p=3.

An important sufficient condition works for any diagonal layer D₁ with an efficiently phase-compiled backward third-level derivative, not just cubic signs. On the entry support A let Δ be the affine image of
```
δ = y−x.
```
If dim Δ≤O(log n), choose a basis of affine coordinate tests on Δ and pull them back to A. At fixed δ the factor from D₁† V D₁ is its diagonal phase derivative along δ, a phase-specified diagonal Clifford by hypothesis, multiplied into V on the column side. After imposing the affine constraint, this is a stabilizer kernel. The displacement dimension is simply a rank of the supplied tableau support and can be checked without enumerating all nonzero entries.

For another sufficient bound, let S_V be the symplectic map of V and Z the subspace of computational diagonal Weyl labels. Every element z of Z fixed by S_V satisfies (V Z^z V†=omega^{c(z)}Z^z) with known phase character. At nonzero entries this forces (z·(y−x)=−c(z)). Consequently
```
dim Δ ≤ rank((S_V−I)|_Z) ≤ rank(S_V−I).
```
This criterion is distinct from a count of Hadamard gates in the supplied description. It also differs from the per-column branch rank: monomial Cliffords can have zero branch rank but large displacement space. The general certificate above does not impose either small branch rank or small displacement rank; for example, if the cubic monomials of f₁ all meet a set of k variables, fixing their input and output copies uses at most 2k tests for any V. In the binary cubic model, rank(S_V−I) is the polar rank of the quadratic derivative of (f₂) along the translation of (C₂† Q C₂): for a diagonal quadratic the symplectic shear is its polar matrix, and Weyl multiplication and Clifford conjugation preserve the relevant rank. Therefore logarithmic derivative polar rank at the second layer is an automatic case, with no smallness restriction on the first cubic. All conclusions concern a specified Pauli or a logarithmic family of commuting checks for which the promise applies to each Fourier product, not arbitrary full-output sampling.

## 4. The slice condition is not automatic

There are two-layer examples where this particular slicing scheme needs linearly many tests, even with a monomial backward Clifford V. Take 2g disjoint data triples in paired registers A and B, and one additional Weyl probe wire r. Put f₁ equal to the sum of the g triple monomials on A. In the second layer use CCZs with the shared control r and each paired A_i,B_i wire. In the Heisenberg X_r readout they give (X_rprod_i CZ_{A_i,B_i}). Conjugate by a separate two-qubit Clifford on each pair taking |11⟩ to the singlet in the appropriate direction, so the CZ reflection becomes SWAP exactly. Then the backward Clifford V toggles r and swaps paired data wires. On its affine entry support the residual cubic is precisely the sum of 2g independent triple monomials.

If a binary direction subspace U on the data annihilates the exterior form of a sum of N disjoint triple monomials, and U has codimension k, then k≥3N/7. Indeed for any a∈U the two-form contraction has rank twice the number of nonzero triple projections of a. Its restriction to U vanishes, so its rank is at most 2k (an alternating form with an isotropic codimension-k subspace has rank at most 2k). Every a therefore occupies at most k triples. For a uniformly random a∈U, each block with nonzero projected subspace is occupied with probability at least one half. There are at most 2k such blocks, giving dim U≤6k. Since dim U=3N−k, the asserted lower bound follows. Projecting off the unused r coordinate cannot increase the required data codimension. This certifies a linear-size obstruction to the proposed affine slicing certificate; it is not a hardness claim for these circuits or for all two-layer additive simulation.

The phase-compiler comparison is still [Zhang–Zhang's shallow magic depth work](https://arxiv.org/abs/2409.13809). The entry-slice restriction and normalization here are different from [the output-fiber path pairing](./FactorOutputFibreBQPSimulation.md), which is an exact path regime on basis inputs. The distinctive ingredients here are the unit-norm character average on a joint entry mask and the phase-aware evaluation of deficient-rank stabilizer kernels on arbitrary fixed finite input-block alphabets. Neither turns the general P versus BQP problem into a resolved criterion.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_affine_kernel_slicing.py
```
The finite tests replay exact matrix contractions, stabilizer singular-value scales, and small affine slice and exterior obstruction instances. The uniform argument uses the norm bound and the cited phase-aware estimator, not numerical matrix conditioning.
