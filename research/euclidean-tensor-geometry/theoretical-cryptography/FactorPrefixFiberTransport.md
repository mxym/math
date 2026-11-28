# Additive estimation of phased affine fibers by trimmed signed transport

Let \(X=(X_1,\ldots,X_t)\) consist of independent ordered blocks of bits with explicitly given rational laws; \(x_i\) may have several bit coordinates. Let \(A\) be any binary linear map, with no rank bound, and let \(Q(X)\) be a binary quadratic phase modulo four: a constant plus arbitrary linear coefficients and **even** coefficients of cross products of two distinct bits. Consider the vector of **unnormalized** phased fiber expectations
\[
 F(b)=\mathbb E\big[i^{Q(X)}\,\mathbf1_{\{AX=b\}}\big],
                   \qquad b\in\mathbb F_2^m .
\tag{1}
\]
Here the biased laws are ordinary probability measures. A sparse table with omitted entries interpreted as zero can approximate (1) simultaneously at every \(b\), to complex absolute error \(\varepsilon\).

The running time is \(2^{O(w)}\operatorname{poly}(N,1/\varepsilon)\), where \(N\) is the explicit input bit size and \(w\) is the **minimum number of extra linear rows** needed to make every past–present cross-phase row recoverable from the prefix of \(A\) together with those rows, in the given block order. This minimum and a realization can be computed by binary elimination. In particular \(w=O(\log((N+1)/\varepsilon))\) gives a deterministic additive FPTAS, with no ordinary interaction degree bound or uniformity threshold on the input laws.

There is also a normalized phase-mean application: an arbitrary number of additional independent fair bits, with their own arbitrary mod-four quadratic phase, can be eliminated to a flat affine Fourier condition, leaving (1) with \(A\) the biased-to-fair cross matrix. Large fair-side rank gives immediate smallness; otherwise only polynomially many fibers are combined. This yields a class of classical simulations not requiring the bounded-phase-degree hypothesis of [the arbitrary-bias phase estimator](FactorBoundedPhaseGraphArbitraryBias.md). It is not a simulation of unrestricted \(\mathsf{BQP}\).

## 1. Optimal prefix completion

Write the phase as a sum of local block phases and the cross-block pairs. At step \(i\), to evaluate the cross terms with the earlier blocks \(<i\) one needs the binary vector \(B_i x_{<i}\); multiplying it against \(x_i\) gives the needed exponent in \((-1)\) for this step. Here \(B_i\) has one row per coordinate of \(x_i\); it is the corresponding off-diagonal block of the binary polar matrix, restricted to earlier input coordinates.

Let \(L\) be an auxiliary binary matrix. Prefix recoverability means that every row of \(B_i\) lies in the row span of
\(\left[\begin{smallmatrix} A_{<i}\\L_{<i}\end{smallmatrix}\right]\).
Rows of \(L\) redundant modulo the full row span of \(A\) may be removed. Define \(w\) as the smallest number of rows of \(L\) satisfying all these tests for the stipulated order. One can find \(w\) and \(L\) without searching over completions:

- Process the required rows in order of decreasing prefix length, with arbitrary tie-breaking. Maintain the full row span of \(A\) and the chosen auxiliary rows.
- When a required row is not in the span projected onto its prefix, adjoin any full row extending it on that prefix (for instance, zeros to its right).
- At termination, solve for all the recovering maps by binary elimination.

