# Rank-one readout witnesses via a single controlled terminal channel

On both frozen nonflat CCZ/H matching circuits (15 wires / 16 banks and 18 wires / 10 banks), a **Schmidt-rank-one** trial state immediately after the second CCZ bank matches the original *specified output bias* within \(0.05\). The certified upper bounds are \(0.048900204\) and \(0.040842947\). The two spatial splits are unchanged from the [balanced nonflat Gram analysis](FactorNonflatMatchingGram.md).

This is not a low-rank approximation in physical state norm, a statement about other readouts, or a faster simulation. The trial is product only across the specified bipartition, not across individual wires. The certificate deliberately computes a partial readout of the real suffix on **both** retained and removed components; it does not assert the removed component is negligible in a different continuation.

## 1. Compile the terminal probability rather than the whole output state

Let \(t\) be the output wire. The suffix's terminal block is a full layer of Hadamards, the last diagonal CCZ matching, then a Hadamard on \(t\) and \(Z_t\) readout. Write \(x\) for the bits on all other wires after their Hadamards. The last CCZ containing \(t\) has two controls \(u,v\), and its entire diagonal bank on the target is
\[
 D(x)=s(x) Z_t^{x_u x_v},\qquad H_t D(x)H_t=s(x) X_t^{x_u x_v}.
\]
Here \(s(x)=\pm1\) is independent of \(t\). Thus reaching final outcome \(t=0\) takes exactly one of the two **partial** Fourier values on the other wires, from incoming target bit \(t=x_ux_v\). None of the other terminal readout channel is necessary, and the common sign \(s(x)\) can be dropped inside any squared norm at that channel. The algebra also holds for a real diagonal sign phase beyond a matching, with \(x_ux_v\) replaced by the XOR derivative of the Boolean phase in bit \(t\); this does not imply that the resulting output mask is inexpensive to compile or evaluate.

The code places \(u,v\) in the high two positions of the partial transform. It requests their three non-\(11\) slabs on one target slice and the single \(11\) slab on the other, via pruned integer Walsh butterflies. It never forms the amplitudes for the \(t=1\) terminal outcome. The test mode checks the routed expression on 100 random small integer cases against a direct full Walsh, true sign and single-target H. These controls are separate from the frozen-instance certificate. The method differs from the [paired-output bound](FactorPairedSuffixSectors.md): it computes one complete readout channel of the two *approximated routes* rather than leaving a cross-term complement amongst the terminal pairs.

## 2. Certify two trajectories without using either exact output

From the feature kernel \(H\), compute a weighted orthogonal projection onto a written integer line \(w\) in the left feature basis:
\[
 U_{uv}=w_u\frac{\sum_i p_iw_i H_{iv}}{\sum_i p_iw_i^2},\qquad V=H-U .
\]
The actual kernel into the orthonormal class bases has weighting \(P^{1/2}\) and \(Q^{1/2}\), as in the Gram analysis. The coefficients therefore describe an orthogonal physical decomposition \(\psi=\phi+r\) at the cut, with \(\|\phi\|^2=1-e,\ \|r\|^2=e\). The checker verifies the projection in rational arithmetic, the line and retained matrix are nonzero, and the retained coefficient matrix \(U\) has rank one. The two written directions were suggested by the leading singular vector, rounded in the unweighted left coordinates; the checker does not perform numerical optimization or trust that suggestion's quality.

Use the same integer fixed-point Walsh arithmetic and upward dyadic bounds as in the [paired-output witness](FactorPairedSuffixSectors.md). Strictly prune one predetermined slab on the residual's first suffix bank and charge the square root of its omitted squared norm. The mass is recovered from the incoming norm and computed amplitudes; the pruned slab is not computed. The represented residual thereafter follows the original gates with bounded local rounding. The retained route also has bounded rounding; neither route constructs the other measurement channel at the last bank. Both early residual omissions have strictly positive exact mass.

Let the computed retained and residual channel vectors be \(f',r'\), in the common sign-free coordinates. Their errors relative to the true channel vectors, in Euclidean norm, are bounded by \(\delta_\phi,\delta_r\) from unitarity for the intervening gates and contractivity of the channel projection. Set \(z'=f'+r'\), with computed biases
\[
 b'=2\|z'\|^2-1,\qquad q'=\frac{2\|f'\|^2}{1-e}-1.
\]
The true original bias differs from \(b'\) by at most \(E_\psi=2(\delta_\phi+\delta_r)(2\|z'\|+\delta_\phi+\delta_r)\). The true normalized trial bias differs from \(q'\) by at most \(E_\phi=2\delta_\phi(2\|f'\|+\delta_\phi)/(1-e)\). Both follow by expanding the squared norm and using Cauchy–Schwarz. It follows that the **true normalized trial** and original biases differ by at most \(|b'-q'|+E_\psi+E_\phi\); the **computed trial** estimate itself differs by at most \(|b'-q'|+E_\psi\). The probability bounds are half these bias bounds. The sum \(z'\) fits in the integer norm accumulator: before the final projection its scaled norm is at most \(\sqrt2+2\cdot16\cdot 2^{n/2-22}\) by orthogonality at the cut and the nonexpansive pruning and fixed-point rounding along the two routes. Combining its squared norm bound with the final \((n-1)\)-bit Walsh scale keeps every integer sum of squares below \(2^{62}\) for the tested \(n,d\).

## 3. Same-instance checks and cost

| Wires / banks | Exact cut loss \(e\) (approx.) | Norm-only \(2\sqrt e\) | True normalized trial bias-error bound (up) | Computed trial bias-error bound (up) |
|---|---:|---:|---:|---:|
| 15 / 16 | 0.156652210 | 0.7916 | 0.048900204 | 0.047861973 |
| 18 / 10 | 0.126440360 | 0.7112 | 0.040842947 | 0.038821889 |

The exact losses are \(2382671518439/15209945149440\) and \(486848136331/3850417201664\). The early pruned residual masses are about \(3.91851\cdot10^{-5}\) and \(1.00776\cdot10^{-5}\), respectively. There is no use of the frozen answers during generation of the certified interval.

| Wires / banks | Original estimate \(b'\) / trial estimate \(q'\) | Observed error \(b'\) / \(q'\) | Certificate + estimates | Uncompressed state vector |
|---|---:|---:|---:|---:|
| 15 / 16 | 0.113183713 / 0.140387045 | 0.000713377 / 0.027916710 | 0.063 s | 0.031 s |
| 18 / 10 | 0.151594756 / 0.177007951 | 0.000078638 / 0.025491834 | 0.306 s | 0.171 s |

The observed errors are against [independently obtained exact dyadic originals](FactorTiledSignedBuckets.md), not estimates of the error on an arbitrary observable or data used to certify the trial. The times are representative same-machine one-thread medians of three sequential executions, including matching generation, prefix construction, checking the supplied integer line, both partial suffix routes and verification. The original line-discovery and separate transform self-test are not timed. Most middle layers in both branches still require full arrays; they dominate the runs, which are slower than the baseline. Nothing here bounds how many other cuts could use a similarly low-rank trial, how to find the appropriate trials efficiently, or how to certify any such trials without dense intermediate cost.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_controlled_readout_channel.py**. Add **--benchmark** only for random controls, original exact answers and direct state-vector timings.
