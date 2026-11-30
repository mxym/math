# Two global Hadamard banks eliminated for the actual readout

A readout-specific update on the original 15-wire/16-bank and 18-wire/10-bank circuits. Instead of evolving a state through the last **two** full Hadamard layers, compile the target observable back to a product of two small projectors and one target flip. This incurs no physical approximation; only floating-point error, bounded independently of either reference answer. On 18 wires the end-to-end replay is modestly faster than a direct vector using the same butterfly kernel. No robust speedup was seen on 15 wires. Arrays before the new cutoff are still full-size.

This is distinct from the [rank-one controlled terminal certificate](FactorControlledReadoutChannel.md): there is one true input trajectory and no cut-state approximation or residual replay. It follows naturally after the [uniform period-operator test](FactorPeriodOperatorSchmidt.md), which gave no useful operator compression for arbitrary inputs and outputs.

## 1. Compile the observable from the last two matching colours

Let \(t\) be the measured wire and \((t,u,v)\) its triple in the last CCZ bank \(A\); let \(C\) denote the immediately preceding CCZ bank. The last single-wire H means the actual readout just before it is \(X_t\). In particular
\[
 D_A X_t D_A=X_t\,CZ_{uv}.
\]
A full Hadamard in the preceding step maps this to \(Z_t(I-2\Pi_-^u\Pi_-^v)\), where \(\Pi_-^x=|-\rangle\langle-|_x\). On both frozen circuits the \(C\)-bank triples containing \(u,v\) are disjoint, and \(t\) belongs to neither. This seven-wire condition is checked directly from the gate list. Other gates either commute with the two projectors by disjointness or commute with \(Z_t\). Thus after conjugation through \(D_C\) and the **next full H backward**, the observable is exactly
\[
                         X_t\,(I-2 Q_u Q_v).
\]
For \(w=u\) or \(v\), write \((w,a,b)\) for its triple in \(C\). The projector is
\[
 Q_w=|1\rangle\langle1|_w\otimes (I-\Pi_-^a\Pi_-^b)
        + |0\rangle\langle0|_w\otimes \Pi_-^a\Pi_-^b .
\]
Indeed before the second H, \(D_C\) flips \(|-\rangle_w\) to \(|+\rangle_w\) exactly when both controls \(a,b\) are 1. Apply H on the three wires and obtain the formula. The two \(Q_w\)'s and \(X_t\) commute. Stop the forward trajectory **immediately after the third-to-last CCZ bank**, without its following full H. For that physical state \(\psi\), the final bias equals
\[
 \langle\psi,X_t\psi\rangle-2\langle Q_uQ_v\psi,X_t Q_uQ_v\psi\rangle .
\]
There is no other dependence on the missing tail gates.

## 2. Two ways to compute the projector channel

After an H only on the two controls, \(Q_w\) is the diagonal condition \(x_w=1\oplus(x_ax_b)\). The first implementation applies the four control Hadamards to the state and retains the rows satisfying both conditions; the target-flip product needs only one representative per \(t\)-pair. The second, faster implementation reorders the seven active wires as two triple axes and a target axis, and computes only the requested local Walsh outputs. On each triple:
* \(x_w=0\): keep only the \(11\) Fourier coefficient of its four control values;
* \(x_w=1\): keep exactly the \(00,01,10\) coefficients.

Each such small channel is a \(4\times8\) matrix made from two two-qubit Walsh rows sets. Compose the channels on the disjoint triples; only one quarter of the coefficients survive, with no computation of the other local output values. The target half-dot on that restricted vector is then the second expectation. Both methods use \(d-3\) full Hadamard layers instead of \(d-1\), and two two-control channels instead of running the omitted global layers. The full vector before that cutoff is still needed by this implementation.

To certify numerical error, use an unnormalized binary Walsh (adds/subtracts only) on a numerical vector initialized to all integer ones. All arithmetic stays comfortably inside binary64 normal range; the exact common power-of-two normalization is moved to the final bias. For a butterfly, componentwise relative rounding at most \(u=2^{-53}\) gives a Euclidean error of at most \(u\) times the norm of the exact transformed input. Measured in normalized scale the ideal butterfly is unitary; discarding a prescribed complement in the two small channels is contractive. Hence the amplitude error at either dot is at most \(\gamma_h=hu/(1-hu)\), \(h=(d-3)n+4\), using the full rounding budget even for the base dot. A shape-independent bound on each dot's absolute error is
\[
 \gamma_h(2+\gamma_h)+\gamma_{2\cdot 2^n+2}(1+\gamma_h)^2 .
\]
The second term uses the worst sequential binary64 dot-product bound and Cauchy–Schwarz; target-pair symmetry does not double that norm bound. Charge one and two copies of the dot error for the two terms, and one more final binary64 subtraction. The code evaluates this bound as a rational; binary scalings, the Walsh signs, and permutations cause no additional rounding. One hundred small independently direct-simulated tests check the two different local-channel computations and their physical normalization.

## 3. Same-machine end-to-end comparisons

Fifteen repetitions per method in three-way rotated order, one NumPy BLAS/OMP thread. All timed methods regenerate the frozen matching tables and construct/sign their forward updates; the local methods also compile/control their projector channel and check the numerical bound. The matched baseline uses the same in-place full-Walsh butterfly and symmetric target half-dot, with no local compilation. References are checked outside both timed routes. The confirmed bias estimates are \(0.1124703355930997\) and \(0.1515161173596645\).

| Wires / banks | Four local H + mask | Pruned local channels | Matched full vector | Pruned certified bias error (up) |
|---|---:|---:|---:|---:|
| 15 / 16 | 35.19 ms | 33.09 ms | 34.48 ms | \(2.197\cdot 10^{-11}\) |
| 18 / 10 | 131.30 ms | 126.86 ms | 147.05 ms | \(1.74711\cdot 10^{-10}\) |

For 18 wires the middle nine timings were \(124.49\)–\(131.24\) ms versus \(142.54\)–\(151.68\) ms in this run, about **14% less time at the median**. For 15 wires the timing ranges overlap: no stable crossover is asserted. These figures are not complexity bounds and depend on runtime and hardware. The method applies to the specific terminal geometry and does not address arbitrary suffix depth, a nonlinear input distribution, or the exponential-size middle arrays. Further work must find a way to suppress those arrays or avoid much more of the middle trajectory, not merely replace all later duration by the smaller terminal figure.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_two_bank_readout_cone.py**. Add **--benchmark** for the controls and same-machine reference timings.
