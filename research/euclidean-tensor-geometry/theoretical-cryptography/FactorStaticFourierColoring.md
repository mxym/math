# A static per-wire Fourier coloring of the two fixed words

The two actual frozen schedules have a checkable whole-word simplification not requiring a smaller state subspace. Color each physical wire with a bit $h_i$, where no triple of any of the three matchings is monochromatic. Conjugate the **entire** alternating Fourier frame by $H$ just on the color-one wires, leaving the measured wire color zero. This is different from doing a terminal partial Fourier change: the same chart applies to every gate in the word.

On both actual gate tables this reduces the number of physical state entries visited by the chosen prefix kernels by almost 30 percent, and the stored binary64 prefix amplitudes are exact. The paired end-to-end timings, however, **did not reliably meet the predeclared 10 percent improvement on both** versus the faster same-backend baseline. The state vector is still of size $2^n$. This is a fixed-word simplification, not a claimed robust speedup or a general simulation result.

## Gate-only condition and exact correspondence

In the alternating frame the physical state before the even-depth $Z_t$ readout is reached by alternating diagonal Z-axis CCZ banks and reflected X-axis CCZ banks. For a gate on triple $G$, after the additional fixed partial Fourier change:
- A site is an X-basis negative control if its color is one in a Z bank, or zero in an X bank. Call its set $F\subset G$.
- The remaining sites $C=G\setminus F$ are computational-one controls.
- The reflection touches only amplitudes for which all sites in $C$ are one. On each such fiber with $F$ varying, it is $I-2|-\cdots-\rangle\langle-\cdots-|$.

The color condition makes $|F|=1$ or $2$ for every gate. A one-X controlled gate is an exact swap on that wire whenever the other two controls are one (a computational Toffoli). With two X controls the kernel is just a four-entry rank-one reflection with dyadic multiplier $1/2$. On the raw uncolored frame the analogous reflected gate consumes eight entries, and a computational gate flips sign on one entry. This changes which amplitudes are visited, not just their ordering. There are $2^{n-3}$ distinct outside assignments to a triple, so the exact touched-entry count is $2^{n-3}2^{|F|}$ per gate of the new word. Color feasibility is checked solely from the given triple list. The verifier uses exact propagation/backtracking for the not-all-equal clauses, fixes $h_t=0$, and declines if the conditions cannot be met. This is not a polynomial-time guarantee for finding such a coloring in arbitrary sizes.

The initial state in the static chart has amplitude one on labels whose color-one bits are all zero and zero elsewhere, up to a common normalization $2^{-(n-|h|)/2}$. There is no floating square-root setup. The final bank is X type since the depth is even. Only the gate through $t$ matters. Since $t$ is still a reflected axis in this chart, its action conjugates the readout to $Z_t(I-2P_{\rm rest})$, with $P_{\rm rest}$ the two other one-site control projectors of that gate. Evaluate this readout with a conditional sum of squares along the one or two remaining X directions, or just the diagonal sector when there are none. The other last-bank gates are disjoint and commute with the readout, so they are not run. Both baseline and mixed chart use this same convention.

## Precision check before state evaluation

Each $k$-X local reflection has dyadic denominator exponent at most $\max(0,k-1)$. Let $q$ be its cumulative bound over the prefix gates in the chosen frame. Their exact state amplitudes in the integer-seeded convention are multiples of $2^{-q}$, and unitarity bounds each in magnitude by $2^{(n-|h|)/2}$. A signed temporary sum uses at most eight entries. Consequently the conservative test
\[
 q+\lceil(n-|h|)/2\rceil+4\le 52
\]
guarantees that each prefix operation in the implementation is exact in binary64, not just that it happens to match a reference. On the frozen pair this test passes by a clear margin in the mixed chart. It does not pass for their full-X reflected baseline.

For completeness, the verifier's bias error allowance $2^{-25}$ is valid for any mode used here ($n\le18$, at most 120 prefix gates), even without the exactness test. Let $u=2^{-53}$ and $\gamma_j=ju/(1-ju)$. A pairwise signed sum of up to eight inputs has error at most $\gamma_3$ times its unsigned sum. In a reflection this gives an $\ell_2$ perturbation bounded by $2\gamma_3$ times the input norm before the final additive rounding, because the rank-one update multiplier is $2/2^k$. Conservatively, one complete local update incurs at most $32u$ in operator-norm-scaled state error. Exact sign changes and swaps are lossless. Telescoping gives total relative state error at most $g=\gamma_{32G}$ for $G$ prefix gates, and the exact norm-one observable is affected by at most $g(2+g)$. The terminal evaluator uses norm-square sums and disjoint signed projections of up to four amplitudes: their signed-rounding norm error is bounded by $\gamma_3$ times the corresponding unnormalized projection scale, and each positive sum has at most $2^n$ products. Applying the same summation bound to the two base terms, the two weighted correction terms, and their final differences gives terminal arithmetic error at most $16\gamma_{2^n+32}(1+g)^2$ after normalization. The sum of these two bounds is below $2^{-25}$ in the supported range. No final result or exact reference is needed for the certificate.

## Actual preflight and paired timing

The gate-only coloring finds integer masks 23816 and 233524 (least-significant bit is physical wire zero). The prefix bounds and actual distinct-per-gate state-access counts are:

| Width / depth | Baseline dyadic $q$ | Colored dyadic $q$ | Direct uncolored prefix entries touched | Colored prefix entries touched |
|---|---:|---:|---:|---:|
| 15 / 16 | 70 | 36 | 1,310,720 | 909,312 |
| 18 / 10 | 48 | 25 | 7,274,496 | 5,177,344 |

The predeclared full-run thresholds were certified physical bias error at most $.05$ and at least 10 percent median runtime reduction on both cases. The count improvement permitted testing. The numerical results are $0.11247033559310646$ and $0.15151611735962112$, with the absolute bound above. For the runtime comparison every run got the same supplied gate table and independently assembled all basis, phase, or mask plans, allocated and initialized the full array, ran the prefix and terminal processing, and computed the exactness check. All used the same Node backend and the same fiber/address implementation. Two uncolored competitors used either sign flips directly or a cached fused sign array for each even bank; the former was consistently faster here. For the three pinned independent process sessions below, each mode was warmed equally, then 27 stride-rotated paired runs were timed. The readout/reference comparisons occurred outside the measured call, matching use where the bias is not yet known.

| Fixture | Direct uncolored medians, ms | Static colored medians, ms | Speed reduction range |
|---|---|---|---:|
| 15 / 16 | 1.494, 1.453, 1.442 | 1.359, 1.358, 1.313 | 6.5–9.1% |
| 18 / 10 | 8.942, 8.641, 8.764 | 8.207, 7.815, 7.753 | 8.2–11.5% |

Visiting fewer entries is not the same as getting a proportional speed gain. Index generation per fixed-size outside fiber, small kernels and planning remain. There is no reliable simultaneous pass of the runtime gate, nor a reduction of peak exponential allocated-state capacity. We stop this variant rather than claim the touching ratio as an end-to-end result.

Run **node verify_factor_static_fourier_coloring.js** for the independent exact integer original-frame checks on 48 small circuits, both real gate tables, and the certified outputs. Use **taskset -c 8 node verify_factor_static_fourier_coloring.js --benchmark** (or another permitted CPU) for the fully counted comparison. The exact frozen references serve only as after-the-fact checks. This does not extend to arbitrary BQP circuits, supply an output estimator without exponential state arrays, or settle P vs BQP.
