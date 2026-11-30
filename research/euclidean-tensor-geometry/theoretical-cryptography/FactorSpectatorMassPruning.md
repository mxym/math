# Adaptive spectator-sector pruning before the last active Hadamards

After [pulling the true readout back three banks](FactorThreeBankReadoutCone.md), its support is exactly eleven wires on each original frozen circuit. Instead of expanding this backwards observable again, use it to certify which **forward** work can be discarded. The mask is chosen from the actual input trajectory *before* doing the last active Hadamards on dropped blocks. In particular this is not retrospective truncation of amplitudes already evaluated, and it does not use the measured answer. The allowed \(0.05\) bias error makes this an approximation, unlike the previous exact physical contractions.

## 1. What can be pruned and when the loss is known

Write \(U\) for the eleven-wire support and \(S\) for its complement. Immediately at the current cutoff, the true readout is \(O_U\otimes I_S\) of operator norm one. Any computational-coordinate mask \(P_J\) keeping a subset \(J\) of whole spectator assignments commutes with this observable. If \(\psi=P_J\psi+(I-P_J)\psi\), then, **without renormalizing the retained vector**, the missing signed expectation is exactly
\[
 \langle (I-P_J)\psi,(O_U\otimes I_S)(I-P_J)\psi\rangle.
\]
Its absolute value is at most the **squared** discarded norm, not its square root. This only certifies this readout (or one with the same commuting mask).

The last forward transform before this cutoff consists of a full Hadamard and diagonal bank \(D\). The full H splits as \(K_U K_S\). For every spectator assignment \(j\), its squared mass after \(K_S\) is preserved by \(K_U\) and by \(D\), and the sector subspace is preserved too. Therefore the implementation:
1. Generates the frozen matching tables, puts \(U\) in the low bits and \(S\) in the high bits, and runs the earlier prefix in that layout. This is a wire relabeling; both the plus seed and full H are permutation-invariant.
2. Applies only \(K_S\) at the last forward full-H bank. Squares and sums the already available grouped rows. Sorts their masses and discards the largest number obeying the certified \(0.05\) budget.
3. Applies \(K_U\) and the next diagonal bank **only to the kept rows**. Applies the existing folded readout on these rows separately, exactly except for the earlier binary64 rounding guarantee.

The omitted rows never receive their active Hadamards or their subsequent physical readout contraction. The mask is adapted from real prefix probabilities, not selected using any omitted signed answer. This still needs the full array up to step 2 and does not remove exponential middle space. The threshold may decline to omit anything on a less favorable input.

## 2. Numerical guard and maximal mask cardinality

Use real binary64 butterflies on unnormalized integer-scaled data as in the preceding notes. At the weight computation the physical vector error is bounded by \(\gamma_h=hu/(1-hu)\), \(u=2^{-53}\), where \(h=(d-5)n+|S|\). Thus for any chosen union of sectors its computed mass differs from the exact one by at most
\[
  \gamma_h(2+\gamma_h)+\gamma_{2\cdot 2^n+2\cdot 2^{|S|}+2}(1+\gamma_h)^2 .
\]
This includes the norm discrepancy and all rounded squares, summations and the cumulative sum of the sorted weights. It holds simultaneously for every subset evaluated by this program, so using the approximate weights to select the mask causes no additional error. Its outward acceptance test uses rational operations on the actual binary64 subtotal and the analytic error bounds. The folded terminal arithmetic still has the previously proved rounding allowance on a contractive retained vector. The two error charges add.

Conversely the sum of the \(k+1\) smallest approximate masses minus the same outward guard is a **lower** bound on the mass of every actual choice of \(k+1\) spectator sectors. On these fixtures it proves the selected cardinality is maximal for the mass-only rule. It does not imply that the error of any larger mask must exceed \(0.05\): its signed omitted contribution could cancel.

| Wires / banks | Omitted spectator blocks | Certified bias error (up) | Every next larger omission has mass at least | Observed bias difference |
|---|---:|---:|---:|---:|
| 15 / 16 | 1 / 16 | 0.0384595622 | 0.0822095933 | 0.0015879726 |
| 18 / 10 | 16 / 128 | 0.0477947613 | 0.0512033328 | 0.0009659207 |

The observed differences use independent frozen exact answers only in benchmark mode, not as bounds. The certificate estimates themselves are \(0.1140583082119286\) and \(0.1505501966389886\). Forty small independent controls compare the relocated full route, the masked route, and the original exact forward layout; 37 have strict nonempty pruning.

## 3. What actually saved time

Nineteen timing rounds, rotating execution order with one BLAS/OMP thread. The relocated exact comparator has the **same** gate layout and uses the same folded tail but does all final forward H work, without mass selection; it isolates the cost of pruning from any layout changes. The other comparators are the preceding three-bank folded and two-bank pruned implementations. Each timed route includes generation of the matching tables, transformations or masks, contraction and its numerical guarantee.

| Wires / banks | Spectator pruning | Same layout, no pruning | Prior folded three-bank | Prior pruned two-bank |
|---|---:|---:|---:|---:|
| 15 / 16 | 30.76 ms | 29.96 ms | 30.05 ms | 29.83 ms |
| 18 / 10 | 117.98 ms | 121.07 ms | 119.29 ms | 129.72 ms |

The 18-wire pruning saved 4.45 ms in the median paired comparison against the exact relocated layout, winning 12 of 19 rounds; the middle-eleven timing ranges overlap. This is a real work omission and modest observed cost evidence, not a stable large speedup. It did not make the 15-wire case faster. The sacrificed sector fraction is only \(6.25\%\) and \(12.5\%\), and one bank plus the tail is all that uses it here. A much larger gain would require selecting more sectors by a valid **signed** estimator rather than charging their full mass, or avoiding earlier full transforms; neither is shown.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_spectator_mass_pruning.py**. Add **--benchmark** for controls and end-to-end timings.
