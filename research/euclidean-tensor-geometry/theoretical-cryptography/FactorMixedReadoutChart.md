# Mixed-basis middle chart for the true three-bank readout

The previous [exact readout pullback](FactorThreeBankReadoutCone.md) has eleven necessary wires, and a Pauli expansion of 880 / 664 terms on the two frozen circuits. Instead of pushing its Pauli list still farther or pruning more in the same basis, change the basis **at the middle cut**. The relevant distinction is five wires that a matrix element can flip, not eleven wires on which the observable depends.

This yields an exact physical estimator on both cases. On the 18-wire case it uses less time than the previous exact folded estimator; the 15-wire case does not show a useful gain. The new optional fine-sector pruning omits more sectors but is slower than the exact mixed chart in these runs.

## 1. The mixed basis and the cancelled bank

Let \(t\) be the readout wire, \(Q_u,Q_v\) the two three-wire projectors from the earlier notes, and \(O_0=X_t(I-2Q_uQ_v)\). Its nonzero computational matrix entries flip only wires in \(F\), where \(F\) is \(t\) and the four controls of \(Q_u,Q_v\). The two projector target wires themselves are **diagonal**. The same flip restriction holds for \(D_B O_0 D_B\), where \(B\) is the next bank backwards; only \(B\) triples meeting \(F\) matter.

At the previous cut the observable is \(O'=K_U D_B O_0 D_B K_U\); \(U\) is the eleven-wire support and \(K_U\) applies H there. Let \(L=H_{\bar F}\), on **every** wire outside \(F\). Then
\[
 L O' L = H_F D_B O_0 D_B H_F.
\]
Hadamards on the true spectators outside \(U\) commute with the entire inner operator and cancel; Hadamards on the other six active wires cancel the corresponding factors of \(K_U\). Thus in the new chart the observable is block diagonal in all \(n-5\) high-coordinate labels, with physical readout operating on blocks of 32 entries. This follows directly from absence of flips outside \(F\), not from any assumed approximate commutation.

Let \(\phi\) be the true state one forward global H and one diagonal bank \(D_A\) before that cut (after the fifth-to-last CCZ and before its following H). To prepare the input for \(L O' L\), compute
\[
       L D_A H^{\otimes n}\phi=(L D_A L)H_F\phi.
\]
This cancels the two appearances of the high-wire H. The conjugated \(A\) bank is a product of rank-one reflections, on disjoint triples. On rotated wires a reflecting factor is \(|-\rangle\); on others it is \(|1\rangle\). The code applies this exact reflection by a signed sum over the eligible \(2^j\) values followed by a binary-scaled update, or by a sign / controlled swap when \(j=0/1\). Contiguous layout choices used by the verifier put the five flip wires in the low bits and group remaining wires by the actual \(A\) triples to avoid unnecessary movement. The full plus input and earlier full H layers permit this static coordinate relabeling before any computation.

## 2. Evaluate the rotated readout with only one further H

As in the earlier folded readout, the base \(X_t\) term becomes \(Z_t\) times \(I-2P\) on the two neighboring controls of the \(B\) triple containing \(t\). Here \(P\) uses \(|-\rangle\) on those controls in \(F\) and \(|1\rangle\) on all other controls. This contribution is a difference of squared target norms, with a small projected correction in selected sectors.

For the \(Q_uQ_v\) piece, conjugate once more by \(R=H\) on its four controls. The projectors become diagonal output conditions; as \(F\) is those controls and \(t\),
\[
                 R D_B H_F=(R D_B R)H_t.
\]
The latter bank is a disjoint family of the same conditional reflections, within fixed high-coordinate sectors. The output conditions use just the two fixed high \(u,v\) bits and the low controls, and the target-flip pair dot is taken there. Thus the altered interval costs five single-wire H for its forward partial transform and only the target H for the correction. The previous folded route cost a whole global H there and seven single-wire H in the projected tail, besides its base. The new small reflections and sector compilation are included in costs. The representation still uses all \(2^n\) amplitudes in its earlier prefix.

Only binary64 rounding remains in exact mode. Each butterfly is treated as before; an eligible rank-one reflection is norm-preserving with its roundoff bounded by \(32u\) times the input norm, using at most eight signed values in its update (\(u=2^{-53}\)). The code upper-bounds the number of such reflections, charges the earlier norm/dot tolerance and a further four-way signed-sum guard. All binary scalings are exact at these exponents. The exact mode certificates are below \(3.686\cdot10^{-11}\) and \(2.915\cdot10^{-10}\). One hundred small independent controls compare the full mixed and pruned estimates with the other exact cutoff.

Optional pruning happens after the state is in the mixed chart, where the now finer sectors are genuinely invariant for the readout. The code bounds their omitted signed contribution by their squared mass, without renormalizing and without consulting the final answer. The finer chart omits 129/1024 and 1201/8192 sectors, respectively, with bias bounds \(0.049855587\) and \(0.049960852\). Their observed bias errors are about \(0.00144336\) and \(0.00017303\), separately measured against the frozen exact references.

## 3. Actual end-to-end comparisons

Fifteen one-thread timing rounds in rotated order, all including frozen matching generation, planning, transformations, contraction and numerical guarantee. The earlier folded and spectator methods have their existing optimizations. Independent exact-value comparison occurs after the timed code.

| Wires / banks | Mixed exact | Mixed pruned | Earlier folded exact | Earlier spectator prune | Earlier pruned two-bank |
|---|---:|---:|---:|---:|---:|
| 15 / 16 | 31.04 ms | 31.62 ms | 30.73 ms | 30.56 ms | 30.96 ms |
| 18 / 10 | 115.16 ms | 120.60 ms | 125.59 ms | 120.51 ms | 129.37 ms |

On 18 wires the mixed exact median was 8.3% below the earlier folded exact; the middle nine timing ranges were 111.92–119.98 ms and 118.80–131.85 ms. It also beat the previous approximate method's median, with substantial timing overlap. Pruning the finer sectors *within this chart* did not speed it up; sorting and address selection come after the changed forward transform and use part of the savings. This is a useful direction mainly because the coordinate change removes actual transformations on the dense middle array, not because the number of final sectors is larger. It supplies no worst-case improvement or generic simulation of BQP.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_mixed_readout_chart.py**. Add **--benchmark** for controls and reference timings.
