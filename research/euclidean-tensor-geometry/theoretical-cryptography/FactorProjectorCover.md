# Coherent tracking under a low-mass projector

A rank-one pure-state Pauli mass promise can be replaced by a genuinely
mixed projector, without treating the physical input as a mixture.

Let \(G_1,\ldots,G_T\) be an explicit bounded-local unitary gate list over
\(\mathbb Q(\sqrt2,i)\), and \(K_0\) a known rank-\(r\) subspace specified
by an orthonormal list of \(r\) stabilizer states (a stabilizer code of
rank \(r\) is an example). Let \(K_j=G_j\cdots G_1 K_0\), and \(\Pi_j\)
be its **unnormalized** orthogonal projector. Assume the input bound
\[
 \|\Pi_j\|_{P,1}\le L\quad(0\le j\le T),\qquad
 \|A\|_{P,1}=\frac{1}{d}\sum_{P}|\operatorname{Tr}(P A)|,\quad d=2^n.
 \tag{1}
\]
There is a deterministic algorithm from this gate table to approximate
all evolved basis columns in Euclidean norm, and hence the actual
single-Pauli expectation of a specified input in \(K_0\) with known
coefficients (for example a known stabilizer in \(K_0\)). It also
estimates \(\langle s|\Pi_T|s\rangle\) for any specified stabilizer \(s\).
Its time for additive error \(\epsilon\) is
\[
 \big(\operatorname{poly}(N,r,L,1/\epsilon)\big)^{O(1+\log(rL))}.
 \tag{2}
\]
In particular it is polynomial for fixed \(r,L\) at arbitrary native
depth, and quasipolynomial for polynomial \(r,L\) and inverse-polynomial
error. If the marked part of an actual backwards observable is a
known-evolution, nonattenuated, low-rank projector, (1) follows by the
same tensor-factor triangle inequality as in the rank-one case. We do
not assume that general low observable mass produces such a marker.

The proof uses three distinct operations: finding anchors for a small
subspace using the current short lists; building a **union** of their
Clifford bases that is guaranteed to contain every true column in its
amplitude-mass ball; and nearly nonexpansive projection into that ball.
There is no need to identify the true basis vectors to build the ball.

## 1. A bound that holds for every vector in the projector

