# A uniform phase-state obstruction to bounded-degree decoded quantum histories

**Result.** A linear-size uniform family of local quantum circuits has a flat intermediate state with exponentially small overlap against *every* sufficiently low-degree decoded coordinate chart, regardless of the chart's support, scale, or number of validation equations. Hence the polynomial absolute coefficient bound needed by the direct [decoded-history verifier](FactorDecodedQuantumHistory.md) cannot hold for every circuit. This is a representation lower bound, not a lower bound on classical simulation or on \(P\) versus \(BQP\).

## 1. A uniformly prepared, normalized state

Let \(k\geq 3\), \(m\geq 1\), \(N=mk\), and break \(x\in\mathbb F_2^N\) into \(m\) blocks of \(k\) data bits. Define
\[
 f(x)=\sum_{j=1}^m\prod_{\ell=1}^k x_{j,\ell}\pmod2,\qquad
 |v\rangle=2^{-N/2}\sum_x(-1)^{f(x)}|x,0_{\rm anc}\rangle .
\]
This state is prepared using \(N\) Hadamards and, per block, a chain of \(k-1\) Toffolis into clean work bits, \(Z\) on the last bit, and the reverse Toffoli chain. The work bits return to zero. The gate sequence is bit-polynomial uniform and has \(O(N)\) gates; its wires and gate indices are computable by iteration. If the circuit measures a designated data bit in the \(X\) basis (one \(H\) before ordinary \(Z\) readout), the bias is
\[
 \langle v|X_{j,\ell}|v\rangle
 = 1-2\Pr_{x}\bigl[\text{all other }k-1\text{ bits of block }j\text{ are }1\bigr]
 = 1-2^{2-k}\geq\tfrac12.
\]
Thus the example need not be an amplitude estimate at exponentially fine error. It does not imply that this particular bias is hard to compute: the displayed formula already computes it.

## 2. Small correlation against every lower-degree Boolean phase

Write \(g=(-1)^f\) and let \(p_k=\prod_{t=1}^k(1-2^{-t})\). The \(k\)-fold Boolean difference of \(\prod_{\ell=1}^k x_\ell\) in directions \(h_1,\ldots,h_k\) is the determinant of the matrix of directions over \(\mathbb F_2\). Indeed, after expanding the cube sum, a term survives only if it uses each direction, and the monomial has degree exactly \(k\). The surviving terms are the permanent, which equals the determinant in characteristic two. The determinant is \(1\) on a fraction \(p_k\) of all matrices, by sequentially choosing independent rows. Moreover \(p_k>1/4\): the first factor is \(1/2\), and the product of the remaining factors is at least \(1-\sum_{t=2}^k 2^{-t}>1/2\).

With the convention \(\|g\|_{U^k}^{2^k}=\mathbb E_{x,h_1,\ldots,h_k}\prod_{\omega\in\mathbb F_2^k}g(x+\sum_i\omega_i h_i)\) for real signs, disjoint blocks now give
\[
 \|g\|_{U^k}^{2^k}=(1-2p_k)^m.
\]
If \(Q\) is any Boolean polynomial of degree \(<k\), its \(k\)-fold difference vanishes. Hence
\[
 \left|\mathbb E_x g(x)(-1)^{Q(x)}\right|
 \leq \|g(-1)^Q\|_{U^k}
 = \|g\|_{U^k}
 =:u=(1-2p_k)^{m/2^k}\leq 2^{-m/2^k}.
\]
The inequality is the iterated Cauchy–Schwarz bound: after \(j\) derivatives the quantity averaged over the directions and base point is nonnegative for \(j\geq 1\), since the last derivative's average is a squared mean. Squaring and using Cauchy–Schwarz on the already exposed directions yields the next derivative average, starting from the squared original mean. For the classical degree-invariance relation and correlation context see [Green–Tao](https://arxiv.org/abs/0711.3191); the determinant evaluation above is explicit for this instance.

## 3. Decoded supports of any size, with arbitrary phase bits

