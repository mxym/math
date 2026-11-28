# Balanced Clifford marginals with mixed factors and fixed prime qudit dimension

This extends the [balanced-magic Choi method](./FactorBalancedMagicChoi.md), rather than being a separate circuit mechanism. Let p be a fixed prime. A supplied p-ary Clifford isometry encodes data into output sites, with arbitrary specified stabilizer ancillas. The data input can be a tensor product of **mixed** one-site density matrices ρ_i, provided
```
max_(nonidentity Weyl W) |Tr(ρ_i W)|² ≤ β < 1/(√p+1)
```
for a fixed β. A queried event consists of arbitrary local positive effects E_i of trace at most one on a specified subset S, and identity elsewhere. Its probability has a uniform deterministic additive ε estimator in poly(n, total input length, 1/ε) bit time for fixed p,β. The local matrices need only be computably specified to polynomial bit precision. Pure or mixed product factors are allowed. A uniformly mixed state on a known stabilizer code can also be an ancillary input: purify it by a stabilizer state and leave the purifying outputs unmeasured.

For p=2 this extends the rank-one input and output queries in the predecessor proof. As a concrete mixed-state example, a π/4 equatorial magic state with 10% local depolarizing mixture (ρ=(9/10)|A⟩⟨A|+I/20) has maximum squared Bloch coordinate 81/200<√2−1, so it passes (although the corresponding pure state does not). For p=3 it covers the Hesse fiducial (|1⟩−|2⟩)/√2: every nonidentity Weyl expectation has squared modulus 1/4, which is below 1/(√3+1). Indeed a nonzero diagonal phase sees (ω^b+ω^{2b})/2=−1/2, while a nonzero shift has exactly one overlap between the two-point support and its translate. More generally any pure Weyl-symmetric fiducial with squared expectation 1/(p+1) passes the condition; we make no existence claim in arbitrary dimension. This theorem is still about specified product events, not relative approximation, general sampling, arbitrary product preparations, or P versus BQP.

## 1. Changes to the purity and tree arguments

