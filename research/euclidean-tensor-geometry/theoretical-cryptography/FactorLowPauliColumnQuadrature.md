# Nontruncating deterministic integration of a low-Pauli-norm physical readout

This is a positive restricted simulation result for the [critical Pauli norm](FactorCriticalPauliL1.md). It uses a promised numerical norm bound at **one real cut** and makes no query for a Pauli coefficient. It handles exponentially supported readouts, including a dense packet of individually tiny coefficients deciding the true output. It does **not** claim that the polynomial-norm promise alone suffices.

## 1. Statement and gate-list application

Use normalized Pauli coefficients \(O=\sum_P c_P P\) in the usual Hermitian Pauli basis, and let \(L\ge1\) be a supplied bound on \(\sum_P |c_P|\) for the true suffix observable \(O=D^\dagger Z_{\rm out}D\). If the prepared input \(\psi\) at this cut is a pure stabilizer state, its physical bias \(\langle\psi|O|\psi\rangle\) can be estimated to additive \(\epsilon\) by a deterministic calculation at \(O((1+nL/\epsilon)^2)\) ordinary computational basis inputs to the suffix **sandwich**. At a sample \(x\) the calculation needs the computational column \(O|x\rangle\), not a Pauli expansion. In particular this gives a uniform, oracle-free deterministic polynomial-time algorithm for explicit gate lists of the form
\[
                           D C=C_{\rm out} W C ,
\]
on the all-zero input, where \(C,C_{\rm out}\) are ordinary Clifford circuits and \(W\) contains arbitrary explicitly listed bounded-local basis-monomial gates, interspersed with \(h\) other bounded-local gates. A basis-monomial gate sends each basis vector to a basis vector times a unit phase; Toffoli and arbitrary local diagonal gates qualify. Neither the Boolean degree of the composed permutation or phase, nor the number of its non-Clifford gates, is bounded. A direct implementation evaluates each sampled column in \(2^{O(h)}\operatorname{poly}(N,\log(1/\epsilon))\) bit time at fixed gate locality (for input size \(N\)). Thus \(h=O(\log N)\) and known \(L=\operatorname{poly}(N)\) suffice for the usual bounded-error decision gap. This is a concrete sufficient way to evaluate the columns, not an oracle assumption in the gate-list result.

More generally, suppose the input at the cut is supplied as
\[
       |\psi\rangle=\sum_{i=1}^{s}\alpha_i|\eta_i\rangle,\qquad
       \sum_i|\alpha_i|\le B
\]
in explicit affine stabilizer form, or by a directly chosen Clifford prefix when \(s=B=1\). The same conclusion holds with \(s^2\operatorname{poly}(n,L,B,1/\epsilon)\) sampled columns. The weighted sum generalization uses an explicit degree-two quadrature, proved below. The computational complexity of finding such a stabilizer sum is not included: it is supplied in that extension only.

The bound is an accuracy guarantee on the stated promise; the algorithm does not certify an arbitrary claimed \(L\). Without the promise, even \(h=0\) includes ordinary bounded-error randomized computation: start with Hadamards on the random bits, compute a classical randomized predicate reversibly with clean ancillas, and measure its output bit. Thus the norm promise matters for the deterministic algorithm under this gate-list parameter, even with no internally spreading gates. No preservation of the norm by reversible compilation of arbitrary randomized programs is asserted.

## 2. One stabilizer input: turn each Pauli into one character

Write the explicitly prepared normalized stabilizer input as
\[
 |\psi\rangle=2^{-k/2}\sum_{u\in\mathbb F_2^k}\zeta(u)|x(u)\rangle,\qquad
 x(u)=x_0+A u,\quad
 \zeta(u)=i^{q(u)} .
\]
Here \(A\) has full column rank, and the phase exponent has linear terms modulo four and twice a quadratic Boolean form. This is the ordinary affine stabilizer representation: the computational basis support is given by the diagonal stabilizer equations, and the remaining independent X translations act transitively on it; applying chosen signed translation generators in order gives the indicated phase. These bases, signs, affine membership and parameter recovery use binary elimination on the stabilizer tableau. Any common phase cancels.

