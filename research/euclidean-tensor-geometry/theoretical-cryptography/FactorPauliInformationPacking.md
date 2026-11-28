# Fractional information-set packing gives deterministic additive circuit amplitudes

Take an ordered circuit on computational basis states. Its branching gates are
\[
                U_e=(I+i\tau_e P_e)/\sqrt{1+\tau_e^2},
\]
where the \(P_e\)'s are explicit Hermitian Pauli strings and \(\tau_e\in\mathbb Q\), with no restriction on their magnitudes or signs. Between these gates one may also use any explicitly known affine reversible permutation of computational bit strings and diagonal unitary gates with polynomial-time evaluable phases on basis states. There is no phase-locality, nonbacktracking, girth, angle, commutation, or output-weight assumption.

For a fixed computational input and output, its contributing branch selectors form an affine binary code \(S=\{s:Xs=b\}\), with \(X,b\) computed from the flips propagated through the affine permutations. Let \(C=\ker X\); an information set is a set of coordinates whose projection on \(C\) is bijective onto all bit strings of that size. Fix positive integers \(a,b_0\) with \(a>2b_0\). Suppose \(C\) has a collection of \(a\) information sets, counted with multiplicity, such that every gate coordinate occurs in at most \(b_0\) of them. This is a polynomial-time recognizable condition and the sets themselves can be found in polynomial time.

Then, for every \(0<\varepsilon<1\), the complex matrix element has a deterministic estimate with absolute error at most \(\varepsilon\), in time polynomial in the bit input length times \(O_{a,b_0}((1/\varepsilon)^{2b_0/(a-2b_0)})\), allowing additional polynomial factors in the bit precision. The condition amounts to a fractional information-set packing strictly larger than two, with fixed positive slack.

**Graph consequence.** If there are no interspersed affine permutations (or after propagating them away the flip columns have weight two) and the flip graph is simple subcubic with no \(K_4\) connected component, use \(a=9,b_0=4\). This gives deterministic polynomial-time additive estimation with precision exponent \(8\) for **any specified output**, even for globally nonlocal ordered Pauli phases and arbitrary angles. One need not assume bounded treewidth. A connected 3-edge-connected cubic graph, including a single \(K_4\), admits exponent \(2\) by separately handling two gate selectors. These are single-matrix-element estimates, not weak simulation of the whole output distribution.

## 1. Weighted branch selectors

When a Pauli is applied to a computational string, it flips its binary \(X\)-mask and multiplies by a fourth root of unity. Expand each \(U_e\) by choosing its identity branch for \(s_e=0\) or its Pauli branch for \(s_e=1\). The final computational string is an affine function of all of \(s\): advancing through a Pauli branch adds its \(X\)-mask, advancing through an affine permutation applies its binary linear part plus translation, and a diagonal gate does not change the string. Thus the output condition is \(Xs=b\). For each feasible selector the circuit's phase, of modulus one, is evaluable by advancing one known basis string through the explicit ordered gates, allowing arbitrary supplied diagonal phases. In particular no low-degree approximation to the phase is needed.

Put
\[
          \mu_e(0)=\frac1{1+\tau_e^2},\qquad
          \mu_e(1)=\frac{\tau_e^2}{1+\tau_e^2},\qquad
          w_s=\prod_e \sqrt{\mu_e(s_e)} .
\]
The contributed coefficient has absolute value \(w_s\); the branch sign of \(\tau_e\) is included when evaluating its phase. An empty affine solution set gives amplitude zero and is detected by elimination. An information set for \(C\) is also one-to-one and onto on every nonempty affine coset of \(C\), by translation.

## 2. A fractional Hölder bound

Let \(I_1,\ldots,I_a\) be the packed information sets, and put \(h=2b_0/a<1\). For \(s\in S\) write \(P_j(s)=\prod_{e\in I_j}\mu_e(s_e)\). Then \(\sum_{s\in S}P_j(s)=1\) for each \(j\), because projection onto \(I_j\) takes every pattern exactly once and the coordinates have product probability. If coordinate \(e\) occurs \(m_e\le b_0\) times, then
\[
              w_s^h=\prod_e\mu_e(s_e)^{b_0/a}
                       \le \prod_{j=1}^a P_j(s)^{1/a}.
\]
For a zero factor not appearing on the right, interpret it simply as a dropped factor on the right, so the inequality still holds. By Hölder,
\[
                           \sum_{s\in S}w_s^h\le1.             \tag{1}
\]
It follows in particular that the total absolute mass is at most one, and that the mass of branches with \(w_s<\delta\) is at most \(\delta^{1-h}\). This is an absolute—not a relative—truncation guarantee for the true normalization of the unitary circuit.

Moreover every \(s\) with \(w_s\ge\delta\) has \(P_j(s)\ge\delta^h\) for at least one \(j\), by the same geometric mean inequality. Choose a dyadic \(\delta\) within a factor two of \((\varepsilon/4)^{1/(1-h)}\), on the smaller side, and a dyadic \(\eta\le\delta^h\) within a factor two. Since the exponents are fixed rational, these scales can be selected using exact integer power comparisons. For each \(I_j\), enumerate its assignments of product probability at least \(\eta\): branch on each coordinate and discard any prefix of product probability below \(\eta\). No discarded prefix can lead to a heavier leaf, and the number of surviving prefixes of each length is at most \(1/\eta\), since their probabilities sum to one before pruning. Each complete pattern gives exactly one feasible \(s\) by binary linear elimination. Deduplicate the recovered selectors.

