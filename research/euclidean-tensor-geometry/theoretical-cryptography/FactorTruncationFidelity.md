# Retained norm is not a fidelity certificate for repeated truncation

**Scope.** For repeated exact unitary updates and orthogonal Schmidt
truncation, the final retained squared norm alone is not a lower bound
on fidelity with the true final state. A two-qubit Clifford+\(T\)
counterexample applies to a per-MPO compression schedule. We give the
sharp worst-case replacement using the retained norm and the number of
projections. This is a mathematical statement about the stated
certificate, not an assessment of the reported numerical benchmarks
or of the currently installed code.

## 1. Two physical counterexamples

For \(L\ge3\), start with \(\lvert00\rangle\) and apply \(L\) copies of
\[
 R_\theta=\exp(-i\theta X\otimes X),
 \qquad \theta=\pi/(2L).
\]
If each step is followed by a hard Schmidt truncation across the two
qubits to bond one, on the approximate input the two Schmidt
amplitudes before truncation are in the strict ratio
\(\cos\theta:\sin\theta\). The simulator keeps the \(\lvert00\rangle\)
branch each time. With unnormalized bookkeeping its final state is
\(\cos^L\theta\,\lvert00\rangle\). The exact state is
\(-i\lvert11\rangle\). Thus the final approximate squared norm is
\[
       p=\cos^{2L}(\pi/(2L))>0,\qquad p\longrightarrow1 ,
\]
but the true squared overlap of the normalized states is zero. It
is also zero using the unnormalized approximate vector. The true
first-wire \(Z\) bias is \(-1\); the normalized approximation gives
\(+1\). Retaining the small loss at every step does not prevent a
coherent error in one direction from accumulating.

Conjugating the entire example by \(H\otimes H\) gives the diagonal
version: start at \(\lvert++\rangle\), apply
\(\exp(-i\theta Z\otimes Z)\) and truncate after each MPO.
The kept state is \(\cos^L\theta\,\lvert++\rangle\) and the exact
state is \(-i\lvert--\rangle\). Here the first-wire \(X\) supplies
the opposite physical outcomes. The rotation is exactly a single
qubit \(Z\) rotation conjugated by CNOT; the input preparation
and readout change are Clifford. Both examples therefore have the
dressed local Pauli rotations of HSMPO, not general nonlocal gates
outside its circuit representation.

One can fix a standard finite gate set and a four-step schedule.
Let \(\omega=e^{i\pi/4}\),
\(a=(1+\omega)/2, b=(1-\omega)/2\) and
\(V_P=aI+bP\). This is a Clifford conjugate of a one-qubit \(T\)
when \(P\) is any signed nonidentity Pauli. Take the successive
\(P\)'s to be \(XX,-YY,XX,-YY\). Both \(XX\) and \(-YY\) exchange
\(\lvert00\rangle,\lvert11\rangle\), so these are distinct
consecutive Pauli strings with identical action on this
two-dimensional span. The exact four-step evolution sends
\(\lvert00\rangle\) to \(\lvert11\rangle\), since \(\omega^4=-1\).
With each MPO followed by cap-one truncation the other branch is
strictly smaller (\(|a|>|b|\)) and is dropped. The final squared
norm is \(|a|^8=(17+12\sqrt2)/64>0\), with zero fidelity.
Four \(ZZ\)-dressed \(T\)'s on the plus-state input give the same
number. Combining gates algebraically before compression is a
different simulation schedule and may avoid this example.