If \(v\) is a unit vector in a rank-\(r\) projector \(\Pi\), write
\(a(P)=\operatorname{Tr}(\Pi P)\), \(\chi_v(P)=\langle v|P|v\rangle\).
Use the measure \(d^{-1}\) per Pauli label. With \(\|\Pi\|_{P,1}\le L\),
Parseval and Hölder give
\[
 \begin{aligned}
 1&=\operatorname{Tr}(\Pi|v\rangle\langle v|)
   \le \|a\|_{4/3}\|\chi_v\|_4,\\
 \|a\|_{4/3}&\le\|a\|_1^{1/2}\|a\|_2^{1/2}
                \le L^{1/2}r^{1/4},\\
 d^{-1}\sum_P|\chi_v(P)|^4&\ge (L^2 r)^{-1}.
 \tag{3}
 \end{aligned}
\]
The fourth moment is the eighth power of the state Gowers-\(3\) norm
([Arunachalam–Dutt](https://arxiv.org/abs/2408.06289)).
By the polynomial
[inverse theorem of Arunachalam–Bravyi–Dutt](https://arxiv.org/abs/2410.22220),
each such \(v\) has a stabilizer anchor of overlap magnitude at least
\(H=((1+L)(1+r))^{-c}\), for a fixed sufficiently large positive integer
\(c\). Only the structural inverse theorem is used.

For each stabilizer \(s=C|0\rangle\), \(\Pi s\) has amplitude mass at most
\(L\) in basis \(\{C|x\rangle\}\), because each Pauli sends \(s\) to one such
coordinate up to phase. This is a statement about **columns of \(\Pi\)**,
not rank-one projectors onto the individual \(v\)'s. The latter may have
exponential mass, even at \(r=2\).

## 2. Finding a stabilizer from a short sum in any bases

The following search extends the single-frame anchor search. Given an
explicit \(y=\sum_{\ell=1}^m a_\ell s_\ell\) in known stabilizer atoms with
\(\|y\|\le1\) and total coefficient mass \(A=\sum_\ell|a_\ell|\), suppose a
stabilizer \(s\) satisfies \(|\langle s,y\rangle|\ge h\). There exists some
\(s_\ell\) with \(|\langle s,s_\ell\rangle|\ge h/A\).
In a Clifford basis whose first coordinate is \(s_\ell\), the unknown
\(s\) therefore has affine computational support size at most
\(M=\lceil (A/h)^2\rceil\): stabilizer amplitudes are flat over their
affine support. Its phases are fourth-root-of-unity quadratic up to an
overall phase.

For each such input-atom basis, enumerate the coefficients of \(y\)
with magnitude greater than \(\tau=h/(8M)\). For any computational bit
prefix compute its mass by summing pairwise stabilizer overlaps after
the specified Pauli projections. These are exact quadratic Clifford
amplitudes including phase, using Gaussian elimination on affine path
constraints. The coefficients may be dense but there are at most
\(\|y\|^2/\tau^2\) prefix nodes with mass \(>\tau^2\) per level. This
enumerates every required coefficient in polynomial time.

In the right basis let \(y'\) be the retained list. The omitted amplitude
contribution to its overlap with \(s\) is at most \(\tau\sqrt M\).
Restrict \(s\) to the affine span of the support points also present in
\(y'\), and renormalize. This gives another stabilizer \(s'\) with
support contained in that of \(s\). Its overlap with \(y'\) can only
increase, and restoring the omitted part costs at most \(\tau\sqrt M\)
again. Thus \(|\langle s',y\rangle|\ge h/2\).
The search enumerates spans of at most \(1+\lfloor\log_2 M\rfloor\)
retained positions and all mod-4 quadratic phases there, then tests
overlaps against the **full short input list** \(y\). In particular the
overlap is not computed only on \(y'\), where cancellations might be
missed. Its time is
\[
 \big(\operatorname{poly}(N,m,A,1/h)\big)^{O(1+\log(A/h))}.
 \tag{4}
\]
Convenient rational upper bounds on \(A,M\) and a dyadic lower threshold
of comparable size are enough; no general real-number oracle is needed.

## 3. Constructing a uniform cover of the true span

At a cut first apply the next gate to each old approximate column.
The true column map \(V:\mathbb C^r\to{\cal H}\) is an isometry;
\(\widetilde V\) is the explicit short-list approximation, with
\(\|\widetilde V-V\|\le e\), \(e\le \min(H/16,1/(8K_*))\). Here
\(K_*=\lceil 2^{16}rH^{-4}\rceil+1\) is a fixed polynomial cap.
For the moment suppose each input column has an upper coefficient
mass bounded by a fixed polynomial in \(r,L\); Section 4 maintains it.

The two \(r\)-planes have near unit vectors in each direction. In
particular a unit vector of \(\operatorname{ran}\widetilde V\) normalizes
to a vector within \(4e\) in the true span by using the same coefficient
vector in \(V\); conversely any unit vector in the true span is within
\(2e\) of a normalized one in the approximate span. Equation (3) and
the inverse theorem therefore ensure a stabilizer overlap of at least
\(3H/4\) for every unit vector of \(\operatorname{ran}\widetilde V\).

Let \(\widetilde\Pi\) denote the projector onto the approximate span.
Start with an empty list of anchors and
\(M_0=0\) on this approximate \(r\)-plane. After picking anchors \(s_i\),
write
\[
 M_k=\sum_{i=1}^k |\widetilde\Pi s_i\rangle
                         \langle \widetilde\Pi s_i|.
\]
If \(M_k\not\succeq I\), find a unit direction on the approximate span
with Rayleigh quotient \(<1\). We need not compute an orthonormal basis
or a square-root eigenvector: in the \(\widetilde V\) coordinates take a
negative direction of
\[
 \sum_{i=1}^k\widetilde V^\dagger|s_i\rangle\langle s_i|\widetilde V
                      -\widetilde V^\dagger\widetilde V.
\]
This is an exact \(r\times r\) Hermitian form from stabilizer overlaps.
Pivoting and Schur complements over the fixed number field find a
negative direction when there is one; a zero pivot with a nonzero
off-diagonal gives a two-coordinate witness by choosing the opposite
phase and a sufficiently small rational multiplier. Scale the
coordinate vector by powers of 2 so its physical norm is in
\([1/2,1]\). The coefficient mass of the resulting short list is at most
\(2\sqrt r\) times the per-column mass since
\(\sigma_{\min}(\widetilde V)\ge1-e\).
The overlap promise now allows the search in Section 2 with \(h=H/4\)
to find an anchor of overlap at least \(H/8\). Append it.

For the corresponding normalized low-Rayleigh vector \(w\) and
\(u=\widetilde\Pi s_{k+1}\), the determinant update is
\[
 \frac{\det(I+M_k+uu^\dagger)}{\det(I+M_k)}
 =1+u^\dagger(I+M_k)^{-1}u
 \ge 1+\frac{|\langle w,u\rangle|^2}{\langle w,(I+M_k)w\rangle}
 \ge 1+H^2/128.
\]
After \(k\) updates, its log is at least \(kH^2/256\), and by trace and
AM–GM is at most \(r\log(1+k/r)\le\sqrt{rk}\).
Hence this process terminates by \(K_*\) anchors with \(M_k\succeq I\).
Every unit vector of the approximate span then has overlap at least
\(1/\sqrt{K_*}\) with some anchor. Transferring to the true span bounds
that overlap below by \(b=1/(2K_*)\), a convenient rational lower bound.

For each anchor \(s_i\) synthesize a phase-specified Clifford \(C_i\)
preparing it. This can use the affine support and mod-4 phase found in
its search basis, then the old frame. By the real support-function
criterion,
\[
 \operatorname{conv}\{\pm\Pi s_i,\ \pm i\Pi s_i:\ i\}
   \supseteq \{v\in K_j:\ \|v\|\le b/\sqrt2\}.
\]
Indeed testing a unit \(v\) by real pairing retains at least
\(|\langle v,s_i\rangle|/\sqrt2\) after choosing one of the four phases.
Each \(\Pi s_i\) can be written in its \(C_i\) basis with real/imag
coefficient mass at most \(\sqrt2 L\), by Section 1. Thus all true unit
columns are in the **known** convex set
\[
 {\cal B}=B\,\operatorname{conv}\big(\{\pm C_i|x\rangle,\ \pm i C_i|x\rangle:
               i,x\}\big),\qquad B=4LK_*.
 \tag{5}
\]
We do not know their coefficients in that set, nor do we need to
enumerate the set's exponentially many atoms.

## 4. Near-nonexpansive projection with a polynomial short list

Let \(y\) be a propagated approximate column. Its exact Euclidean
projection to \({\cal B}\) fixes the true column, but \(y\) may be
spread across many bases. To compute an \(\eta\)-approximation of that
projection, minimize \(f(z)=\tfrac12\|z-y\|^2\) on \({\cal B}\), starting
from \(z=0\), using conditional gradients. For gradient \(z-y\), the
linear minimization over (5) is finding a coordinate of a known
stabilizer sum with a large real or imaginary part in one of the
finite family of Clifford bases. Use the prefix mass procedure
of Section 2 to evaluate all its coordinates above a threshold
\(\tau\) in each basis. Anything omitted has magnitude \(\le\tau\);
including the feasible point 0 gives a linear oracle within \(B\tau\)
of the optimum. This search is polynomial, with no affine phase
enumeration.

The standard quadratic bound can be seen directly: for gap
\(g_t=f(z_t)-\min f\) and step \(\gamma_t=2/(t+2)\),
\[
 g_{t+1}\le(1-\gamma_t)g_t+\gamma_t B\tau+2B^2\gamma_t^2.
\]
As the diameter is \(\le2B\), induction from the first full step
gives \(g_t\le B\tau+8B^2/(t+2)\) for \(t\ge1\).
Choose \(\tau\le\eta^2/(4B)\) and \(t+2\ge32B^2/\eta^2\).
The objective gap guarantees the Euclidean distance to the exact
projection is at most \(\eta\). The stored state is a convex
combination of at most \(t\) selected, phase-specified atoms scaled by
\(B\); its coefficient mass is at most \(B\). Each native gate
multiplies that mass by at most a fixed local factor and expands each
list by a constant number of Paulis.

The resulting per-column norm error increases by at most \(\eta\)
per gate, not by a change-of-basis condition number. Choose
\(T\eta\le \min(H/16,1/(8K_*),\epsilon/8)/(4r)\) at once for all columns.
Then \(\|\widetilde V-V\|\le\sqrt r\,T\eta\) is small enough throughout
Section 3. At the output, combining the tracked columns with the known
normalized coefficients of the input gives the approximate pure state,
or summing squared overlaps with a stated stabilizer gives the mixed
projector expectation. Error bounds follow from the column errors and
the unit-norm true columns; for instance the sum of \(r\) squared
overlap errors is bounded by \(r T\eta(2+T\eta)\).
There is no replacement of a coherent input by a randomized choice of
the basis columns.

Exact arithmetic suffices: caps and steps can be rational, with
precision thresholds chosen dyadic. Stabilizer overlaps and local
gate actions lie in \(\mathbb Q(\sqrt2,i)\). Anchor covering works
by fixed-size Gram computations and elimination on polynomial-bit
entries. The stored coefficients after compression use the prescribed
rational steps and scale \(B\); arithmetic growth of temporary Schur
complements does not feed into those records. Each new atom is
synthesized by composing a polynomial-size Clifford with one old
atom's preparation, at most once per cut in any branch of those
descriptions. Thus all Clifford descriptions and coefficients have
polynomial bit sizes. These bounds, (4), and the polynomial number of
forest and convex iterations give (2).

## 5. Scope and a barrier for applying this to arbitrary readouts

An exact marker identity \(O_j=O'_j+\nu_j P_f\otimes\Pi_j\) on a
specified segment, with fixed flag Pauli \(P_f\), \(|\nu_j|\ge\eta_0>0\),
and bounds \(\|O'_j\|_{P,1}\le L_0\), \(\|O_j\|_{P,1}\le L_1\),
implies (1) with \(L=(L_0+L_1)/\eta_0\). One must still specify the
initializer and the evolution of the projector, and compute the
baseline part of the actual readout. A uniform gap-preserving BQP
compiler into this model with fixed \(r,L\) would imply
\(\mathsf{BQP}\subseteq\mathsf P\); with polynomial \(r,L\) it would
give quasipolynomial time. We do not construct such a compiler.
This route can carry coherence that fails the rank-one promise: start with the rank-two stabilizer
code spanned by \(|0\rangle|0^m\rangle,|1\rangle|0^m\rangle\), and apply
controlled-H to each data bit with the first flag as common control.
At block boundaries the projector is a sum of two orthogonal
stabilizer state projectors of mass at most 2. Controlled-H has a
constant-size exact Clifford+\(T\) implementation (controlled
\(Y\)-axis quarter-angle rotation and controlled \(Z\), using the
standard two-CNOT echo), so within each block local adjoint factors
give a constant mass bound too. The coherent input
\(|+\rangle|0^m\rangle\) ends as
\((|0\rangle|0^m\rangle+|1\rangle|+^m\rangle)/\sqrt2\). The \(X,Y\)
flag sectors contain the off-diagonal dyad; their total Pauli mass
is at least \(2^{m/2-1}\), since
\(\||0\rangle\langle+|\|_{P,1}=\sqrt2\) and tensor products multiply
the norm. The algorithm applies without requiring low mass of this
actual pure state or discarding its interference.

On the other hand, (3) supplies a quantitative obstruction to
**every** low-rank low-mass forward code containing the actual state,
even for a nontrivial low-mass observed word. Here is one explicit
native circuit. Use \(m=2^k\) data qubits, \(k\) address qubits and a
target. Prepare the address uniformly and each data qubit as
\(Z^{b_i}T|+\rangle\), where \(b_i\in\{0,1\}\). Then Hadamard the data
and, for each binary address \(i\), flip the target conditioned on
that address and data bit \(i=1\). At all completed selector
boundaries the backward \(Z_t\) observable has the form
\[
 Z_t\left(I+\sum_{i\in S}\Pi_{a=i}(Z_i-I)\right)
\]
for the subset \(S\) already processed. It has Pauli mass \(\le1+2m\).
The projector \(\Pi_{a=i}\) has mass 1. Selector gates can be compiled
exactly with \(O(k)\) dirty scratch restored on every basis input.
For an explicit construction, split controls into two nonempty
parts \(A,B\) with \(|A|\ge2\), and use the four-gate echo of a flip
of a dirty bit \(w\) controlled on \(A\) and a flip of the target
controlled on \(w,B\); it cancels the original value of \(w\) and
implements the desired conjunction. Balanced recursion down to
Toffoli uses \(O(k)\) scratch and at most \(4^{O(k)}\) gates, polynomial
in \(m\). Negative controls are \(X\) conjugations. Each whole
selector occupies \(O(k)\) wires, so every native suffix inside it
has Pauli-mass growth at most \(2^{O(k)}\) by local normalized
Hilbert–Schmidt to \(\ell_1\); this bound applies to the *actual*
native checkpoints, not only the completed selectors. The Hadamard,
\(T\) and address preparations leave the total mass polynomial:
after selector routing each term only has a single data \(Z_i\),
which the backward data operations turn into one bounded-mass
one-qubit operator (and the address Cliffords preserve mass).

Its actual bias is
\[
 \frac1m\sum_i(-1)^{b_i}/\sqrt2.
\]
Every data wire can affect the output, and the two constant sign
configurations give opposite constant biases. Yet at the cut
before the data Hadamards, the true state's fourth Pauli moment
in (3) is \((3/4)^m\): the factor for each data state is
\(\tfrac12(1+\tfrac14+\tfrac14)=3/4\) and other bits are stabilizers.
Thus **every** projector containing that true state obeys
\[
 \|\Pi\|_{P,1}^2\,\operatorname{rank}\Pi\ \ge\ (4/3)^m.
\]
No polynomial-rank polynomial-mass code can contain that full
forward trajectory, even if chosen after seeing all gates and
built only for the given input. This does not prevent a
readout-specific method from ignoring irrelevant pieces of that
state, and it is not a lower bound for the additive readout
problem. In particular neither the mixed-projector theorem nor
the obstruction solves general \( \mathsf{P} \) versus
\(\mathsf{BQP}\). The gap is obtaining low-rank readout-carrying
structure **without** needing to contain the whole forward state,
or using a truly high-rank marker at small effective cost.

## Reproduction

Run `python3 verify_factor_projector_cover.py` (standard library only).
It checks exact squared overlaps and determinant growth on a nonorthogonal
short-vector span, the phase-aware convex projection inequality and
support search, and the contrasting rank-two projector and product
fourth moments. The large-rank barrier and asymptotic algorithm follow
from the proofs rather than extrapolation from these checks.