Use Weyl labels over F_p with two coordinates per site and base-p entropy. Stabilizer support dimensions, the local symplectic inequality l_A≤2(|A|−k_A), the transversal min–max relation and the consistent minimizing reference sets are unchanged: all are the same rank statements over F_p. If V is the Clifford isometry, the normalized Choi state is (V⊗I) times a tensor product of normalized p-level Bell pairs. Its reference marginal remains maximally mixed. Each supported stabilizer subgroup of size p^k gives a uniform reduced support projection and hence an integer base-p entropy. We use the standard [qudit stabilizer and quadratic-form formalism](https://arxiv.org/abs/quant-ph/0408190).

For completeness, use the notation of the predecessor: for an output subset A, k_A is the dimension of the code stabilizer labels supported on A, l_A is the dimension of the image L_A on data Weyl labels of supported Paulis commuting with the code stabilizer, and m_A is the largest independent transversal (one coordinate per input site) for L_A. The minimum Choi entropy over reference choices is e_A=|A|−k_A−l_A+m_A. By orthogonality of the possibly non-Hermitian Weyl operators, the squared-modulus purity identity has prefactor p^{k_A−|A|}, and every data weight is |Tr(ρ_i W_x)|². A double-pivot site now has weight sum p Tr ρ_i²≤p; single-pivot weights sum to at most 1+(p−1)β, since the zero pivot gives a weight at most one and each of the other p−1 pivot values forces a nonidentity Weyl label. Thus the information-set argument gives
```
Tr ρ_A² ≤ p^(k_A−|A|+l_A−m_A) (1+(p−1)β)^(2m_A−l_A)
        ≤ ((1+(p−1)β)²/p)^e_A.
```
The last inequality uses 2m_A−l_A≤2e_A exactly as before. The positive effect of an A-subquery is a product of trace-at-most-one operators, and its expectation is bounded by ||ρ_A||≤√Tr ρ_A². The whole query on S can only decrease this number: all other local positive effects are contractions. Thus the high-entropy rejection still holds with q=(1+(p−1)β)/√p<1. Build the same binary tree on S, minimize the same Choi entropies and reject a probability as ≤ε/2 if a cut exceeds L=O_{p,β}(log(1/ε)). Otherwise the support dimensions at its nodes are at most p^L, and the residual input bags still have size ≤3L by Araki–Lieb. The stabilizer support bases and tail Schmidt vectors are constructible by fixed-prime Clifford elimination. For p odd, exact stabilizer inner products in the tree can also be evaluated by completing the square in an explicit F_p quadratic Gauss sum, with fixed cyclotomic coefficients and square roots of powers of p.

## 2. Mixed local effects on the retained tree

At its root put T=T(S), Y=S∪T, Z=Y^c, D=p^{e_S}. Use paired orthonormal stabilizer Schmidt bases ξ_u on Y and η_u on Z with uniform coefficients D^(−1/2). This fixes the arbitrary local Schmidt phases by defining η_u=√D(⟨ξ_u|⊗I)|χ⟩. Write
```
G_Y = (⊗_(i∈S) E_i) ⊗ bar ρ_T,
G_Z = I_(S^c) ⊗ bar ρ_(T^c),
A_uv = p^{|T|}⟨ξ_u|G_Y|ξ_v⟩,
B_uv = p^{|T^c|}⟨η_u|G_Z|η_v⟩.
```
The overbar is computational-basis conjugation on the data density factors. The Choi identity gives the desired probability as D^(−1)∑_(u,v) A_uv B_uv. For rank-one local factors A is an outer product, but it need not be rank one now. Evaluate A using the doubled tree: in the ket and bra indices of each tensor insert the local effects for the sites it owns and contract upward, retaining the two parent code indices. Each tree tensor and each of these local contractions has dimension p^{O(L)}. Exact local effect entries or polynomial-precision approximations suffice; the extra p^{|T|} scale costs only O(n) more precision bits for fixed p. A direct sum-of-products bound permits O(n log(D+1)+log(1/ε)) bits even without assuming rounding cancellation.

In either half, the compressed effect after the shown normalization is positive with trace at most D. In fact the code support projection on Y, respectively Z, has reference marginal D I/p^{|T|}, respectively D I/p^{|T^c|}; the other local effects are ≤I. Taking a trace with the supported marginal proves the claim. This yields |A_uv|,|B_uv|≤D and keeps the normalization harmless.

## 3. Weyl eigenbasis tomography replaces two-word polarization

For p>2, a superposition of two distinct computational words need not be a stabilizer state. Instead recover the entire D×D logical operator B by Weyl tomography within the small Schmidt code. Every logical Weyl has a stabilizer eigenbasis on the e_S logical sites (Clifford-diagonalize a nonidentity Weyl, or choose any such basis for the identity). If ℰ_Y,ℰ_Z are the linear maps from logical computational word u to ξ_u,η_u, projecting χ onto the Y bra for ℰ_Y bar v yields ℰ_Z v/√D for any normalized logical v. When v is a stabilizer eigenvector, so is bar v; hence the residual tableau is obtained by standard stabilizer projection on Y. Its global phase is immaterial for this expectation. 
For each logical Weyl W with eigenvalues λ_j in this chosen basis v_j, evaluate b_j=⟨v_j|B|v_j⟩, then use
```
Tr(W†B)=∑_j overline(λ_j)b_j,     B=D^(−1)∑_W Tr(W†B)W.
```
There are D² logical Weyls and D stabilizer basis vectors each, all polynomial in 1/ε for fixed p,β. If every b_j is estimated with additive δ, the induced entrywise error in B is at most D²δ. The formulas preserve all complex phases without requiring a two-word stabilizer superposition.

Each b_j is a scaled expectation of a stabilizer reduction on T^c against product bar ρ. If the reduction is p^(−f)Π, the factor p^{|T^c|−f} is at most D: the reduced state of any normalized support vector is dominated by the corresponding enlarged reduced support projection, whose reference marginal is D I/p^{|T^c|}. Thus a stabilizer-projection expectation need only be estimated to another polynomially smaller precision. Combining entrywise bounds and the D²-term formula for the final probability gives the asserted deterministic polynomial bit complexity.

## 4. Complex local weights do not cause a product norm loss

The sole new issue in the projector estimate is that generalized Weyl expectations are complex, and an arbitrary disk-valued function would not be a convex combination of powers of one fixed p-th root. Here, for odd p, use the standard centered Weyls W(a,b)=ω^{ab/2}X^a Z^b, with the exponent in F_p. They have order dividing p. Thus each complex expectation Tr(ρ W(a,b)) lies in the convex hull of the p-th roots of unity, by its spectral decomposition and positivity of ρ. At every one of the p² local labels choose this convex decomposition independently. The resulting local table is an average of functions of the form ω^{h(a,b)}, with h:F_p²→F_p an arbitrary table and hence a polynomial of degree at most 2(p−1). Pullback through affine Weyl labels preserves this bound. The product-phase contribution from commuting Pauli generators has degree at most two over F_p (centered Weyl multiplication produces a symplectic bilinear exponent). The average for a stabilizer projector is therefore a convex combination of degree-at-most-max(2,2(p−1)) phase expectations over F_p. [Viola's fixed prime-field PRG](https://eccc.weizmann.ac.il/report/2007/132/download/) estimates the uniform average deterministically by enumerating polynomially many seeds; no product of polygon-enlargement factors appears. The binary case uses the real canonical-Pauli argument of the predecessor. All local weight functions are evaluated directly, not by constructing the convex mixtures.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_prime_balanced_choi.py
```
The verifier tracks exact rational coordinates in the qutrit cyclotomic field, checks the Hesse Weyl weights, checks an exact mixed-input qutrit purities/entropy instance and performs full logical Weyl tomography from stabilizer eigenbases.
