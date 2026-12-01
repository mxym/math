# Thirty signed weights suffice for the actual 15/16 terminal readout

The frozen 15-wire word has a [signed translation
symmetry](FactorSignedTranslationQuotient.md) in its actual terminal
permutation. It does **not** make the computed prefix state sparse
in the corresponding Fourier modes. But an observable-specific
signed marginal has a short certified diagonal record: retaining
**30 of its 128 weights** gives physical bias error at most
\(0.049011<0.05\), without using the reference answer to choose
or certify the weights. The prefix construction still uses the full
state. This is output-record compression, not smaller simulation
space or a run-time gain.

## 1. A seven-wire signed marginal for the true effect

In the audited \(h=6758\) chart, apply the first thirteen banks
and the genuine residual reflector \(R'\). The remaining detector
on this actual state \(\psi\) is the signed permutation \(P\).
Write \(J=Z_7\operatorname{CNOT}_{6\to10}\) on the eight wires
\[
                     S=\{3,5,6,7,8,9,10,13\}.
\]
The other seven wires form a register \(A\). The detector factors
**exactly** as \(P=B\otimes J\): under its audited Boolean formula,
the shift on wire 10 is \(x_6\), the sign contribution of this
register is \((-1)^{x_7}\), and actions on \(A\) are independent
of all eight coordinates of \(S\). In particular no spectator
sign is replaced by a positive probability.

Write the \(128\times256\) normalized amplitude matrix as \(V\),
with rows in \(A\), columns in \(S\). Define the signed real
symmetric marginal \(E=V J V^\top\). Its definition is a weighted
partial trace, so the actual bias is \(\operatorname{tr}(BE)\).
It is not a positive density matrix. The exact full marginal,
if constructed, has rank **128**, with 65 positive and 63
negative eigenvalues. Exactly 75 eigenvalues have absolute value
greater than \(1/512\). Hence any Hermitian rank-49 replacement has
trace-norm error at least \(26/512>0.05\), by the best
low-rank approximation inequality for singular values. This is
an obstruction only if requiring uniform accuracy against
arbitrary norm-one Hermitian effects on \(A\).

The matrix entries are integers over a common \(2^{74}\).
The verifier builds the actual products and gives exact inertia
checks for \(E,E-I/512,E+I/512\) by symmetric fraction-free
elimination. All leading pivots at these three tested matrices
are nonzero, and all divisions are checked. Thus eigenvalue
roundoff or precision in a numerical eigensolver is not an issue.
The full matrix is **not** constructed by the diagonal estimate.

## 2. Use just the actual readout eigenbasis

On \(A\), use anchors \(x\) with \(x_{12}=0\), and
\(y=x+e_{12}+x_1e_0\). The pair shares
\(\alpha=x_0+x_1x_{12}\) and \(r=x_{11}+\alpha x_{14}\).
All additions in labels are Boolean. The basis vectors
\[
                   b_{x,\xi}=(|x\rangle+(-1)^\xi|y\rangle)/\sqrt2
\]
have true \(B\) eigenvalues \(s_{x,\xi}=(-1)^{x_2r+\xi x_4r}\).
The 128 signed diagonal weights are
\[
 d_{x,\xi}=b_{x,\xi}^{\mathsf T} E b_{x,\xi}
 =\tfrac12\sum_{t\in S\ {\rm labels}}(-1)^{t_7}
       (V_{x,t}+(-1)^\xi V_{y,t})
       (V_{x,t'}+(-1)^\xi V_{y,t'}),\qquad
       t'=t+t_6 e_{10}.
\]
In particular each can be obtained directly from the necessary
two rows of \(V\), not from a full \(E\), an approximation to
\(\psi\), or the output bias.

Stream the 128 exact signed weights, keeping only the largest
30 absolute values and the running sum of all magnitudes.
If \(\widetilde\beta\) is the retained signed readout, then
\[
  |\beta-\widetilde\beta|
      \le \sum_{\rm dropped}|d_{x,\xi}|.
\]
This works even for any diagonal effect with entries bounded by one
in this basis. Under that guarantee, the sum of the smallest
magnitudes is the exact best certificate for retaining a fixed
number of diagonal entries. On the actual state it is
\(0.0490101542\) rounded up when retaining 30, but
\(0.0503995669\) when retaining 29. The estimate is about
\(0.0817425731\); the independently reproduced complete bias is
\(265563071560977371675/2361183241434822606848 \approx 0.1124703356\).
The latter is a cross-check, not an input to selection or to the
error bound.

## 3. Why direct translation-mode sparsity was not sufficient

For comparison, Fourier-transform all seven coordinates of the
maximal translation group, leaving the eight other coordinates
as payload. The phase character on wire 7 pairs a mode
\(\lambda\) with \(\lambda+e_7\), and the shift on wire 10 gives
the corresponding signed payload phase \((-1)^{\lambda_{10}x_6}\).
All **128** actual mode vectors have strictly positive squared
mass. If a complete mode pair is omitted, its expectation error
can be bounded by \(2\sqrt{p_\lambda p_{\lambda+e_7}}\) using
those masses alone. Even dropping the smallest pair charges,
the exact integer-square-root enclosure certifies that five can
be omitted at \(0.05\), but six cannot be certified by this bound.
This does not rule out cancellation of the actual signed pair
contributions; the short diagonal record uses precisely different
signed information.

The signed record reduces the number of *retained detector
coefficients*, not the full 32,768-entry trajectory or how
many signed weights must be computed. The new diagonal estimator
uses 32,768 weighted product evaluations after its two-row sums,
and all 128 weights contribute to its certificate. In a complete
same-backend Python run with 13 interleaved repeats, the exact
signed-orbit baseline took about 114 ms and the signed diagonal
estimate about 121 ms; the already-published Node direct route
is much faster than either. These medians exclude independent
mode/full-Gram diagnostics. No process RSS saving or general
small-state simulation follows from this terminal calculation.

~~~sh
python -B verify_factor_signed_diagonal_record.py
python -B verify_factor_signed_diagonal_record.py --gram
python -B verify_factor_signed_diagonal_record.py --benchmark
~~~