For an operator \(R\), define the anchored column response
\[
      F_R(u)=\zeta(u)
             \sum_{v\in\mathbb F_2^k}
                 \overline{\zeta(v)}\,\langle x(v)|R|x(u)\rangle.
      \tag{1}
\]
It is linear in \(R\); the uniform mean is exactly \(\langle\psi|R|\psi\rangle\), with **no exponentially large normalization** when the column is evaluated. For a Pauli \(P=i^a X^bZ^d\), the column has only the row \(x(u)+b\) with its usual Pauli sign. If \(b\) is not in the image of \(A\) then \(F_P\equiv0\). Otherwise \(b=A w\) for a unique \(w\), and the phase quotient \(\zeta(u)\overline{\zeta(u+w)}\) is a constant fourth root of unity times a binary character. Indeed the derivative of twice the quadratic is twice an affine form, and a linear term modulo four changes by \(a(2u_j-1)\) on a toggled bit. The Pauli's own \(Z\) phase is also a character. Thus \(F_P\) is zero or a unit constant times a **single** character. In particular
\[
                      \sum_{\lambda} |\widehat F_O(\lambda)|\le L .
      \tag{2}
\]
One need not compute the Fourier transform or know which characters occur.

Choose a deterministic \(\delta\)-biased multiset \(S_k\) with \(\delta=\epsilon/(2L)\), meaning that every nonconstant binary character has sample mean of absolute value at most \(\delta\). The sample mean of (1) then differs from the physical bias by at most \(L\delta\). To construct the sample space self-containedly, take a binary finite field of order \(Q\ge1+k/\delta\), rounded up to a power of two, and enumerate all pairs \(a,b\) in the field. The sample bits are \(\operatorname{Tr}_{\mathbb F_Q/\mathbb F_2}(a b^j)\), \(0\le j<k\). The mean for a nonzero mask is the fraction of roots of the associated nonzero polynomial in \(b\), since averaging the trace character in \(a\) is zero otherwise. Its degree is at most \(k-1\). This uses \(Q^2\) samples, counted with multiplicity. A field polynomial can be found by enumerating monic polynomials of the given degree and testing irreducibility, even by trial division, at cost polynomial in \(Q\). The dimension-zero case has just its one point.

To evaluate each sample from the original gates, first compute \(P=C_{\rm out}^\dagger Z_{\rm out} C_{\rm out}\) by Clifford conjugation. Evolve \(|x(u)\rangle\) through the listed \(W\), then \(P\), then \(W^\dagger\). For gates of locality at most \(b_0\), this explores at most \(2^{2b_0 h}\) paths: monomial gates and \(P\) have one output per written basis state, all other columns have at most \(2^{b_0}\). Only rows in the affine support in (1) are included; their phase and parameter are found by elimination. Gates require no input-specific prefabricated state or coefficient. For a fixed exact Clifford+T/Toffoli alphabet the intermediate field \(\mathbb Q(i,\sqrt2)\) has polynomial bit lengths. For polynomial-time computable bounded-local gate entries and a given monomial pattern, evaluate each phase and path factor to \(O(h+\log(N/\epsilon))\) bits with a sufficiently large locality-dependent constant. This suffices by telescoping the bounded-magnitude path products and summing over the written path bound. The first half of the error budget is for quadrature and the second for numeric evaluation. Returning the real part and using \(p_{\rm acc}=(1-\langle O\rangle)/2\) gives the actual physical probability.

For example a monomial suffix with a multi-controlled phase on \(t\) followed by \(H_t\) gives
\[
        O=X_t(I-2|0^m\rangle\langle0^m|).
\]
The phase can be realized by conjugating an exact multi-controlled NOT by \(H_t\), as in the [earlier example](FactorCriticalPauliL1.md). The single-cut \(L\) is less than \(3\), and a stabilizer input with the controls zero and target plus has bias \(-1\); the control projector contributes through exponentially many Pauli terms even though a sampled basis column takes only a basis permutation and phase. This serves only to illustrate what is not being truncated; it is not a universal compilation.

## 3. Different stabilizer supports: explicit quadratic quadrature

