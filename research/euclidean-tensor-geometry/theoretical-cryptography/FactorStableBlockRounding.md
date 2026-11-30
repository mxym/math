# Stable deterministic simulation near changing pure block factorizations

**Theorem.** A polynomial-time gate sequence can be simulated deterministically when every physical state is within an explicit inverse-polynomial trace distance of a pure product of logarithmic-size blocks, under either of two extra conditions: the changing block partitions are provided, or each nonsingleton block of a witnessing product has a known positive separation from every internal bipartite product. No witness block vectors are provided. In the separated case the algorithm finds each partition from its own current estimate. The simulator propagates actual constant-arity gates and certifies a bound at the true physical probability scale.

[Jozsa–Linden, Theorems 2–3 in the arXiv version](https://arxiv.org/pdf/quant-ph/0201143) already give an approximate \(p\)-blocked simulation theorem with exponentially small tolerated inter-block error and unknown partitions, allowing mixed block product approximants. See also [Vidal](https://arxiv.org/abs/quant-ph/0301063) for Schmidt-rank based simulation. The distinction here is a nearly nonexpansive **pure** local retraction and its inverse-polynomial error allowance, with a supplied partition or genuine cut-separation promise. This is not an improvement for all of the earlier theorem's hypotheses at once, and it is not a general \(BQP\) simulation.

## 1. Projective metric and a near-nonexpansive block retraction

For normalized pure states write
\[
 d(x,y)=\sqrt{1-|\langle x|y\rangle|^2}.
\]
This is half the trace norm distance of their density matrices, so it obeys the triangle inequality and is the right distance for additive probability estimates.

Let \(v=\bigotimes_{i=1}^{h} v_i\) be any pure product relative to a partition into \(h\leq n\) blocks. Let \(w\) be normalized with \(s=d(w,v)\leq\min(1/4,1/(4\sqrt h))\). Form \(R(w)=\bigotimes_i u_i\) where \(u_i\) is the top eigenvector of the \(i\)-th block's marginal \(\rho_i\) of \(w\). Then
\[
 \boxed{\quad d(R(w),v)\ \leq\ s+6s^3.\quad}
\]
The near-unit leading factor, rather than a fixed factor larger than one, is what makes many successive applications stable.

For the proof align a global phase and write \(w=a v+\xi\) with real \(a=\sqrt{1-s^2}\), \(\xi\perp v\) and \(\|\xi\|=s\). In each block decompose into the reference span and the orthogonal complement; label the mutually orthogonal components \(\xi_S\) by the set of blocks in their complement subspace. Let \(u=(\sum_{|S|=1}\|\xi_S\|^2)^{1/2}\) and \(t=(\sum_{|S|\geq2}\|\xi_S\|^2)^{1/2}\), so \(u^2+t^2=s^2\). Put \(Q_i=I-|v_i\rangle\langle v_i|\) and \(b_i=Q_i\rho_i v_i\). With the direct sum \(\ell_2\) norm on the \(b_i\)'s,
\[
 \left(\sum_i\|b_i\|^2\right)^{1/2}
 \leq a u+\sqrt2\,u t+\sqrt h\,t^2.
\]
Indeed, partial trace kills pairs of excitation sets differing outside block \(i\). The cross between \(av\) and the single excitation at \(i\) contributes \(a\xi_{\{i\}}\), regarded as a vector in that block. The single-excitation density alone contributes zero off-diagonal. Among terms between single and multiple excitations only \(\xi_{\{i,j\}}\) on the ket with \(\xi_{\{j\}}\) on the bra survives. Before summing \(i\), Cauchy–Schwarz bounds the squared norm by \((\sum_{j\ne i}\|\xi_{\{i,j\}}\|^2)u^2\). Each pair is counted twice. Finally, the marginal of the multiple-excitation density is positive with trace \(t^2\), so its off-diagonal vector has norm at most \(t^2\) per block.

For \(s>0\), use \(u\leq s-t^2/(2s)\), \(u\leq s\), and \(\sqrt h\leq1/(4s)\) to bound the last display by \(s+\sqrt2\,s t-t^2/(4s)\leq s+2s^3\), maximizing a quadratic in \(t\). The case \(s=0\) is immediate. Each \(\rho_i\) has top eigenvalue \(\lambda_i\geq 1-s^2\) by the Rayleigh quotient at \(v_i\), hence unique. Its restriction \(Q_i\rho_i Q_i\) has operator norm at most \(s^2\), as both sides kill the reference part and the remaining density has trace at most \(s^2\). In \(u_i=c_i v_i+\omega_i\), the eigenvector equation gives
\[
 (\lambda_i I-Q_i\rho_i Q_i)\omega_i=c_i b_i,\qquad
 \|\omega_i\|\leq \|b_i\|/(1-2s^2).
\]
Since \(d(R(w),v)^2=1-\prod_i(1-\|\omega_i\|^2)\leq\sum_i\|\omega_i\|^2\), it is at most \((s+2s^3)^2/(1-2s^2)^2\). Taking the square root proves the claimed bound. An exactly nonexpansive bound does not hold: for two qubits take \(v=|00\rangle\) and \(w\) proportional to \(|00\rangle+x(|01\rangle+|10\rangle)+2x^2|11\rangle\). Its two local leading eigenvectors coincide, with angle \(\theta\) to \(|0\rangle\) satisfying \(\tan(2\theta)=2x/(1-2x^2)\) for \(x\) small. Expanding gives \(d(R(w),v)^2=2x^2+x^4+O(x^6)\) and \(d(w,v)^2=2x^2+O(x^6)\).

## 2. Recover the partition when its individual blocks are separated

A normalized state's distance to the set of all products across a bipartition is the square root of one minus its largest squared Schmidt coefficient across that cut. This distance-to-a-set function is 1-Lipschitz in \(d\). For a product \(v\) over unknown blocks, its largest Schmidt coefficient across a cut is the product of those of its blocks split by that cut. Suppose every nonsingleton witnessing block has distance at least \(\kappa>0\) from product across **each** of its nontrivial internal cuts. Hence for any full cut respecting the blocks the distance is zero, and for any cut splitting a block it is at least \(\kappa\).

Suppose the current computed vector \(w\) is a product on a known working partition \(\mathcal Q\), and \(d(w,v)<\kappa/4\). Each unknown witnessing block must lie inside one working block: if it crosses a working block's boundary, the state \(v\) has cut distance at least \(\kappa\), contradicting the exact product \(w\) across that cut. Now inside each working block \(C\) test all its subsets \(S\) as global cuts \(S\mid S^c\). For \(w\) the squared largest Schmidt coefficient for this global cut comes from just the supplied local vector on \(C\). The cut distance is less than \(\kappa/4\) when it respects \(v\)'s blocks, and greater than \(3\kappa/4\) otherwise. Threshold at \(\kappa/2\). Two qubits of \(C\) are in the same witnessing block exactly when none of the accepted cuts separates them. This determines the unknown partition without finding or optimizing any witness vector. In the supplied-partition variant this section and the separation assumption are unnecessary.

## 3. End-to-end simulator and explicit perturbation allowance

Let the circuit have \(n\geq1\) qubits, \(T\geq1\) gates on at most \(g\) qubits each, explicit computational-basis input, and gates whose constant-size matrices can be approximated deterministically to \(\ell\) bits in time polynomial in \(\ell\) and the written input length. Let \(\psi_j\) be the exact physical vector at gate cut \(j\). For every \(j\) suppose a pure product \(v_j\) on blocks of size at most \(b\) satisfies \(d(\psi_j,v_j)\leq\delta_*\). In the no-partition variant require the separation in Section 2 for the same witnessing products. For target error \(0<\varepsilon\leq1\), take the rational quantities
\[
 \zeta=\min\left\{\varepsilon/2,
     \frac{1}{8(\lceil\sqrt n\rceil+\lceil\sqrt T\rceil)},
     \kappa/4\right\},\qquad \delta_*=\frac{\zeta}{16T},
\]
omitting the \(\kappa\) term when partitions are supplied. This is inverse polynomial for fixed or inverse-polynomial \(\varepsilon\) and, when needed, \(\kappa\).

Work forward. Given an approximate product state \(w_{j-1}\), apply the gate by coalescing just the old blocks it meets, yielding a temporary pure product on a known working partition \(\mathcal Q_j\) with blocks of size at most \(gb\). Approximate that local gate calculation to distance at most \(\delta_*\), retaining a pure product \(w'\) on \(\mathcal Q_j\). Let \(e_{j-1}=d(w_{j-1},\psi_{j-1})\). Then
\[
 s_j=d(w',v_j)\leq e_{j-1}+2\delta_*.
\]
Use the given new partition, or recover it by Section 2, and compute its block marginals of \(w'\). The reduced state of any proposed new block is a tensor product of the relevant reduced pieces of the temporary blocks, regardless of how the partitions cross. Keep the principal eigenvector of each new block and approximate their product to distance at most \(\delta_*\). With the true \(v_j\) in the proof (never given to the algorithm), Section 1 gives
\[
 e_j\leq e_{j-1}+4\delta_*+6s_j^3
\]
whenever its small-error hypotheses hold. Inductively \(e_j\leq 8j\delta_*\): from the previous bound, \(s_j\leq8j\delta_*\leq\zeta/2\), which satisfies Section 1 and, when used, \(s_j<\kappa/4\). Also \(6(\zeta/2)^3\leq4\delta_*\), since \(\zeta^2\leq1/(3T)\). The input has \(e_0=0\), so this holds at every step. The final physical distance \(e_T\leq\zeta/2\leq\varepsilon/4\) bounds the change in any outcome probability; a designated qubit's measurement probability is computed from its final local block, with rounding budget still available. This is deterministic and does not take samples.

## 4. Uniform bit time and limits

Store a block as rational complex coordinates, with its exact squared norm carried rationally and normalization conceptual. Partial traces of its pure density matrix are exact with rational coefficients. Use fixed-point coordinate rounding after each newly computed block to avoid growth of denominators; keeping a temporary vector to Euclidean error \(\eta\) relative to a normalized vector incurs at most \(2\eta\) after normalization. Thus gate updates on temporary blocks, including the rational approximation of the gate itself, and rounding errors at one cut can be budgets \(\delta_*\) and \(\delta_*/n\) per new block, respectively, by using polynomially many bits. Approximate amplitudes are never used as a tolerance promise about the true circuit.

For separation tests compare the rational Hermitian marginal \(\rho\) with \((1-\kappa^2/4)I\) by exact positive semidefiniteness. An exact rational method is successive positive pivots and Schur complements: a negative diagonal or a zero diagonal with a nonzero off-diagonal in its row precludes positive semidefiniteness, and a zero row/column may be deleted. The bit-length bound follows from the minor-ratio formula, or fraction-free elimination. There is no equality ambiguity on promised instances. For the principal vectors of the new factors, the proof ensures a constant spectral gap, \(\lambda_1\geq1-s_j^2\) and \(\lambda_2\leq s_j^2\). Take a common rational matrix power of the marginal, and keep the column of largest norm. In dimension \(d\), some column has top-eigenvector component at least \(\lambda_1^\ell/\sqrt d\), and the orthogonal contribution to every column has norm at most \(\lambda_2^\ell\). Thus the normalized selected column approaches the eigenvector to distance at most \(\sqrt d(\lambda_2/\lambda_1)^\ell\), with \(\ell=O(\log(d n/\delta_*))\) sufficient. Exact powers have polynomial bit length for that many multiplications and can be rounded as above. This also describes a deterministic algorithm that halts in the claimed time on off-promise inputs, with no guarantee of correctness there: if a recovered block would exceed the supplied size bound or a rounded intermediate vector would be zero, stop and output an arbitrary estimate. Neither occurs under the promise.

All temporary block dimensions and the number of tested cuts per block are \(2^{O(gb)}\). For fixed \(g\), the runtime is polynomial in \(n,T,2^b\), the input length, and the required bit precision \(\log(1/\delta_*)\). In particular logarithmic block size is sufficient, even though a prescribed linear qubit order can cut through a linear number of disjoint entangled blocks. The schedule option does not supply block vectors; the separation option supplies neither partitions nor vectors. Unlike a test of a supplied complete history, in both cases the vectors are computed forward.

This does not prove that an arbitrary quantum computation has the required near-product factorization at every cut, with or without recompilation. No conclusion about \(P=BQP\) follows without that additional bridge. It does show that for these specific dynamic pure block representations, small but inverse-polynomial *global physical* discrepancies can be handled deterministically without an exponentially unstable step-by-step bound.

**Checks.** Run `python3 verify_factor_stable_block_rounding.py` without `-O`. It checks 100 exact rational near-product retractions, strict super-unit change in the cubic-scale fixture, and dense reference comparisons for an eight-wire circuit with actual weak gates, repeated splits, and changing distant entangled pairs. Both supplied and recovered partition algorithms are run; physical trace distance and the designated output probability are compared with exact state vectors.
