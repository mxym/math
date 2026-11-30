# Suffix-aware certificates on the two frozen nonflat matching circuits

On the original 15-wire/16-bank and 18-wire/10-bank inputs, fix the cut immediately after the second CCZ bank and the final target-X readout specified by the circuit (equivalently the last H followed by target Z). At one balanced spatial split in each case, **Schmidt ranks 13 and 6** suffice for bias error at most \(0.05\) for *this readout*. The arbitrary-observable optima at these balanced cuts were 14 and 7; see [the nonflat Gram analysis](FactorNonflatMatchingGram.md). The suffix-aware certificates are upper witnesses, not rank-optimality claims for this readout. The paired verification is slower than a direct state vector and does not reduce worst-case asymptotic space.

## 1. Keep the signed cross term, but do not compute it everywhere

Write the exact normalized cut state as \(\psi=\phi+r\), with \(\langle\phi,r\rangle=0\), \(\|r\|^2=e\) and \(\|\phi\|^2=1-e\). Let \(U\) denote the remaining gates through the last CCZ bank, and put \(\Phi=U\phi\), \(R=Ur\). The original bias is
\[
 \beta=\langle\Phi,X\Phi\rangle+2\operatorname{Re}\langle R,X\Phi\rangle+\langle R,XR\rangle .
\]
This is the one-cut [signed residual identity](FactorObservableResidualStream.md). The distinction here is how the cross term is certified: no full Pauli expansion of the backward observable and no full exact propagation of either component are needed.

Let \(\Phi',R'\) denote the virtual outputs of the two routes just *before* applying their final output masks. Suppose \(\|\Phi'-\Phi\|\le\delta_\phi\), \(\|R'-R\|\le\delta_r\). Choose computational masks \(B\subseteq A\), both invariant under the XOR by the measured bit. Thus their projectors commute with \(X\). The only final amplitudes requested are \(P_A\Phi'\) and \(P_B R'\). Define
\[
 \widehat B=\langle P_A\Phi',X P_A\Phi'\rangle,\qquad
 \widehat C=\langle P_B R',X P_B\Phi'\rangle.
\]
Write \(a=\|\Phi'\|^2,\ b=\|R'\|^2\), and \(a_{\bar A},a_{\bar B},b_{\bar B}\) for the corresponding squared masses outside the indicated masks. Each mass is the conserved incoming mass into the last unitary minus the squared mass of the computed coordinates. No omitted output value is needed.

Since the masks commute, the off-mask contributions are genuine disjoint blocks. Direct Cauchy–Schwarz gives
\[
\begin{aligned}
 E_B&=\delta_\phi(\sqrt{1-e}+\sqrt a)+a_{\bar A},\\
 E_C&=\delta_r\sqrt{1-e}+\delta_\phi\sqrt b+\sqrt{a_{\bar B}b_{\bar B}}.
\end{aligned}
\]
These bound the errors of \(\widehat B\) as an estimate of \(\langle\Phi,X\Phi\rangle\) and of \(\widehat C\) as an estimate of \(\langle R,X\Phi\rangle\). In particular, the cut correction outside \(B\) scales as the **product** of two off-mask norms, not one off-mask norm times a full state norm. Using arbitrary masks without checking the commutation would invalidate this bound. The quadratic residual costs at most \(e\).

We distinguish three guarantees:
* The corrected estimate \(\widehat B+2\operatorname{Re}\widehat C\) has error at most \(D=E_B+2E_C+e\).
* The computed retained-only estimate \(\widehat B/(1-e)\) has error at most \(D+|\widehat B+2\operatorname{Re}\widehat C-\widehat B/(1-e)|\).
* The **exact physical normalized rank-reduced state** has bias \(\langle\Phi,X\Phi\rangle/(1-e)\). Its bias differs from \(\beta\) by at most
\[
 2(|\widehat C|+E_C)+e+
 e\min\!\left(1,\frac{|\widehat B|+E_B}{1-e}\right).
\]
This last inequality uses only the cross error, the quadratic residual, and the normalization change. It does not charge \(E_B\) in full. Bias bounds are twice the corresponding probability bounds.

## 2. Constructing the certificates without any reference output

The prefix's real signed kernel \(H\) and weights \(p,q\) are obtained from the input matchings as in the [nonflat Gram analysis](FactorNonflatMatchingGram.md). On the balanced splits \((0,1)\) and \((0,2,4)\) into intact first-matching triples, respectively, let \(W\) be the written integer matrix of discarded feature vectors in the verifier. Their physical coordinates are \(P^{1/2}W\), where \(P=\operatorname{diag}(p)\). Exact elimination of \(W^TPW\) proves column independence. Subtract
\[
 D_0=W(W^TPW)^{-1}W^TPH
\]
from \(H\); the two coefficient matrices are \(H-D_0,D_0\). Their masses in the weighted norm are exactly \(1-e,e\), and their cross inner product is zero. The rank of \(P^{1/2}(H-D_0)Q^{1/2}\) is exactly \(N-\mathrm{columns}(W)\) because \(H,P,Q\) are invertible and the removed physical block is an orthogonal projector. The 15-wire discarded subspace was simplified to signed unit entries. The 18-wire proposal came from rounding two singular vectors in physical coordinates divided by \(\sqrt{p}\); no singular values or floating singular vectors are used by the verifier.

