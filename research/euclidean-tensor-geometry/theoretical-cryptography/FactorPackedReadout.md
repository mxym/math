# Fusing the two rank-one certificate routes with exact packed arithmetic

This is a cost revision of the [controlled readout certificate](FactorControlledReadoutChannel.md), on the same two frozen nonflat circuits. The balanced cuts and rank-one integer lines are unchanged. The verifier still refuses to use an original final answer or an uncompressed original trajectory. It now shares both middle Walsh butterflies and terminal readout routing between the two fixed-point trajectories. It is faster than the preceding **certifier**, but neither instance beats a comparably tuned direct state vector.

## 1. Two signed lanes with exact linear transport

Store signed integer amplitudes \(a,b\) of the retained and residual routes in one unsigned 64-bit word
\[
 z = a+2^{32}b \pmod {2^{64}}.
\]
For any linear combination of words with integer coefficients, this identity persists under addition, subtraction and sign changes. In particular a whole unnormalized Walsh butterfly is transported in one unsigned array. Recover \(a\) by taking the signed low 32 bits; recover \(b\) by taking the signed high 32 bits and **adding one when \(a<0\)**. The correction is needed because the low negative integer borrowed from the high field. This works only if both true signed lanes remain in range. Quantization to a smaller scale is not a linear operation: the code extracts and rounds the two lanes separately at each bank, then packs them again.

The range check is not based on guessed hardware wraparound. Each trajectory has initial physical norm \(\sqrt{1-e}\) or \(\sqrt e\). Initial and subsequent roundings increase it by no more than \(2^{n/2-23}\) each, and every actual stage, including the first residual prune, is nonexpansive before rounding. Write \(\sigma\in\{0,1\}\) for the pending parity of the \(2^{-22-\sigma/2}\) fixed-point scale. During any intermediate unnormalized Walsh butterfly a lane coordinate is bounded in absolute value by
\[
 \left(\max(\sqrt e,\sqrt{1-e})+d\,2^{n/2-23}\right)2^{22+(\sigma+n)/2}.
\]
The verifier checks this is below \(2^{31}-512\) at every reachable parity; the margin covers the largest rounding offset. Addition/subtraction on \(\mathtt{uint64}\) are then the desired operations modulo \(2^{64}\). The final sign-free controlled channel is also integer-linear before unpacking; both routes reuse the gather plan and exactly the same pruned butterfly. The int64 accumulation check for the squared norm of their sum uses the triangle bound \(\sqrt{2}+2d\,2^{n/2-23}\). One hundred random small signed packed transforms and signed-word-edge examples are checked against a direct signed sum in benchmark mode.

The first suffix bank still runs as two separate paths because the residual omits one slab while the trial does not. This omission is strict and has exact positive mass. Its local round and lost norm terms use the earlier detailed replay. For later non-pruned middle banks the bound charges the uniform fixed-point rounding allowance for the new scale, with no full-vector norm scan. Increasing the working precision from 21 to 22 bits covers this more conservative accounting. The original and rank-one bias bounds then follow verbatim from the controlled-channel proof.

## 2. Exact common-denominator prefix

Let \(p_u=\hat p_u/P_0\) and \(q_v=\hat q_v/Q_0\) be the feature histograms and normalized masses from the prior analysis. Instead of constructing per-entry rational rounded trial amplitudes, form
\[
 S=\sum_u\hat p_u w_u^2,\qquad
 t_v=\sum_u\hat p_u w_u H_{uv}.
\]
The projected/removed signs and weights have numerators \(w_u t_v\) and \(S H_{uv}-w_u t_v\) over the single denominator \(S\). Weighted orthogonality is checked on each column; the exact retained mass is \(\sum_v\hat q_v t_v^2/(S P_0Q_0)\). The coefficients and the original triple magnitudes give a shared fixed-point lookup table; integer division with half-unit rounding is exact and needs no per-amplitude rational operations. The same actual matchings and data construction are included in the clock.

## 3. Bottleneck and matched same-machine costs

One-thread NumPy, seven timings per method in rotated order. The tuned direct baseline uses precisely the same allocation-reduced butterfly (one temporary half-lane and in-place \(\mathtt{add}\)/\(\mathtt{subtract}\) outputs) and defers the global power of two to the final bias. Its outputs agree with the independently known dyadics to \(10^{-12}\). Reporting only the older direct baseline would make the 18-wire result look misleadingly competitive or faster. All timing includes regenerating the frozen matchings, constructing plans and feature tables, tested execution and scalar checks; the separate small transform tests and original discovery of the written rank-one line are excluded.

| Wires / banks | Packed certificate | Earlier two-route certificate | Tuned direct vector | Prior direct vector | Packed certified trial bias error (up) |
|---|---:|---:|---:|---:|---:|
| 15 / 16 | 41.0 ms | 67.3 ms | 32.7 ms | 34.2 ms | 0.048300762 |
| 18 / 10 | 199.7 ms | 358.8 ms | 164.5 ms | 210.8 ms | 0.039416416 |

Medians of individual packed stages (their sum need not equal total median):

| Wires / banks | Input + prefix | First strict bank | Shared middle | Shared terminal channel | Final scalar check |
|---|---:|---:|---:|---:|---:|
| 15 / 16 | 20.8 ms | 3.0 ms | 14.9 ms | 1.4 ms | 0.1 ms |
| 18 / 10 | 68.9 ms | 33.6 ms | 78.9 ms | 17.7 ms | 0.4 ms |

An initial profiling pass on the earlier unshared verifier spent about \(32/172\) ms in the two middle routes and \(2/22\) ms at the terminal channel, respectively. Thus a terminal-only optimization was not a plausible large end-to-end saving. The packed physical estimates \(0.1403815655\) and \(0.1770056649\) have independently **observed**, not certified by these numbers alone, errors \(0.0279112299\) and \(0.0254895476\). The two certified bounds in the table apply to the exact normalized trial states, not those observed differences.

The certificate now costs less, but still does not produce a speedup or reduce the exponential-size arrays in these tests. Packing the second trajectory into unused integer bits amortizes a constant, not exponent or circuit entropy. The strongest fair comparator uses the same fast butterfly on a single trajectory with no residual bookkeeping.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_packed_readout.py** for certificate-only; add **--benchmark** for controls, comparisons and timings.