The phenomenon is not a cap-one accident. For any cap \(D=2^d\),
put \(d\) spectator pairs across the same middle cut, each with
Schmidt amplitudes \(\cos(\pi/8),\sin(\pi/8)\), and put the two
data sites immediately on the two sides of that cut. The pairs
can be prepared from zero by independent dressed non-Clifford
Pauli rotations; their Schmidt rank never exceeds \(D\) on any
cut during preparation. Take \(L\) large enough that
\[
              \tan(\pi/(2L))<\tan^d(\pi/8).
\]
Across the middle cut every kept spectator value times
\(\cos\theta\) is then greater than every value in the other
branch times \(\sin\theta\). The top \(D\) Schmidt values all
come from the \(\lvert00\rangle\) branch at every data update.
Other cuts separate neither data site from the other, so this
data operation does not increase rank across them. The full
fidelity remains zero with the same retained norm formula.
This covers larger power-of-two caps as a mathematical example,
not a claim about the particular circuits used for benchmarking.

## 2. Correct and sharp norm-only bound

Let \(U_1,\ldots,U_L\) be exact unitary operations from a unit input
\(\psi_0\). Let
\(\widetilde\psi_t=P_t U_t\widetilde\psi_{t-1}\) with \(P_t\)
an orthogonal projection, possibly chosen from the approximate state.
Hard Schmidt truncation is such a projection applied to the
actual pre-truncation state (project on the retained Schmidt span
on either side). If a simulator renormalizes each update, use
the unnormalized shadow with the same projections; the two
vectors have the same direction and the product of the conditional
retained squared norms equals the shadow's final squared norm.

Write \(p_t=\|\widetilde\psi_t\|^2\), \(p_0=1\), \(p=p_L>0\).
For the normalized final approximate state \(\widehat\psi_L\)
and exact state \(\psi_L\), set
\(F=|\langle\psi_L,\widehat\psi_L\rangle|^2\).
Then, writing \(\operatorname{clip}(x)=\min(x,\pi/2)\),
\[
\begin{split}
 F &\ge
 \cos^2\left(\operatorname{clip}
      \left(\sum_{t=1}^{L}\arccos\sqrt{p_t/p_{t-1}}\right)\right)\\
   &\ge
 \cos^2\left(\operatorname{clip}
      \left(L\arccos(p^{1/(2L)})\right)\right).                      \tag{1}
\end{split}
\]
The second bound is **optimal from \(p,L\) alone** over sequences
of orthogonal projections. Here \(L\) counts the actual
compressions; it may be larger than the number of circuit
gates if more than one bond is compressed per gate.

To prove (1), let \(W_t=U_t\cdots U_1\), bringing the approximate
vectors back to the interaction picture as
\(v_t=W_t^\dagger\widetilde\psi_t\). Then
\(v_t=Q_t v_{t-1}\), \(Q_t=W_t^\dagger P_t W_t\), an orthogonal
projection; the true vector in that picture is the constant
\(\psi_0\). The ray angle between consecutive nonzero normalized
\(v\)'s is exactly \(\arccos\sqrt{p_t/p_{t-1}}\), because
\(\langle v_{t-1},v_t\rangle=\|v_t\|^2\).
The ray angle \(\arccos|\langle x,y\rangle|\) obeys the triangle
inequality: align phases relative to an intermediate unit
vector; Cauchy--Schwarz on its orthogonal complement bounds the
real part of the endpoint overlap below by the cosine of the
sum of the two angles when the sum is \(\le\pi/2\). Otherwise
the bound by \(\pi/2\) is automatic. Iterate to get the first
line of (1). If \(\alpha_t=\arccos\sqrt{p_t/p_{t-1}}\), then
\(\sum_t -\log\cos\alpha_t=-\tfrac12\log p\).
Convexity of \(-\log\cos x\) on \([0,\pi/2)\) gives
\(\sum_t\alpha_t\le L\arccos(p^{1/(2L)})\).

