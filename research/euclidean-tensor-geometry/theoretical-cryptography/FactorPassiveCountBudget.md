# A deterministic measured-count budget for passive bosonic circuits

**Goal and test.** Seek a white-box deterministic simulation of a physical terminal reader, not an amplitude with an exponentially rescaled error. If ordinary bounded-error quantum circuits could be compiled into the target model below *preserving their constant gap*, that would give a deterministic algorithm for the full promise problem. To test extending this mechanism beyond its budget, ask for two physical interferometers whose low count moments agree exactly but whose coarse readout disagrees by a constant.

**Results.** For product Fock input to an explicit passive interferometer, a constant upper bound on the **total expected monitored photon count** suffices for deterministic polynomial-time approximation of the *entire monitored count law* in total variation, at any fixed accuracy. The number and rank of detector bins can grow; the photons can bunch, and input occupations can be given in binary. At precision `epsilon` the exponent depends on the budget and on `log(1/epsilon)`. Conversely, without a mean budget there are explicit passive interferometers whose monitored count has identical moments to any prescribed finite order and **opposite deterministic parity**. This last obstruction concerns methods using only those moments, not unrestricted access to the gate table. No generic gap-preserving quantum compilation into this budgeted model is proved.

## 1. Exact low-order coefficients from the interferometer

