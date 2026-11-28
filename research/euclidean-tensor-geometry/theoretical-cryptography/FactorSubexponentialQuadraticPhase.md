# Subexponential deterministic simulation for all biases and arbitrary phase graphs

Fix \(d\). Let \(X_1,\ldots,X_n\) be independent blocks of at most \(d\) bits each, with arbitrary explicitly given rational laws. Let \(Q\) on their full set of bits be quadratic modulo four (arbitrary linear terms, and even coefficients on cross terms). There is a deterministic additive estimator of \(\mathbb E i^{Q(X)}\) to error \(0<\varepsilon<1\) in time
\[
 \operatorname{poly}(N)\,2^{O_d\!\left(
      \min\{\,n,\ ((n+1)\log_2(n+2))^{2/3}
                \lceil\log_2(8/\varepsilon)\rceil^{1/3}\,\}\right)},
\tag{1}
\]
where \(N\) is input bit length. In particular there is no degree bound on the phase graph, no angle or bias bound, and no minority-score promise. For constant or inverse-polynomial \(\varepsilon\), this is genuinely subexponential in the number of blocks, not generally polynomial.

**Pauli consequence.** For an ordered circuit of two-flip Hermitian Pauli rotations with arbitrary rational tangents, suppose its loopless flip multigraph is subcubic and contains no triple edge. Then any specified computational transition amplitude has the bound (1) with \(n\) replaced by the number of gates. The phase-interaction graph need not be sparse or local. This removes the remaining angle condition for a **subexponential deterministic** algorithm, not for a general FPTAS. The earlier [bounded-angle](FactorPauliDoubleEdges.md) and [bounded-phase-degree](FactorBoundedPhaseGraphArbitraryBias.md) results retain stronger polynomial bounds on those respective subcases.

## 1. Robust bits and the rank alternative

Take \(0<\delta<2^{-(d+1)}\) and choose the significant atoms in each block to be the atoms of probability at least \(\delta\). In affine coordinates \((x_j,y_j)\) the affine span of its significant atoms is \(y_j=0\), with origin and all robust basis directions taken from the significant atoms. Hence \(\Pr(y_j\ne0)\le2^d\delta\). There is no requirement that every point of that affine span is itself significant.

Use [the greedy disjoint-block cross-rank and completion lemma, Section 5](FactorBoundedPhaseGraphArbitraryBias.md). In brief, greedily pivot the robust polar matrix on an invertible minor with every chosen row and column in a different block, so each new pivot uses two unused blocks. Let \(r\) be its dimension. The proof mixes positive mass \(\pi=\delta/d\) of uniform measure on each basis line through the origin, which the actual law supplies because the line endpoints are significant atoms. Among selected row lines from the minor the corresponding number of pivot column lines are independently present with probability \(\pi\); uniform Gauss cancellation gives the bound \(e^{-\pi^2r/8}\). This is a statement about actual block laws, including their rare part, rather than uniformizing the entire affine span.

Let \(\ell=\lceil\log_2(8/\varepsilon)\rceil\). If \(r\ge8d^2\delta^{-2}\ell\), return zero. Otherwise condition on the at most \(3r\) exceptional blocks of the completion lemma by exact enumeration. The phase on the remaining robust bits has a quadratic completion \(Q_L\) of rank at most \(r\), leaving no robust–robust coupling between distinct remaining blocks in \(Q-Q_L\). The crucial completion does not use graph degree: on unused robust coordinates the Schur approximation \(B[U,J]B[I,J]^{-1}B[I,U]\) agrees off block, and after removing at most \(r\) skew diagonal blocks it is symmetric. Removing the exceptional blocks here means retaining their exact probabilities and averaging over all their full symbol values, not discarding them.

## 2. Rare escape enumeration replaces the local approximation

In each conditioned branch the remaining \(y_j\)'s are independent. The count \(Y\) of their nonzero symbols has \(\mathbb E Y\le2^dn\delta\) and
\[
 \mathbb E2^Y\le \exp(2^dn\delta).
\]
Keep only words with \(Y\le K=\lceil2^{d+1}n\delta\rceil+\ell\); the discarded probability is at most \(2^{-\ell}\) by Markov and \(e^u\le2^{2u}\). Every term has unit phase, so this is an input-scale additive bound. Enumerate those words and their exact rational probabilities, omitting zero-probability words.