The routes propagate from these prefix coefficients and the remaining written gates. One route propagates the approximated retained state, and the other the approximated residual. At the first suffix bank strictly prune the residual route. At the last bank prune *both* independently. The masks are fixed before replay, and all masks in the last bank consist of whole XOR-paired slabs indexed by the bits above the target. Every clipped H is evaluated using a pruned integer Walsh butterfly: first transform the unconstrained low bits, then evaluate sums/differences on high bits recursively only for branches with a requested output. A final omitted coefficient is **never** evaluated before being masked. The auxiliary diagonal signs are \(\pm1\); applying them to retained coordinates is exact.

With fixed point \(2^{-21-\sigma/2}\) (\(\sigma\in\{0,1\}\) tracks odd Hadamard parity), the unnormalized integer bank output is scaled by \(2^{-21-(\sigma+n)/2}\) until the next rounding. A pruning error at a bank is the square root of the missing mass computed by unitarity; the subsequent rounding distance is the square root of the exact sum of squared integer remainders times that scale squared. Initial rounding error is at most \(2^{n/2}2^{-22}\). The sum of these local errors bounds \(\delta_\phi,\delta_r\) by unitarity and the triangle inequality. Every square root in the bound is rounded outwards to a dyadic via integer square comparison. There is no subtraction of approximate masses: the squared masses, overlaps and under-mask integer signed arithmetic are all exact. Each represented trajectory has norm below \(1+16\cdot 2^{n/2}2^{-22}<1.003\), since projection cannot increase norm. Partial integer butterflies magnify squared norm by at most \(2^n\), so all squared norms and sums of absolute products (by Cauchy–Schwarz) remain below \(2^{62}\) on the two inputs. NumPy int64 is safe for the accumulation. Generalizing this numerical proof to greater widths requires adjusting word size and scale.

## 3. Frozen physical results and end-to-end comparison

| Wires / banks | Rank (full) | Exact \(e\) | Norm-only \(2\sqrt e\) | Exact normalized state's bias bound (up) | Computed retained-only bias bound (up) |
|---|---:|---:|---:|---:|---:|
| 15 / 16 | 13 (16) | \(7/8192\) | 0.058464 | 0.045282373 | 0.049404625 |
| 18 / 10 | 6 (8) | \(595865833919709/156247754392950784\) | 0.123509 | 0.045404257 | 0.048259976 |

For 15 wires the residual's first suffix bank retains \(96/128\) slabs and loses squared mass \(0.000091552734375\); its final bank computes \(64/128\) slabs and the retained route computes \(127/128\). The exact early residual loss at 18 wires is about \(0.0001827970\), retaining \(255/256\) slabs, and the final residual/retained masks keep \(224/256\) and \(255/256\), respectively. Both early omissions have positive actual mass. The certified corrected-estimate errors are at most \(0.049083747\) and \(0.047406783\), respectively.

| Wires / banks | \(\widehat B/(1-e)\) | Observed abs. error of that estimate | Same-machine certificate + estimate | Uncompressed vector |
|---|---:|---:|---:|---:|
| 15 / 16 | 0.1131673140 | 0.0006969784 | 0.063 s | 0.033 s |
| 18 / 10 | 0.1529828897 | 0.0014667724 | 0.300 s | 0.181 s |

The numbers in the observed column use independent [exact dyadic outputs](FactorTiledSignedBuckets.md), not the inputs to either certificate. The corrected estimates have observed errors about \(0.0003761004\) and \(0.0006135794\). Timings are one-thread NumPy medians of three sequential runs and include matchings generation, the prefix and feature masses, exact replay of the written witnesses, all suffix work, and the bound. They exclude the earlier search for good balanced splits and the numerical discovery of the integer subspace hints. The baseline includes matchings generation and every original gate; the extra direct transforms and reference comparisons are not used in the estimator. The separate transform self-test checks 75 randomly pruned plans against a direct signed sum and is also excluded from those timings.

The observed small differences are not error bars. The certificate remains valid without the final answer or an untruncated simulation of the original state. Conversely both verification routes still use exponential-sized work arrays, many of the intermediate butterflies are full-width, the witness is tied to one boundary, and the readout bound need not transfer to another observable. On these instances the total work increases compared with the direct vector. The outcome is a strictly stronger readout-specific rank guarantee at a nonflat boundary, not an efficient general BQP simulation.

Run certificate-only mode with **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_paired_suffix_sectors.py**; add **--benchmark** for references and tests.