For sharpness in the positive-bound regime, use one real
two-dimensional plane and project successively onto unit
vectors rotating by the same angle
\(\alpha=\arccos(p^{1/(2L)})\) in that plane.
The retained squared norm is \(p\), and the final
angle is \(L\alpha\). When \(L\ge2\) and
\(0<p\le\cos^{2L}(\pi/(2L))\), choose angles with total
\(\pi/2\) and product of cosines \(\sqrt p\).
For example vary the first angle continuously from
\(\pi/(2L)\) toward \(\pi/2\) and split the remaining angle
evenly; the product of cosines varies continuously from
the threshold to zero in the limit. The endpoint is then
orthogonal. For \(L=1\), the bound is exactly \(F=p\).
The two-qubit Schmidt truncation already attains the
positive branch with equal angles below the threshold for
\(L\ge3\), and the zero branch at the threshold. A zero
retained vector has no normalized state to certify.

For a norm-one observable \(O\), the normalized output
error is at most \(2\sqrt{1-F}\): this is the trace norm of
the difference of the two rank-one density operators.
For the unnormalized approximate output the bound is
\(\sqrt{(1+p)^2-4pF}\), from the two nonzero eigenvalues
of the Hermitian rank-two difference. Use the lower
bound on \(F\) from (1) in either formula. There is no
certified nonzero fidelity from \(p,L\) alone at or
below \(\cos^{2L}(\pi/(2L))\). The depth dependence is real:
this threshold approaches 1 with deficit of order \(1/L\).

A simpler Euclidean comparison is useful when recording
each orthogonal discarded piece:
\[
 \|\psi_L-\widetilde\psi_L\|_2
 \le \sum_t\sqrt{p_{t-1}-p_t}\le\sqrt{L(1-p)} .
\]
This follows by comparing one exact unitary step at a time
and using Pythagoras, with any other numerical approximation
errors accounted separately. If all interaction-picture
\(Q_t\)'s commute, their product is itself an orthogonal
projection, and indeed \(F=p\). No such commutation follows
from reuse of the same physical cut.

The angular bound also applies, with the same inequality
direction, to exact compressions for which
\(|\langle x,y\rangle|\ge\|y\|^2\) between the pre- and
post-compression vectors. The spectral shrinkages in
[the gap-free circuit note](FactorSpectralTailCircuit.md)
have this property, since their common singular frames
have \(0\le y_i\le x_i\). With arbitrary rounding it is
necessary to budget or enclose those errors separately.
This a posteriori criterion does not prove a general
simulator: the retained norm is not promised to be high
enough, and the exact comparison above assumes the stated
compression process.

## 3. Precise relation to prior work

[Crognaletti, Robbiano, Grossi and Robbiati,
arXiv:2607.24258v1](https://arxiv.org/html/2607.24258v1)
describe applying each dressed rotation as an MPO and
then truncating (§II.3). Their §IV.1, Eq. (16), labels
the resulting squared norm a rigorous fidelity lower
bound. The examples above disprove that interpretation
as a general guarantee for the stated repeated
compression process. The norm remains a well-defined
retention statistic. This observation does not estimate
the actual fidelities of their benchmark instances,
does not audit any specific version of their software,
and makes no assertion about what a later revision
might say.

[Mello, Santini and Collura](https://arxiv.org/abs/2405.06045)
are prior art for the HSMPO formalism. The planar
successive-projection phenomenon is related to the
ordinary quantum Zeno mechanism; see
[Facchi and Pascazio](https://arxiv.org/abs/0903.3297)
and [Herman et al.](https://doi.org/10.1038/s42005-023-01331-9).
The point here is the direct two-qubit Schmidt
truncation application and the exact norm/count
replacement, not a priority claim on the Zeno effect
or the triangle inequality of ray angles.

Replay using `python3 verify_factor_truncation_fidelity.py`
in normal mode. The checker uses Gaussian rational
arithmetic and the exact cyclotomic field
\(\mathbb Q(\sqrt 2,i)\), not approximate state overlap.
It reproduces both four-step Clifford+\(T\) examples,
35 positive-bound planar power examples, and a separate
3217-step rational rotation with retained squared norm
\(>0.999\) but fidelity \(<10^{-6}\).