Thus all omitted selectors have \(w_s<\delta\), and the number examined is at most \(a/\eta=O_{a,b_0}(\varepsilon^{-h/(1-h)})\). Accumulate their signed/complex weights in the original order. Each \(\mu\)-product is a rational with bit length polynomial in the total input length; the elementary square roots and the supplied phases can be approximated to sufficiently many binary places. For example, for \(M\) candidates, evaluate each whole branch summand to absolute error at most \(\varepsilon/(4(M+1))\) by polynomial-bit approximations; all absolute gate factors are at most one. This consumes at most \(\varepsilon/4\) final rounding error. The omitted mass is at most \(\varepsilon/4\). Alternatively keep the Pauli-only numerator exact and approximate its common positive normalizer separately. The bit cost is polynomial in the input size and \(\log(1/\varepsilon)\) per candidate, since \(a,b_0\) are fixed. This proves the declared runtime and error.

## 3. Finding and certifying the packing

Take any binary generator matrix with rows a basis of \(C\), and view its columns as the elements of a linear matroid of rank \(d=\dim C\). Its bases are exactly the information sets. Replace each coordinate by \(b_0\) parallel copies in this matroid. A collection of \(a\) disjoint bases in the copied matroid gives the desired packing by projection; no basis can use two parallel copies of one nonzero column. Conversely a packed collection can be assigned distinct copies. Edmonds' constructive [matroid partition/union and base-packing theorem](https://doi.org/10.6028/jres.069B.016) finds the disjoint bases or rejects in polynomial time using independence tests by binary rank. The number of copies is a fixed constant times the input column count. With rank zero the empty information sets are harmless and one can evaluate the sole possible branch directly.

Here is an equivalent density test. For \(A\) a subset of the original gate coordinates, let \(\nu(A)\) be the dimension of codewords supported in \(A\), so \(\nu(A)=\dim\ker X_A\). Deleting all copied coordinates above \(A\) removes exactly \(b_0|A|\) elements and decreases matroid rank by \(\nu(A)\). A subset of the copied matroid is hardest for the packing inequality when it includes **all** copies of any original coordinate it includes, since keeping an additional parallel copy leaves its rank unchanged. Therefore the base-packing criterion is exactly
\[
                               b_0|A|\ge a\,\nu(A)
                  \qquad\text{for every coordinate set }A.    \tag{2}
\]
The construction and recognition use the matroid algorithm, not exponential enumeration of these inequalities. Given a packing, direct binary rank and occurrence counts also verify it.

## 4. Sparse flip graphs and two removed selectors

When \(X\) is a loopless graph incidence matrix, \(\nu(A)=|A|-r_G(A)\), where \(r_G(A)\) is the graphic rank of \(A\). For a simple subcubic graph without a \(K_4\) component, every connected edge subset with \(v\) incident vertices has the following bounds: \(1,3,5,7\) edges at \(v=2,3,4,5\), respectively, or at most \(3v/2\) edges when \(v\ge6\). The bound at \(v=4\) uses absence of \(K_4\); any \(K_4\) in a subcubic graph is an entire component. In every case the ratio of its edge count to its rank \(v-1\) is at most \(9/5\), with \(v=6,m=9\) allowed. Summing over edge components yields \(5|A|\le9r_G(A)\), which is (2) for \(a=9,b_0=4\). Thus \(h=8/9\) works uniformly. This proof does not extend that fractional slack to arbitrarily many \(K_4\) components: a \(K_4\) has six edges and nullity three, so exactly two is the packing bound.

For a connected 3-edge-connected cubic graph, remove two distinct edge gates from the flip matrix. In any remaining connected edge subset on a proper vertex set \(W\), the original cut has size at least three. Counting the original degree-three incidences gives at most \(3(|W|-1)/2\) remaining internal edges. If \(W\) is the whole graph, the two removals also give that upper bound on the total edge count. Summing over components of any edge set proves \(|A|\le(3/2)r_G(A)\), hence (2) for \(a=3,b_0=1\). For the original circuit, condition on the four assignments to the removed selectors; each changes the affine right-hand side but leaves the residual code. Their individual branch scalar magnitudes have sum at most \(2\) by Cauchy–Schwarz on the two local \(\ell^2\)-normalized gates. Evaluate each conditional residual amplitude with error \(\varepsilon/2\), using the original phase evaluator with the two choices inserted at their actual positions, and restore their scalars. This gives the exponent-two result without requiring the removed gates to commute with any others.

In particular graphs with large cycle ranks and unbounded treewidth need not be excluded: subdividing each of a family of large-treewidth cubic graphs preserves it as a minor and avoids the isolated \(K_4\) case. More abstractly, any three disjoint information sets suffice, even if the flip labels do not come from a graph. The main method only uses affine path endpoints and a magnitude bound; arbitrary efficiently evaluable branch phase cancellations remain inside the retained sum.

## Prior scope and verification

The base-packing theorem, the graphic/cographic rank identity, and Hölder's inequality are classical. This note combines them to certify \(\ell^h\) compressibility of *actual normalized affine path coefficients*, and to list all heavy paths without enumerating the syndrome code. This differs from the [return-walk and phase locality method](FactorPauliReturnWalks.md), which gives relative approximation under different hypotheses and ignores no small coefficients by absolute mass. Also compare the norm-wise cluster simulation of [Mann–Minko](https://doi.org/10.1103/PRXQuantum.5.010305); no small perturbation or full gate-support degree appears here. No statement of priority over all amplitude simulation methods is made.

Run `python3 verify_factor_pauli_information_packing.py` in ordinary mode. It compares 39 exact affine outputs and all 64 outputs of an interleaved affine/diagonal fixture with direct propagation, checks the packing boundary and 36 two-removal subgraphs, and reduces 1,024 potentially contributing nonlocal paths to 336 candidates in one example. These finite replays accompany the proof and do not replace the general matroid theorem or imply that P equals BQP.
