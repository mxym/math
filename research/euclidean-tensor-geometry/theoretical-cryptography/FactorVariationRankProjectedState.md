# Variation-only rank controls projected commuting-layer states

A strengthening of [bounded-rank readout pencils](FactorBoundedRankReadoutPencil.md). The constant portion of a pencil may have arbitrarily high rank, and the readout spectrum may be exponentially dense: only the **variation** of the pencil needs low rank. Moreover, a slightly more uniform variation condition controls the entire projected input state by an exact, explicitly recoverable stabilizer expansion. Thus one can retain a decision gap without requiring that the individual characters be sparse at all.

## 1. Exact scalar aggregation with only small direction rank

In the setting and notation of the preceding note, let \(K(b)\) be the symmetric intrinsic pencil after any affine compatibility restriction. Use any chosen compatible anchor \(b_*\), and write \(K'(u)\) for the linear direction matrix \(K(b_*+u)-K(b_*)\). Put
\[
 k_{\rm var}=\max_u\operatorname{rank}K'(u).
\]
There is a deterministic exact algorithm taking \(2^{O(k_{\rm var}^2)}\operatorname{poly}(N)\) bit time to compute \(\sum_b g(b)\), or any signed sum weighted by a specified binary character, and exact squared masses on any specified affine set of indices. **No bound on \(K(b_*)\), \(d\), or the number of nonzero coefficients is required.** If the checks are unbiased then the signed sum equals the appropriate normalized conditional expectation. More generally one must use the actual conditional normalization, for which the state construction in Section 2 is one approach. Prefix mass may be used to find coefficients, with time additionally proportional to the number actually output; the dense case does not promise a short enumerated output.

Build the shared isotropic subspace \(W\) by the greedy pivot argument in the preceding note, but using only the linear space of matrices \(K'(u)\). With \(c=\operatorname{codim}W\), that argument now gives \(c\le k_{\rm var}^2\), since at most \(k_{\rm var}\) selected matrices each cost codimension at most \(k_{\rm var}\). The actual \(W\) and \(c\) are uniformly found by elimination. It need not be isotropic for the high-rank constant part.

Partition the \(y\) variable into cosets \(y_0+W\) and the \(b\) variable into affine charts so that changes \(\delta z(u)\) within a chart lie in \(W\). There are at most \(2^c\) possibilities for each. On a fixed pair of charts with anchor \(b_0,y_0\), the exact phase modulo eight is
\[
 F(b,y_0+w)=F(b,y_0)+
     \big(F(b_0,y_0+w)-F(b_0,y_0)\big)
       +4\lambda_{y_0}(b)(w).
 \tag{1}
\]
Unlike in the preceding note, the middle term may be a high-rank quadratic phase. It is a single **fixed Clifford quadratic** on \(w\). The last term is affine linear in the \(b\) coordinates and linear in \(w\), and the first is Clifford quadratic in \(b\) up to a constant. Thus the entire joint phase is Clifford quadratic.

Here is the check that the variation conditions alone suffice. The last part of (1) is the difference of the two changes in \(y\) measured at \(b,b_0\). Its parity after division by two is the diagonal term \(w^TK'(b-b_0)w\), and its further two-direction polar in \(w,w'\) is \(4w^TK'(b-b_0)w'\); both vanish as required on \(W^2\). Thus it is \(4\) times a linear functional of \(w\). For a fixed \(w\), its second finite difference in directions \(u,v\) of the \(b\)-chart is
\[
 \sum_j(t_j\bmod2)(a_j\cdot w)
      (a_j\cdot\delta z(u))(a_j\cdot\delta z(v))
       =w^T K'(u)\delta z(v)=0.
\]
The first equality uses the modulo-four second difference of an integer-lifted XOR bit before the division as in the original pencil proof. For \(F(b,y_0)\), the possible non-Clifford linear, quadratic and cubic coefficients are, modulo their parity tests, \(K'(u)\) evaluated on two chart-shift directions, with repetitions for the lower degrees. Those vanish on \(W^2\) as well. None of these arguments invokes \(K(b_*)|_{W^2}\). The signed Pauli phase and any supplied initial stabilizer phase add only Clifford terms. The same verification works for affine support and Clifford initial phases as detailed in the preceding note.

On each chart pair sum a single known Clifford quadratic phase over its **joint** binary variables, rather than enumerate its \(b\)'s or solve for a surviving support separately. There are at most \(2^{2c}\) chart pairs. For squared prefix mass (or any affine restriction in place of a prefix), use two \(y\)-cosets and the **same** \(b\) variables; the difference of the two joint Clifford phases is still Clifford. Sum over three chart choices and the common affine restriction in \(b\). Standard exact quadratic elimination gives both results, with fixed-field coefficients of polynomial bit length. The only exponential factor is \(2^{O(c)}\), not any measure of the constant part of the pencil or the support count.

## 2. Explicit stabilizer expansion of the full projected state

This variant uses a rank condition on the check directions in the full orbit of input support, which can be stronger than the readout-specific bound above. Let \(|s\rangle\) be a supplied stabilizer state, \(V\) any commuting Pauli layer with angles in \((\pi/8)\mathbb Z\), and \(\Pi_H\) the projector for one specified syndrome of an arbitrary commuting Pauli check group \(H\). Simultaneously diagonalize the layer by a tracked Clifford to the X convention. In that X basis the support of \(s\) is one affine space \(y_*+L\). Let \(z_H(b)\) be the X-basis translation mask (the ordinary Z mask in our conventions) of \(h(b)\). Work on the affine orbit
\[
 y_*+L+\operatorname{im}z_H.
\]
This contains every basis vector ever involved before or after any \(h(b)\). Change binary coordinates to this orbit as usual. Form the *linear* check pencil
\[
 K_H(b)=\sum_j(t_j\bmod2)(a_j\cdot z_H(b))\,a_j a_j^T
\]
on that coordinate space, with the effective axis masks. If its maximum rank is \(k\), then
\[
 |\widetilde\psi\rangle=V^\dagger\Pi_H V|s\rangle
\]
has an explicitly computable exact expansion into at most \(2^{2k^2}\) signed stabilizer rays, in \(2^{O(k^2)}\operatorname{poly}(N)\) bit time. Some chart vectors can be zero. This does not assume that the syndrome is unbiased or has any inverse-polynomial probability.

Use \(W\) constructed for \(K_H\); it has codimension \(c\le k^2\). For a \(b\)-chart and a \(y\)-coset intersected with the initial support, the contribution to \(\widetilde\psi\) is an exact affine quadratic phase vector with the label map
\[
       (b,y)\longmapsto y+z_H(b).
\]
Indeed \(V^\dagger h(b)V\) contributes the same phase \(F(b,y)\) in (1) with \(O=I\). The input amplitude contributes its own Clifford quadratic phase on its affine support, and the chosen syndrome contributes a binary character in \(b\). The joint phase (1) is still Clifford. A flat Clifford quadratic sum on affine variables, pushed through an affine binary label map, is either zero or a scalar times a stabilizer state: first use a reversible CNOT coordinate change separating the image and kernel and then contract the kernel in the all-plus basis. This is ordinary Clifford preparation and Pauli postselection, with its scalar computed exactly by the stabilizer tableau including phase. Converting from the normalized flat chart to the original sums multiplies only by known powers of \(\sqrt2\). All output labels lie in the stated orbit; the data coordinate convention may be undone by another tracked Clifford. There are at most \(2^{2c}\) contributing charts, so this gives the claimed expansion and construction time.

Now compute \(p=\|\widetilde\psi\|^2\) from exact stabilizer cross overlaps. If zero, that syndrome cannot be selected. Otherwise the normalized output Pauli expectation is
\[
 p^{-1}\langle\widetilde\psi|\,V^\dagger O V\,|\widetilde\psi\rangle .
\]
Since the rotations commute and are \(\pi/8\)-multiples, \(V^\dagger O V\) is one tracked Clifford (the anticommuting axes supply their doubled-angle factors). Thus every cross overlap is a polynomial-time signed stabilizer calculation with no bound on the rank of the output operator's own derivative. Ratios can be computed or compared exactly in a fixed algebraic field, including when \(p\) is exponentially small. This gives all individual Pauli readouts of the same projected state using the same representation. No reduction of a nonzero conditional scale to an unconditional sampled gap is assumed.

## 3. Dense spectrum with zero variation rank

Use physical qubits \(t,y_1,\ldots,y_{2r}\) and \(2r\) tag spectators. Prepare the data state whose X-basis phase is \((-1)^{t\sum_{i=1}^r y_i y_{r+i}}\), starting from computational zero, leaving the tags in computational zero. It is a commuting layer of odd \(\pi/8\) rotations: express each cubic using
\[
 4abc=a+b+c-(a\mathbin{\oplus}b)-(a\mathbin{\oplus}c)
       -(b\mathbin{\oplus}c)+(a\mathbin{\oplus}b\mathbin{\oplus}c)
     \pmod8,
\]
and represent each parity by the appropriate signed X-axis rotation up to an irrelevant common phase. Let \(H\) be generated by \(X_{y_j}Z_{\mathrm{tag},j}\) for \(1\le j\le2r\), and \(O=Z_t\). These checks are unbiased (the tags have fixed \(Z=+1\) eigenvalue and the \(y\) amplitudes are flat). Every check Z shift is on spectators untouched by the layer, so the direction pencil vanishes. However the readout has constant part of rank \(2r\): it flips \(t\), taking the derivative \(\sum_i y_i y_{r+i}\). For syndrome \(u\), its expectation is exactly
\[
 (-1)^{\sum_{i=1}^r u_i u_{r+i}} .
\]
This is a bent Boolean sign function, with all \(2^{2r}\) Walsh coefficients nonzero of magnitude \(2^{-r}\) (factor the two-bit Fourier sums). The all-positive gap is one. Despite the dense spectrum, the exact signed sum and state representation have only a constant number of charts. This easy example separates variation rank from absolute rank and from sparsity; it is not a hard computation.

The Clifford quadratic calculus used here is standard (Dehaene–De Moor, [quant-ph/0304125](https://arxiv.org/abs/quant-ph/0304125)); related stabilizer-rank simulation methods include Bravyi et al., [arXiv:1808.00128](https://arxiv.org/abs/1808.00128). The claimed additions are the variation-only joint-chart calculation and the exact parameterized construction for a projected commuting layer, not a universal small stabilizer expansion. A general BQP source still has no known uniform gap-preserving compiler to low variation rank.

Finite replay: run python3 verify_factor_variation_rank_projected_state.py in normal mode with the earlier pencil and dilation helpers. It exhausts finite phase tables, checks that the pushed nonzero chart vectors have affine support and Clifford quadratic phases, and tests two dense bent spectra in exact cyclotomic arithmetic.
