# Alternating Fourier frame: no global Hadamards in the fixed-circuit simulator

The [mixed terminal chart](FactorMixedReadoutChart.md) eliminated one forward global H by moving it into local conjugated reflections. For the frozen matching circuits one can use the underlying frame change **throughout**. This is an exact basis change, not a new complexity result: the estimator still stores an exponential-size vector. On both actual hard fixtures it gives a substantial constant-factor improvement over the full-vector and previously fastest exact readout implementations.

## 1. Algebra and physical readout

Write \(K=H^{\otimes n}\), and let \(D_j\) be the diagonal sign of the \(j\)-th CCZ matching in chronological order. The emitted circuit uses \(K D_j\) for each bank before the last. If \(\psi_j\) is the state before processing bank \(j\), maintain the vector
\[
                            f_j=K^{\,j\bmod 2}\psi_j .
\]
Since \(K^2=I\), the transformed update is
\[
 f_{j+1}=K^{\,j\bmod 2} D_j K^{\,j\bmod 2} f_j .
\]
At even \(j\) this is the original pointwise sign. At odd \(j\), each CCZ on its triple becomes
\[
                        I-2|---\rangle\langle---|.
\]
All factors on the named disjoint triples are independent. To apply one such reflection to an eight-cell block, form its signed sum \(s\) against the character of \(|---\rangle\), then change each cell by the corresponding signed \(s/4\). This uses two small passes over the block, not a global Fourier transform. As a crude arithmetic comparison, an odd bank costs at most \(2(n/3)2^n\) such scalar operations, and they occur only every other bank; the full Hadamard pass uses roughly \(n2^n\) adds/subtracts each bank. Data placement and memory are still relevant, so this arithmetic count alone is not a timing comparison.

Both frozen circuits have even total bank count. Their final frame is therefore \(K\), and the inherited \(D_{\rm last} X_t D_{\rm last}=X_t CZ_{ab}\) is represented by
\[
                         Z_t(I-2\Pi_{-}^{a}\Pi_-^{b}).
\]
It takes just the difference of squared target norms and a correction involving one selected two-control Walsh coefficient. The code also handles the opposite parity directly by a conditioned signed target flip. No reference bias or full original state trajectory enters the estimator.

The transported vector starts as unnormalized integer ones with common physical factor \(2^{-n/2}\). Every reflection is an orthogonal update in this scale; no premature renormalization is done. Basis permutations only relocate memory. We compare two layouts: (i) static original order and view-based disjoint slices; (ii) move the layout at odd banks to make the current matching triples consecutive, then carry that layout across the next bank without undoing it. Actual relocation and remapping of subsequent phase tables are included in the clock.

## 2. Numerical certificate

In binary64, each eight-cell update has local Euclidean error at most \(32u\) times the exact input norm (\(u=2^{-53}\)): the signed sum error is bounded by \(\gamma_7\) times the absolute input sum, where \(\gamma_k=ku/(1-ku)\); distributing and binary-scaling that error contributes at most \(2\gamma_7\) in relative norm, then the last additions give the remaining ordinary roundoff. The norm bound is valid for a full bank by summing squared errors over the disjoint blocks; it is charged separately for each actual reflection. No intermediate dyadic exponent on the verified instances approaches underflow or overflow. The terminal partial two-wire Walsh uses two add/subtract levels and binary powers only.

If \(r\) conjugated reflections occur, propagate a conservative vector error \(\gamma_{32r+4}\) in physical units. Add the worst sequential binary64 dot error for at most \(2^n\) terms, and a final finite signed-sum guard. All guards are computed as rational upper bounds independently of any exact answer. No comparison with the reference is needed in default mode.

The script tests 120 independent small controls in both parities against the untransformed vector, including one-triple controls. The two frozen estimates are \(0.1124703355930998\) and \(0.1515161173596595\), with certified bias bounds smaller than \(2.2580\cdot10^{-11}\) and \(1.75141\cdot10^{-10}\), respectively.

## 3. Full measured costs

Nineteen one-thread timing rounds in rotated order, including regenerated matching tables, any gate and layout construction, contractions and numerical guard. The exact baseline uses the allocation-reduced Walsh kernel and symmetric target half-dot; the other baseline is the prior best mixed-chart exact route. All exact-answer comparisons are after the timed segment.

| Wires / banks | Alternate frame, static | Alternate frame, changing layout | Prior mixed exact | Matched full vector |
|---|---:|---:|---:|---:|
| 15 / 16 | 25.21 ms | **23.51 ms** | 29.89 ms | 31.79 ms |
| 18 / 10 | 73.76 ms | **73.11 ms** | 106.82 ms | 138.10 ms |

For changing layout the middle-eleven ranges were \(21.79\)–\(24.38\) and \(69.62\)–\(75.00\) ms; for prior mixed exact they were \(28.01\)–\(32.17\) and \(105.72\)–\(109.09\) ms. The measured median reductions versus prior mixed exact are about 21% and 32% (about 26% and 47% versus the full vector). There are 35 and 24 conjugated reflections, with 7 and 4 physical memory-layout changes.

This is an exact dense-simulation optimization for alternating global-H/diagonal-triple layers and the stated elementary readout. It does not imply that the same gains extend to arbitrary gate schedules, that physical support is sparse, or that any exponential array has disappeared. It is distinct from low-rank or approximate state truncation.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_alternating_fourier_frame.py** for a reference-independent result. Add **--benchmark** for controls and end-to-end comparison.
