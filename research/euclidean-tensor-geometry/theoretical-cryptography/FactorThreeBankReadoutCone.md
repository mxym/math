# One earlier exact readout cut: minimum eleven-wire support and folded control transforms

This extends the [two-bank readout cone](FactorTwoBankReadoutCone.md) on the exact same original 15-wire/16-bank and 18-wire/10-bank circuits. We can pull the readout through another full bank without physical approximation. Its minimum wire support rises from seven to **eleven** in both fixtures; a Pauli expansion has **880 / 664** terms. The tensor-factor form avoids expanding those terms. The additional performance gain on 18 wires is small, and no robust gain on 15 wires was observed.

## 1. Keep only the bank reflections capable of changing the readout

At the old cutoff the observable is
\[
 O=X_t(I-2Q_uQ_v),
\]
with \(Q_w\) the three-wire projector from the earlier note. If \(w\) has controls \(a,b\) in its preceding \(C\) triple, its computational-basis expansion is
\[
 Q_w=\tfrac12 I-\tfrac14 Z_w(I+X_a+X_b-X_aX_b).
\]
Let \(F\) be the five wires consisting of \(t\) and the four controls of \(u,v\). The \(u,v\) wires are not flipped by any matrix element of \(O\). In the next earlier diagonal bank \(B\), only triples meeting \(F\) can affect \(D_B O D_B\): a diagonal phase on any other wires has the same value at the two endpoints of each nonzero entry. Let \(U\) be the old seven wires plus all wires in the relevant \(B\) triples. For either frozen case there are just three such triples and \(U\) has size eleven. The next earlier observable is exactly
\[
 K_U D_B^{\rm rel} O D_B^{\rm rel} K_U,
\]
where \(K_U\) is H on \(U\) only. Thus a direct sliced implementation removes \(n-11\) primitive butterflies but still evaluates every spectator assignment; it does not shorten the state vector.

This wire count really is minimal. For any flip \(f\) containing \(t\) and an arbitrary subset of the four controls, the old entry \(O_{x+f,x}\) is nonzero. The two \(Q\) coefficients are nonzero for every fixed value of the corresponding \(u,v\) bits; for the empty control flip the extra identity gives a nonzero coefficient as well. Hence every wire in \(F\) is necessary. For \(u,v\), the absolute coefficients for \(f=t\) vary with the bit, which diagonal conjugation cannot remove. For any of the four added wires \(e\), choose a flip meeting its relevant \(B\) triple in exactly one member of \(F\) (use \(t\) there if present) and no other bit of that triple. The bank derivative on that triple is the product of the two unflipped bits, including \(e\); setting the other to one makes the sign change on toggling \(e\). Matching triples are disjoint, so another gate cannot cancel that dependence. All eleven wires remain necessary under the final product of local Hadamards.

The script verifies the obstruction independently by building only the 16 possible flip rows on \(U\), with integer entries scaled by 8, and searching for a flip or nonconstant single-bit dependence witness. Walsh-transforming each row gives the fixed-flip Pauli coefficients; the final H swaps their labels without changing support counts. The earlier seven-wire expression has 25 terms. The expanded row oracle reports 880 terms at 15 wires and 664 at 18; these counts refer to the usual Pauli word basis (unique coefficients there), not to all factored expressions.

## 2. Fold the four control Hadamards through the bank

For a fast contraction, evaluate the base and the projected piece separately on the exact state at the new cutoff. The base \(X_t\) conjugated backwards through the \(B\) triple containing \(t\) has form \(Z_t(I-2\Pi_-^r\Pi_-^s)\) on just that triple's two controls \(r,s\). Its projected part needs only one two-bit Walsh coefficient, followed by a difference of squared norms for the two target values.

For the \(Q_uQ_v\) correction, let \(R\) be H on their four controls. Then \(R Q_uQ_vR\) is precisely the pair of diagonal conditions described in the earlier note. Rather than apply \(K_U\), then the signed bank and then \(R\), fuse
\[
 R D_B^{\rm rel} K_U = (R D_B^{\rm rel} R) K_{U\setminus \mathrm{controls}} .
\]
For any relevant \(B\) triple the conjugated reflection is \(I-2|\chi\rangle\langle\chi|\) on its three wires. On each control that overlaps \(R\), \(|\chi\rangle\) has the state \(|-\rangle\); on the other wires it has \(|1\rangle\). Therefore:
* Zero overlaps: apply a single sign on the matching row pattern.
* One overlap: route a controlled swap, as \(I-2|-\rangle\langle-|=X\).
* Two overlaps: do a conditional rank-one update on a four-value real block, using their signed sum and an exact binary half-scale.

On the actual fixtures no reflection has three overlaps. This replaces the two appearances of the four control Hadamards by at most two genuine rank-one block updates and just seven primitive Hadamards on the other active wires. The remaining correction is an \(X_t\) dot restricted to the two diagonal conditions. It keeps the true physical normalization.

With binary64 the additions in an eligible reflection on at most eight local entries give an error of at most \(2\gamma_7\) in Euclidean norm relative to the input to that block, for the computed rank-one correction. Here \(\gamma_j=ju/(1-ju)\) and \(u=2^{-53}\). The final rounded subtraction adds at most \(u(1+2\gamma_7)\); \(32u\) bounds their combined effect. Treat a genuine reflection as 32 roundoff steps conservatively. The real range is normal throughout; binary rescalings introduce no rounding. Signs and swaps are exact. Applying the earlier shape-independent dot bound to the three resulting terms gives error bounds below \(3.667\cdot10^{-11}\) and \(2.913\cdot10^{-10}\) for the two folded outputs. No final answer participates in those bounds. One hundred small control circuits compare these routes, the former cutoff, and a direct vector.

## 3. Cost at the new boundary

Nineteen matching-order-rotated timings per method, one BLAS/OMP thread, including generation of the frozen matchings, forward phase compilation, support/gate selection, numeric contraction and the respective bias error bound. Exact-reference comparisons and the independent support census are outside these timings. All routes use the same allocation-reduced Hadamard kernel and the two-bank comparator is the already locally pruned one, not a superseded dense terminal path.

| Wires / banks | Sliced third bank | Folded third bank | Pruned two banks | Matched full vector |
|---|---:|---:|---:|---:|
| 15 / 16 | 33.99 ms | 32.22 ms | 32.66 ms | 34.05 ms |
| 18 / 10 | 126.59 ms | 123.07 ms | 130.20 ms | 146.93 ms |

At 18 wires the folded method won 14 of 19 same-round pairs against the two-bank route; the paired median difference was 4.11 ms and the middle eleven timing ranges overlap. This is modest observed evidence, not a robust speedup of the size of the previous two-bank gain. At 15 wires the folded route won only 9 of 19 rounds, with a negative paired median saving; it does not establish an improvement. Deferring the \(t,u,v\) Fourier rows into finer address gathers also failed to give consistent additional savings in a separate trial.

The third cut is exact, but it has spread beyond a low-width Pauli description and still uses the exponential-size prefix. The scope of the support lower result is tensor identity on individual wires at this cutoff, not a lower bound on other charts or conditional contractions. Further gains are better sought in a different, input/readout-directed mechanism than extending an explicit Pauli expansion into more banks.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_three_bank_readout_cone.py**; add **--benchmark** for controls and matched timings.