For \(\langle\eta_i|O|\eta_j\rangle\) choose the **ket** support dimension \(k_j\le k_i\), using Hermiticity and complex conjugation if necessary. Sample its coordinate \(u\) and use the corresponding column response as in (1), allowing rows from the bra support and multiplying by \(2^{(k_j-k_i)/2}\le1\). This gives the correct uniform mean by multiplying the two state normalizations. For each Pauli there is at most one candidate row \(x_j(u)+b\). It belongs to the bra support on an affine solution set in \(u\); the bra parameter on that set is affine in \(u\), and the linear inverse on the support can be extended outside that set. The product of the two stabilizer phases and the Pauli sign is now a fourth-root phase with linear terms modulo four and twice a quadratic after substitution. Writing its parity as a Boolean affine function \(\ell\) factors the phase as \(i^\ell(-1)^q\) times a constant, with Boolean degree of \(q\) at most two. This follows either by expansion of parity mod four or by the identity \(\sum_b u_b\bmod4=(\bigoplus_b u_b)+2\sum_{b<c}u_bu_c\bmod4\); the same holds for affine Boolean inputs. Since \(i^\ell=(1+i)/2+(1-i)(-1)^\ell/2\), its sum of absolute weights is \(\sqrt2\). The affine support indicator is an average of signed linear characters with total absolute weight one. Thus each Pauli's response is a weighted sum of quadratic signs with total absolute weight at most \(\sqrt2\), with no need to enumerate either the signs or the guard characters.

A deterministic multiset fooling all binary quadratic signs to additive \(4\eta\), \(0<\eta\le1/4\), comes from summing **two independent** points of an \(\eta^2\)-biased multiset of the preceding form (enumerate both seeds). Here is a proof. Write \(f(u)=(-1)^{q(u)}\), \(r\) for the rank of the polar bilinear form \(H\) of \(q\), and \(\mu\) for the small-bias distribution. Character orthogonality applied to
\[
       f(x) f(x+z)=(-1)^{q(z)+q(0)+H(x,z)}
\]
gives \(\widehat f\) supported on an affine dual coset of size \(2^r\), with magnitudes \(2^{-r/2}\) there. For \(2^{-r/2}\ge\eta\), the expectation difference under \(\mu*\mu\) is bounded by \(\eta^4 2^{r/2}\le\eta^3\). Otherwise take independent \(X,X',Y\sim\mu\). Cauchy–Schwarz in \(Y\), followed by the same derivative identity, bounds
\[
 |\mathbb E f(X+Y)|^2
 \le \Pr(X+X'\in\ker H)+\eta^2
 \le 2^{-r}+\eta^4+\eta^2 .
\]
The last step averages characters of \((\ker H)^\perp\) against \(\mu*\mu\). The absolute uniform mean is at most \(2^{-r/2}<\eta\), so the error is less than \(4\eta\) as claimed. The construction uses polynomial time and a polynomial number of samples in \(k,1/\eta\). Apply it to the explicit column response with \(\eta=\min\{1/4,\epsilon/(16 L B^2)\}\), and reserve at most \(\epsilon/(2B^2)\) numerical error for each overlap. The total quadrature error is at most \(4\sqrt2\, \eta LB^2\); linear combination by \(\overline{\alpha_i}\alpha_j\) proves the stated gate-list bound with slack. Polynomial-bit rounded \(\alpha_i\), if needed, can use the remaining slack; true matrix elements between normalized states are bounded by one.

## 4. What remains for the usual P versus BQP question

This technique replaces the exponential Pauli sum by controlled **one-column evaluations** from the actual gates. The Pauli-norm bound controls their quadrature, not their cost. On a general explicit word the selected columns of \(W^\dagger P W\) can take exponentially many paths; the all-suffix polynomial norm promise has not been shown to furnish an efficient way to evaluate them. When the input affine dimension is zero, the sole column response is already the original scalar, so the lemma by itself makes no progress on that missing evaluation. A general result would need either a deterministic polynomial-time way to calculate the selected column responses even when straightforward conjugation is dense, or a uniform bounded-error transformation of an arbitrary standard circuit to the specified readable-column form **and** a polynomial bound on the true norm at the relevant cut. Neither follows from the theorem or from a modular communication obstruction. This is an explicit nontruncation algorithm for a particular structural promise, not an algorithm for all promised polynomial-\(L\) circuits and not a complexity-class separation.

The companion script independently checks the single-character identity, numerical quadrature against direct amplitudes on a local gate word, and the degree-two quadrature bound. It is a bounded exact-arithmetic regression, not the proof or a complexity benchmark.