Let `U` be the single-particle unitary on `m` modes. The input Fock occupations `s_i` are binary-encoded nonnegative integers, and `n=sum_i s_i` may be large. Let disjoint monitored bins have output mode projections `P_j`, with unmonitored modes allowed. Set `Q_j=U^* P_j U`, `Q=sum_j Q_j`. Write `N_j` for the physical number detected in bin `j`, `N=sum N_j`, `mu=E N=sum_i s_i Q_ii`. Projections may have large rank, and the number of bins is not a parameter restriction. Let
~~~text
G(z) = E product_j z_j^N_j .
~~~
Physically this is the Fock matrix element of the n-particle symmetric representation of `I+sum_j(z_j-1)Q_j`. This generating function is the same physical statistic considered in [Seron et al. on detector binning](https://arxiv.org/abs/2212.09643), where the characteristic function is approximated by randomized permanent estimation. Here we use individual exact low-order coefficients and a deterministic extension in coefficient norm.

For `B(w)=sum_j w_j Q_j`, the homogeneous degree-`k` part of `G(1+w)` is exactly
~~~text
sum_{r <= s, |r|=k} product_i binom(s_i,r_i)
                      * per(B(w)[r,r]) / product_i r_i!.
~~~
In each small permanent the mode labels are repeated according to `r`. To derive the formula, represent the Fock input as the normalized symmetrization of the labeled slots. Expand `(I+B)^tensor n` by which `k` slots receive B. The k-particle reduction is a mixture over the occupation vectors `r` of the selected slots, with weight `product_i binom(s_i,r_i)/binom(n,k)`. This follows by splitting the symmetric input at those slots: discarded occupations for different `r` are orthogonal. The `binom(n,k)` choices of slots cancel the denominator. In a normalized `r`-Fock state the product matrix element is the indicated permanent divided by `product_i r_i!`, by expanding the two symmetric vectors. This proof uses one fixed interferometer, not a Haar expectation.

For all bins merged, the degree-k coefficient is `E binom(N,k)`. Since Q is positive semidefinite,
~~~text
|per(Q[r,r])| <= k! product_i Q_ii^r_i
~~~
by `|Q_ij|<=sqrt(Q_ii Q_jj)`. Dropping the extra factorial divisors and using the elementary symmetric polynomial of the n labeled diagonal entries,
~~~text
E binom(N,k) <= k! sum_{r<=s, |r|=k} product_i binom(s_i,r_i) Q_ii^r_i
              <= mu^k .
~~~
The last inequality expands the k-th power of their total sum over ordered slots. In particular for `v>=0` with `v mu<1`,
~~~text
E (1+v)^N <= 1/(1-v mu).
~~~
This exponential moment is at the actual physical count scale; no exponentially small approximation target has been inserted.

## 2. Continue the entire distribution together

A known fixed rational bound `M>=mu` is assumed. Regard
~~~text
F(t) = G(1-t+t z_1, ..., 1-t+t z_q)
~~~
as a polynomial taking values in the space of coefficient lists in z, with the sum of absolute coefficients as norm. At `t=1` the coefficient list is exactly the monitored law. For complex t, each contribution to this norm is bounded by the original law averaged against `(|1-t|+|t|)^N`. For any real center `c in [0,1]` and `|t-c|<=delta=1/(4(M+1))`, that base is at most `1+2 delta`, giving norm at most 2. This argument controls all bins *simultaneously*, not a separate error for each of an increasing number of outcomes.

Here is an explicit stable continuation in the coefficient norm. Use `S=ceil(4/delta)` equal steps from 0 to 1, length `Delta=1/S`. Let `b_i(c)=delta^i F^(i)(c)/i!` be the scaled Taylor coefficients, each of norm at most 2 by the finite-dimensional Cauchy formula. For `u=Delta/delta<=1/4`, the translation is
~~~text
b_k(c+Delta) = sum_{i>=k} binom(i,k) u^(i-k) b_i(c).
~~~
From truncation degree `D` transfer to degree at most `D/4`. For any such k the omitted tail has norm at most `2^(1+2k-D)`, by `binom(i,k)<=2^i`. A uniform error e on the old coefficients is multiplied by at most `(1-u)^(-k-1)<=2^(k+1)`. Set the kept degrees after each step to `D_j=4^(S-j) h` for `j=0,...,S`. At step j with new degree `D_j` the injected error is at most `2^(1-2D_j)`; subsequent multipliers are at most `2^(S+D_j/3)` because the degrees shrink geometrically. Taking `h=ceil(2S+3+log_2(S/epsilon))` makes the total error at the final center at most `epsilon`. Only the final constant coefficient is needed. The analytic argument controls the unknown omitted terms; it does not evaluate F by a conditioning oracle.

At the initial center the degree-`i` coefficient is obtained exactly from section 1 by substituting `w_j=z_j-1` in its homogeneous polynomial and multiplying by `delta^i`. All computed coefficients throughout have polynomial degree at most `K=D_0=O_M(1+log(1/epsilon))` in z and there are at most `binom(q+K,K)` entries. Each low-order permanent has size at most K; the subsets of occupation data and expanded monomials are polynomial in the input length when K is fixed. No step enumerates n individual photons when n is supplied in binary. Binomial occupation factors of order at most K are computed from integer products. To make the bit statement explicit one may take U to be an explicit rational complex matrix, or a circuit of finitely many fixed algebraic gates of constant arity, and use exactly represented entries in the fixed number field. Products and truncated polynomial calculations have polynomial bit length for fixed K, including the powers of the binary-encoded occupations. Real and imaginary coefficients use exact arithmetic in the fixed field. Rational approximation, if used only at the end, can be made below the allocated coefficient-norm error with O(poly(input length)) bits. This is a bit-complexity statement about a supplied Fock description, not a claim that exponentially many photons could be physically prepared with polynomial resources.

Finally clip negative real coefficients of the answer to zero and normalize. The former cannot increase the norm error to the true law, and normalization adds at most epsilon (the unnormalized positive sum lies within epsilon of 1). Thus the final total variation error is at most epsilon, with support on total count <=K. The reported resource guarantee is polynomial in the input **bits** for fixed M and accuracy. We do not claim a fully polynomial dependence on inverse precision uniformly in all input sizes. In particular, at inverse-polynomial epsilon the current degree bound may cost quasi-polynomial time.

As a consequence, any polynomial-time deterministic compiler from ordinary complete BQP acceptance into this passive model plus an explicit classical predicate of the monitored counts, with M fixed and the original constant decision gap, would give a deterministic polynomial algorithm. A verifier just applies the predicate to the approximate joint law. This condition allows far more than a fixed set of measured modes and does not require uniform loss or a random interferometer. It does not give such a compiler or simulate adaptive measured optical gates, such as the resources used for universality by [Knill, Laflamme and Milburn](https://arxiv.org/abs/quant-ph/0006088).

## 3. Exact low-moment ambiguity at growing mean

The obstruction consists of explicit balanced two-mode beam splitters and fixed occupations, not merely a pair of abstract count distributions. For input `|r,r>` to a balanced splitter and count Y_r in one output mode, the output creation polynomial is proportional to `((a^dagger)^2-(b^dagger)^2)^r`. Hence Y_r is always even. Its mean is r. With `lambda=r(r+1)`, the centered moment generator has expansion
~~~text
E exp(t(Y_r-r))
 = sum_{k=0}^r binom(r,k)^2 (1+w)^(r-k) w^k
 = sum_{j=0}^r binom(r,j) binom(r+j,j) w^j,
 w = sinh(t/2)^2.
~~~
The first equality follows by conjugating the single-mode factor `diag(e^t,1)` by the splitter, giving diagonal and off-diagonal entries `(e^t+1)/2` and `(e^t-1)/2`, then taking the `|r,r>` matrix element and multiplying by `e^(-rt)`. The second equality is Vandermonde after using `binom(r,k)binom(r-k,j-k)=binom(r,j)binom(j,k)`. The coefficient of `w^j` equals
~~~text
product_{i=0}^{j-1} (lambda-i(i+1)) / (j!)^2 .
~~~
Thus each centered cumulant of even order 2j is a polynomial in lambda of degree <=j (expand the formal logarithm); the odd centered cumulants vanish. For disjoint beam-splitter blocks these cumulants add.

For any integer K>=1 choose base occupations `r_j=2j`, `0<=j<=K`, and let `lambda_j=r_j(r_j+1)`. Take an odd occupation `r_* = 2^B-1` with B so large that it exceeds all the two-adic valuations of the nonzero denominators
~~~text
D_j = product_{i!=j} (lambda_j-lambda_i).
~~~
The Lagrange weights `w_j=product_{i!=j}(lambda_*-lambda_i)/D_j` interpolate each power of lambda through degree K. Since `lambda_*` is a multiple of `2^B`, for `j>0` its numerator includes this factor (from i=0), so w_j has even numerator when reduced over an odd denominator. For j=0, each numerator factor has exactly the valuation of `lambda_i` and the denominator has their sum, so w_0 has odd numerator and odd denominator in lowest terms. Clear all denominators by one odd integer H. The signed multiset relation with multiplicity H at `r_*` and `-H w_j` at each `r_j` has zero moments in lambda through degree K. Split positive and negative multiplicities into two actual arrays of beam-splitter blocks. Their sums of the individual means r differ by an odd integer, because the only odd occupation has odd signed multiplicity.

Add a deterministic monitored occupation to the side with smaller mean to equalize means. The needed added count is odd. All splitters yield only even counts before this shift, so totals in the two devices now have opposite deterministic parity. On the other hand their ordinary moments (equivalently factorial moments) through order `2K+1` are identical by the centered cumulant identities and the matched mean. The bins can each consist of one designated output mode from every block plus the deterministic port; thus the discrepant reader is only one bin. The devices are finite and constructible with fixed passive gates. For example K=1 uses blocks `{r=3,r=0}` plus a deterministic one photon versus two `r=2` blocks, with the first three moments equal exactly. The arbitrary-K result excludes a fixed-order universal moment rule outside the budget; it does not exclude a solver recognizing these beam-splitter blocks or a new way of computing the actual reader from the whole word.

Compare [Oszmaniec and Brod](https://arxiv.org/abs/1801.06166) for lossy boson-sampling models and [Gurvits-style amplitude estimates](https://arxiv.org/abs/1608.00383) for randomized additive estimates of individual amplitudes. Here the condition is a detector-side count expectation in an arbitrary fixed explicit unitary, and the guarantee is deterministic total variation on the target joint count law. The proof uses neither Haar averaging nor a promise of independent surviving particles. It is not a general BQP simulation or a complexity separation.

[The exact finite verifier](verify_passive_count_budget.py) checks the factorial coefficient formula against direct Fock calculations, the scaled Taylor algebra, and explicit induced low-moment equalities and parity disagreement. The uniform complexity and error claims follow from the analytic proof.
