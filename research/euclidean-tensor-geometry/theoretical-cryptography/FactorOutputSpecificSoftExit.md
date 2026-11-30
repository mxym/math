# Output-specific soft exits for a fixed \(X_6\) readout

A state-independent operator-norm deletion is demonstrably too
strong on the tested active parts of these full-angle CCZ echoes.
A different exact contrast test does succeed: it certifies the
change in this particular readout at this particular input,
rather than for every input vector. The price of finding and
certifying the exit is included below.

## 1. What the uniform operator test rejects

For the same six-layer matching family, fix the output \(X_6\)
before the final Hadamard, with zero-based wire indices.
Use Hermitian binary Pauli labels
\(P_{a,b}=i^{|a\wedge b|}X^aZ^b\). Conjugating a local label
by CCZ multiplies its matrix action by
\((-1)^{f(x)+f(x+a)}\), \(f(x)=x_1x_2x_3\). Taking the
eight-point Fourier expansion gives an exact small Pauli
table. Its nonzero Fourier labels \(v\) satisfy \(a\cdot v=0\),
so the phase adjustment from the Hermitian normal form is
real. The replay verifies the integer entries of this whole
local table directly. Hadamard and \(Z\) conjugations are exact
signed relabelings.

Consider either removing one candidate CCZ conjugation or
dropping all Pauli components that involve one named wire at
a layer boundary. Write the resulting difference as
\(\Delta O=\sum_P c_P P\). Then
\[
 \sqrt{\sum_P c_P^2}
       =\|\Delta O\|_{\rm HS}/\sqrt{2^n}
       \le \|\Delta O\|_{\mathrm{op}}
       \le \sum_P|c_P|.
\]
The upper bound would justify a deletion if it fits the
remaining error allowance; the lower can rule out a uniform
certificate at that allowance, not an input-specific one.
All coefficients and squared-bound comparisons are exact.

Run this backwards from the fixed observable with a cap of
200,000 Pauli terms, using the full \(0.05\) allowance.
The 9-wire trace completes. The 12/15/18/21/24-wire traces
reach the cap before the full propagation ends.
Across the complete trace and the verified prefixes, all
72 nontrivial CCZ changes and all 110 nonzero site tests
have normalized squared Frobenius lower bound greater than
\(0.05^2\). No positive allowance is spent. The smallest
encountered gate and site squared lower bounds are \(1/8\)
and \(1/16\), respectively. The exact commuting gates are
a separate hard-pruning matter. This is an obstruction to
the specified uniform deletion at these positions, not an
exhaustive statement about the larger circuits or about all
algorithms.

## 2. A signed contrast from two local activations

Instead consider the actual measured bias \(B(U)\) at
input \(|0^n\rangle\). Remove one diagonal CCZ from the
forward arm and the same gate from the inverse arm.
The two raw path descriptions can use the same Hadamard
variables and scale \(\Gamma\), since cutting this diagonal
phase introduces or removes no Hadamard variable. Their
Boolean phases differ by \(A+B\) modulo two, where \(A\)
and \(B\) are the two activation monomials on that common
cube. A missing or cancelling monomial needs no term.
The applicable case is checked from the actual two path
descriptions, including identical variable count and scale.

If the old sign is \((-1)^F\), the **difference** of
physical biases is exactly
\[
 \begin{split}
 B(U)-B(U')&=2\Gamma\mathbb E\,(-1)^F 1_{A\oplus B}\\
           &=2\Gamma\left(
              \mathbb E\,(-1)^F1_A+
              \mathbb E\,(-1)^F1_B-
              2\mathbb E\,(-1)^F1_{A\cap B}\right).
 \end{split}
\]
Pinning one of these activations or their intersection
sets the indicated path variables to one. Its exact
volume \(2^{-h}\), for \(h\) distinct pins, is included
before starting the signed contraction. Thus there are
at most three **restricted** charts and no uniform
operator deletion assumption. In the examples they pin
3, 3, and 6 variables. Coefficients, including the
negative overlap term, are retained. The vectorized
[support-normalized solver](FactorVectorizedSixLayerScaling.md)
certifies their signed sum to error \(0.005\) divided
among the charts.

If a computed \(\widehat\Delta\) has rigorous error
\(E_\Delta\), accept the rewritten circuit only when
\(|\widehat\Delta|+E_\Delta\le0.02\); the cheap
contraction of that circuit has its own allowance
\(0.03\). Their sum, using the actual certificates,
bounds the bias error against the original input
and readout. Conversely \(|\widehat\Delta|-E_\Delta>0.02\)
rejects that deletion at this budget. This is signed
observable dependence, not a pointwise bound on
the action of the dropped gate.

## 3. Four real \(X_6\) cases

First do the exact hard Pauli-type pruning. Examine the
first ten surviving CCZ positions in chronological
order, and order their candidate contractions by
predicted separator width, then total scope entries.
Test at most the first three strict structural
improvements, stopping after the first certified
deletion. The exact source reference is not used to
choose positions or to set any error budget.

| Width / depth | Original → clipped separator | Entries before → after | Certified total error upper | Hard state vector s | Full certified buckets s | Soft exit end-to-end s |
|---|---:|---:|---:|---:|---:|---:|
| 12 / 6 | 15 → 11 | 215,103 → 9,951 | 0.032799 | 0.001 | 0.386 | 4.453 |
| 15 / 6 | 18 → 12 | 963,223 → 15,999 | 0.033365 | 0.006 | 0.795 | 5.936 |
| 18 / 6 | 18 → 11 | 1,228,991 → 9,617 | 0.036557 | 0.037 | 0.793 | 6.803 |
| 24 / 6 | 21 → 14 | 14,338,327 → 99,031 | 0.039856 | 4.499 | 2.050 | 15.975 |

Entries count the sizes of all scopes in one lane of
the chosen contraction, not the peak number of retained
states. These are standard predetermined width fixtures
but \(X_6\) differs from the previous scaling readout
at 15, 18 and 24 wires. The exact accepted CCZ triples
in the four rows are \((7,5,4),(2,7,11),(10,17,9),
(17,3,18)\), respectively. The first structural choices
on 12 and 24 wires were proved to exceed the deletion
allowance by the lower contrast test. The reported
upper errors include the true-scale sign solver's
roundoff and quantization bounds, not a reference-derived
estimate. The corresponding independent certified
reference enclosures put actual errors below
\(0.004920,0.013564,0.010455,0.012719\).

The final clipped contraction does get smaller; in
this run its evaluation alone took about 0.004, 0.007,
0.005, 0.012 seconds in the four rows. The **whole**
soft procedure is slower, because selecting a candidate
and contracting the activation contrasts dominate.
For example the 24-wire candidate screen took about
5.81 seconds and the contrast certificates about
8.98 seconds. Both costs are in the end-to-end column.
These are measured diagnostics, not a general early
exit or asymptotic speedup.

## Replay

Run `python3 verify_factor_output_specific_soft_exit.py`
in normal mode with NumPy and the existing research
scripts. `--quick` runs only the 9-wire operator and
12-wire contrast cases. The exact local Pauli table,
80 independent truth-cube contrast identities, the
uniform-obstruction prefixes and the four certified
gate cases are checked. Both the operator obstruction
and the successful bias certificate are specific to
the stated circuits/positions. They do not justify
transferring this soft pruning to arbitrary deep
circuits.