A decoded chart in the same physical space uses \(q\) free Boolean parameters \(\eta\), encoder \(T\), decoder \(D\), validation equations \(F=0\), and three phase bits \(b_i\) specifying \(\zeta_8^{\sum_{i=0}^2 2^i b_i}\). On the accepted parameters \(D(T(\eta))=\eta\); each supported coordinate has absolute coefficient \(2^{-q/2}\). Assume each map and each phase bit has algebraic degree at most \(d\geq1\). The coefficient at \(x'=(x,0_{\rm anc})\) is obtained from the candidate \(\eta=D(x')\) by testing \(T(D(x'))=x'\) and \(F(D(x'))=0\). The decoder identity already follows on a passing candidate. Each Boolean equation or phase bit after this composition has degree at most \(d^2\) in the physical data coordinates.

A conjunction of Boolean equations \(E(x)=0\) is exactly \(\mathbb E_\theta(-1)^{\theta\cdot E(x)}\); no increase of degree and the sum of absolute character coefficients is one. Each eighth-root bit factor has sign expansion
\[
 \zeta_8^{2^i b_i}=\tfrac12(1+\zeta_8^{2^i})+
                     \tfrac12(1-\zeta_8^{2^i})(-1)^{b_i}.
\]
Its sum of coefficient magnitudes is at most \(\sqrt2\), so the three together cost at most \(2^{3/2}\). Applying Section 2 termwise therefore shows, for \(d^2<k\),
\[
 |\langle v|\phi\rangle|\leq 2^{3/2}u\,2^{(N-q)/2}.
\]
This bound alone would be bad if the chart parameter length is small. Conversely its support has size at most \(2^q\) even if many equations hold, since its encoder is injective on accepted parameters. By absolute coefficients,
\[
 |\langle v|\phi\rangle|\leq 2^{(q-N)/2}.
\]
The smaller of these bounds is at most their geometric mean. The result is uniform in \(q\), also for charts with \(q>N\) in the physical space including work bits:
\[
 \boxed{\displaystyle |\langle v|\phi\rangle|
    \leq 2^{3/4}(1-2p_k)^{m/2^{k+1}}
    \leq 2^{3/4}2^{-m/2^{k+1}}.}
\]
The proof does not require chart maps to be sparse; only their degrees matter. It also does not require the chart phase to be real.

## 4. Consequence for the adjacent-history verifier

If a linear combination \(\psi=\sum_s c_s\phi_s\) satisfies \(\|v-\psi\|\leq\eta<1\), then \(|\langle v|\psi\rangle|\geq1-\eta\), so
\[
 \sum_s|c_s|\ \geq\ (1-\eta)2^{-3/4}2^{m/2^{k+1}} .
\]
An arbitrary global phase makes no difference. For any fixed \(d\), choose a fixed \(k>\max(2,d^2)\); the lower bound is exponential in \(N\) for fixed \(\eta<1\). One can instead let \(k=\lfloor\tfrac12\log_2 m\rfloor\) for sufficiently large \(m\), allowing \(d^2<k\) with \(d\) on the order of \(\sqrt{\log N}\). The exponent then remains \(\Omega(\sqrt{N/\log N})\). The lower bound is on the total absolute coefficient weight, not on the number of terms if their coefficients can be arbitrarily large.

A successful low-error history of the actual gate-by-gate circuit would need to approximate the cut immediately after the work bits are cleared: the verifier's accumulated adjacent errors and initial error bound the norm distance at that cut. Thus this is an obstruction to extending its particular flat decoded charts by polynomial-weight linear combinations. It is not an obstruction to chart descriptions with higher-degree evaluation and another verifier, arbitrary Hadamard re-encoding, tensor products of small exact states, a different implementation of the same observable, or a direct simulation of this easy family. In particular, it is not a \(P\neq BQP\) claim.

**Reproduction.** Run `python3 verify_factor_low_degree_chart_obstruction.py` normally (not with `-O`). The standard-library checker verifies the Boolean derivative through all direction matrices of size four, 200 rational phase-correlation tests, 140 scale/support cases for real chart phases, and the reversible gate construction and readout. The general complex-phase and arbitrary-degree statements use the proof above, not finite sampling.