To prove minimality, take **any** feasible extra row span \(L_*\). For each row that the greedy process adjoins, choose an extension in the sum of \(L_*\) and the row span of \(A\) satisfying its demanded prefix. Every earlier selected extension has the same projection as its greedy version onto any current (shorter or equal) prefix. If the new chosen extension were dependent modulo \(A\) on the earlier chosen ones, the new demand would have been in the current projected span, a contradiction. There are therefore at least as many independent chosen rows modulo \(A\) in any solution as the greedy process found. Conversely the produced span clearly satisfies all constraints. This is a relative-span version of a nested triangular completion argument; triangular minimum-rank completion itself is classical, see [Woerdeman](https://arxiv.org/abs/math/0608130). We do not claim novelty for that general framework or an optimizer over all possible block orders.

For example, recovery with \(w=0\) allows the cross row in a binary ordered phase to be 
\(v_i^T A_{<i}\) for an independently chosen vector \(v_i\) at every step. These rows can have dense supports even for a simple \(A\). With \(A\) a parity row of all ones and \(v_i\in\{0,1\}\), the cross term at \(i\) may connect to *all* past variables or none. The phase need not be constant on the final affine fiber, because the \(v_i\)'s and local terms are allowed to vary.

## 2. Signed permutations and \(\ell_\infty\) trimming

Put \(C=[A;L]\). The state is the full linear prefix syndrome \(s=C_{<i}x_{<i}\), not a truncated prefix coordinate set. For an input value \(x_i=z\), its update on the state space \(\mathbb F_2^{m+w}\) is
\[
     s\longmapsto s+C_i z,\qquad
     i^{Q_i(z)}\,(-1)^{z^T R_i s}.
\tag{2}
\]
Here \(Q_i\) is the local block phase, and \(R_i\) is the recovering binary matrix with \(R_i C_{<i}=B_i\). Thus for each fixed \(z\) this is a **permutation** of the syndrome states, with a unit-modulus multiplier at each source state. No projective identification of unequal syndrome states occurs. On coefficient arrays, the operator obtained by mixing (2) with the block probabilities contracts both \(\ell_1\) and \(\ell_\infty\), because each signed permutation is an isometry for both norms and the mixture weights are nonnegative summing to one.

Initialize at syndrome zero with coefficient the constant phase. At each step multiply the sparse array by the exact mixture and discard every entry of modulus \(<\delta\), where \(\delta=\varepsilon/(2^w(t+1))\). Retained arrays have \(\ell_1\) norm at most one, hence at most \(1/\delta\) entries. The exact untrimmed array also has norm at most one. Induction shows the error in \(\ell_\infty\) after step \(i\) is at most \(i\delta\): contract the previous pointwise errors, then add at most \(\delta\) from trimming this step. In particular one should not analyze the discarded **sum of magnitudes**; it need not be small.

Finally group retained entries by the first \(m\) state bits and sum the auxiliary coordinates. Each fiber has \(2^w\) such labels, so the absolute error in its phased expectation is at most \(2^w t\delta<\varepsilon\). This one sparse computation supplies all requested fibers simultaneously, including any \(b\) outside the retained table. It does not enumerate the \(2^m\) syndromes. The transitions require time polynomial in the total explicit block tables and number of retained states. They can use exact Gaussian rational arithmetic, with a common denominator of bit length at most the sum of the input denominator bit lengths over all processed block probabilities. Each step uses the next input table only once, and the numerator bit bound follows from the coefficient norm bounds. Compare squared moduli to the rational threshold to trim exactly. This proves the advertised bit-complexity and space bounds.

The same transport lemma applies if the local multiplier in (2) is a specified, efficiently evaluable fourth root depending arbitrarily on \(s,z\); only the triangular rank test is tied to the quadratic case. For \(Q=0\) this reduces to pointwise approximation of convolutions of independent linear contributions. For nonconstant \(Q\), phase signs can cancel even at a retained state, but the signed-permutation contraction still gives the required guarantee. Division by \(\Pr(AX=b)\) for a normalized **conditional** value is only safe if a lower bound on that probability is given; one can then compute the denominator by the unphased version and use the corresponding precision. We make no postselection guarantee on exponentially small probabilities.

## 3. Removing a fair quadratic register

Let \(Y\) be any number of independent fair bits, independent also of the arbitrary biased blocks \(X\). Up to constants, write the joint mod-four phase as
\[
 Q_X(X)+Q_Y(Y)+2Y^T(AX+b_0)
\]
with \(Q_X,Q_Y\) quadratic modulo four. Averaging over \(Y\) gives the normalized Walsh coefficient \(\widehat{\phi_Y}(AX+b_0)\) for \(\phi_Y=i^{Q_Y}\). By [the affine spectrum lemma](FactorPauliAllSubcubic.md), if its binary polar rank is \(r\), it has exactly \(2^r\) nonzero coefficients, all of modulus \(2^{-r/2}\). For completeness, if \(B\) is the binary polar matrix (with diagonal given by the linear coefficients modulo two) and \(K=\ker B\), \(Q_Y(h)-Q_Y(0)\) is twice a binary linear functional \(\ell(h)\) on \(K\). The squared magnitude of the coefficient at \(y\), by averaging first over the starting point and then the displacement \(h\), is \(2^{-|Y|}\sum_{h\in K}(-1)^{\ell(h)+y^Th}\). Thus the affine support is found by linear elimination. For phases on the support, split off a complement of \(K\), enumerate its \(2^r\) points, and note that averaging over \(K\) leaves the integrand unchanged. If \(r\ge2\lceil\log_2(2/\varepsilon)\rceil\), the whole phase mean has modulus at most \(\varepsilon/2\), whatever \(X\), so output zero. Otherwise \(r=O(\log(1/\varepsilon))\) and one can enumerate this affine support and its exact coefficients in \(4^r\operatorname{poly}(N)\) time. The total mean is
\[
  \sum_y \widehat{\phi_Y}(y)\,F(y+b_0)
\]
over that support, where \(F\) uses \(Q_X\) and the cross map \(A\). Use the single sparse table above with each error at most \(\varepsilon/(2^{r+1})\); it suffices since there are only \(2^r\) coefficients with modulus at most one. This takes \(2^{O(w)}\operatorname{poly}(N,1/\varepsilon)\) time. The map \(A\) may have arbitrarily large rank even when the fair-side rank is zero; its rank does not enter the transport state count.

For degree-two Pauli flip multigraphs, the normalized independent free-cycle-selector law arises as in [the weighted phase note](FactorWeightedQuadraticPhase.md), at arbitrary rational angles. If a specified subset of those selector bits is exactly fair and the remaining ordered blocks have the bounded prefix defect relative to their cross map, this is another additive phase estimator regardless of ordinary phase interaction degree or the minimum bias. The scalar factor that recovers the physical amplitude has modulus at most one in that application. On the other hand a generic signed Feynman-path sum can have an exponentially large factor when normalized as an independent probability law. Nothing here controls that factor in unrestricted quantum circuits.

Run [verify_factor_prefix_fiber_transport.py](verify_factor_prefix_fiber_transport.py) using ordinary Python, not optimized mode, for exact minimum-completion, signed-update, simultaneous error, and fair-register checks.