For a fixed such word, every remaining robust block is independently distributed according to its rational conditional law given its \(y_j\). Expand \(i^{Q_L}\) into its affine Walsh support of size at most \(2^r\), with coefficients computed in at most \(4^r\operatorname{poly}(N)\) exact time. After subtracting \(Q_L\) and fixing the rare word, the residual phase depends on robust variables only blockwise; even arbitrarily many robust–rare neighbours merely change a local coefficient after the rare word is fixed. For a Fourier word its residual expectation is therefore a product of exact finite block sums. This evaluates the conditional amplitude exactly as a Gaussian rational. Thus the only remaining approximation error is from the discarded rare probability, averaged over exceptional assignments whose weights sum to one. There is no accumulation by the number of frequencies or retained words.

The work is at most
\[
 \operatorname{poly}(N)\,2^{O_d(r)}
        \sum_{j\le K}\binom nj(2^d-1)^j.
\tag{2}
\]
In particular its exponential part is \(2^{O_d(\delta^{-2}\ell+(n\delta+\ell)\log(n+2))}\) in the low-rank case. All rationals have polynomial bit length: each fully conditional finite contribution times its rare-word probability can equivalently use its original joint block laws, without dividing by a very small rare probability. The product of input table denominators works for those terms, and powers of two of at most \(O(dn)\) account for Fourier normalization. The bit lengths of the sums add only the logarithm of the number of terms. Thus branching does not require arbitrarily large precision arithmetic.

For the exponent in (1), put \(b=\lceil\log_2(n+2)\rceil\). In the nontrivial range \(( (n+1)b )^{2/3}\ell^{1/3}<c_dn\) with a sufficiently small fixed \(c_d>0\), take a dyadic \(\delta\) comparable to \((\ell/((n+1)b))^{1/3}\), using integer cube comparisons, capped only if necessary by the fixed upper bound in Section 1. Then \(\delta^{-2}\ell+n\delta b=O_d(((n+1)b)^{2/3}\ell^{1/3})\); in this range \(\ell b\) is also no larger than a constant times that term, since \(\ell=O_d(n/b^2)\). Outside that range, exact enumeration of all block words uses \(2^{O_d(n)}\operatorname{poly}(N)\), which meets (1). The case of an empty set of blocks is immediate. These tests and cutoffs use rational arithmetic, and the algorithm is deterministic in the standard bit model.

## 3. Degree-three flip multigraphs, regardless of angles

Delete zero-tangent gates. Contract original doubled pairs, adjust forced bridges, remove the isolated quotient-parallel blocks and original \(K_4\)'s, then apply the nine/four affine information-set packing to the remaining simple core, as in [the double-edge theorem](FactorPauliDoubleEdges.md), Sections 3–4. These steps and the positive mass bounds hold without any angle restriction. They use Cauchy–Schwarz for parity-conditioned pairs or complementary spanning paths, not a lower bound on their angle magnitudes. After fixing each retained core selector, the remaining free blocks have at most three bits, independent rational normalized laws, and a single mod-four quadratic phase. Apply the estimator above without any graph degree hypothesis on these blocks.

The total positive mass of the retained core branches is at most one, and the additional block mass prefactors are at most one. Hence the conditional additive errors sum with the core weights, and the omitted core contributes at most the packing cutoff. The exact common multiplier from the rational angle denominators has polynomial square-root bit cost. For \(\ell\) in the nontrivial range, the packing cost \(\operatorname{poly}(1/\varepsilon)=2^{O(\ell)}\) fits into (1). Outside that range enumerate all gate selectors instead. This establishes the Pauli consequence.

For comparison, those same positive weights permit a randomized polynomial-time additive algorithm independent of the angle bounds, by sampling the product blocks on each retained core branch, estimating their real and imaginary expectations, and allocating the failure budget over the polynomially many branches. Thus it is the arbitrary-bias **deterministic** worst case that is being treated here, not a new randomized simulation. A general polynomial deterministic bound for this unbounded-degree regime is not established. Exact and relative hardness on some doubled pairs is a different precision requirement, as demonstrated in [the doubled-precision note](FactorPauliDoubledPrecision.md).

Compare [Lee and Viola](https://doi.org/10.4230/LIPIcs.CCC.2025.9), whose low-degree pseudorandomness includes uniform and certain fixed special biases, and [Jozsa and Van den Nest](https://arxiv.org/abs/1305.6190) for other strong and weak simulation problems with extended Clifford input and readout. The quantity here is the given normalized phase average under arbitrary heterogeneous small-block laws. The result uses exact Fourier completion plus a tradeoff with sparse rare words, not an oracle or a claim of general classical simulation of arbitrary Clifford circuits with product inputs. \(\mathsf P\) versus unrestricted \(\mathsf{BQP}\) remains open.

Run [verify_factor_subexponential_quadratic_phase.py](verify_factor_subexponential_quadratic_phase.py) in ordinary Python to replay exact small support, cutoff, and finite Gaussian arithmetic checks.
