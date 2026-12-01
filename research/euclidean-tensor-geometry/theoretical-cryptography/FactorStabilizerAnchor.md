# Coarse deterministic tracking from a pure-state Pauli mass bound

We consider an explicit bounded-local unitary gate list with entries in
\(\mathbb Q(\sqrt2,i)\) (in particular native Clifford+\(T\)), a known
stabilizer input, and one Pauli expectation at the end. The state at any native cut is pure, denoted \(\psi_j\). This note uses
the **forward-state** promise
\[
 {\cal D}(\psi_j)=\big\||\psi_j\rangle\langle\psi_j|\big\|_{P,1}
 =2^{-n}\sum_P|\langle\psi_j|P|\psi_j\rangle|\le L
 \qquad (0\le j\le T).
\]
This is not the promise that the actual backwards observable has low Pauli
mass. It applies to that route when the latter observable contains a
specified nonattenuated rank-one marker, as described below.

**Results.** With an input bound \(L\ge1\), additive-\(\epsilon\) actual
readout can be computed deterministically in
\[
 \big(\operatorname{poly}(N,L,1/\epsilon)\big)^{O(1+\log L)}.
\]
Thus the runtime is polynomial for fixed \(L\), and quasipolynomial for
polynomial \(L\) and inverse-polynomial error, at arbitrary native depth.
There is no coefficient or state oracle and no input list of Clifford
frames. For polynomial \(L\) the fixed-gap promise problem also has
polynomial, deterministically checkable witnesses for both cases, placing
it in \(\mathsf{PromiseNP}\cap\mathsf{PromisecoNP}\).
These are additive-error statements at the physical pure input.

## 1. The state fits a single Clifford basis with small amplitude mass

For a unit vector \(\psi\), put \(\chi(P)=\langle\psi|P|\psi\rangle\) and
\(d=2^n\). Parseval gives \(d^{-1}\sum_P|\chi(P)|^2=1\). Interpolation with
the measure \(d^{-1}\) per Pauli label gives
\[
 d^{-1}\sum_P|\chi(P)|^4\ \ge\ {\cal D}(\psi)^{-2}.
\]
For example, apply Hölder with weights \(2/3\) and \(1/3\) to
\(|\chi|^2=|\chi|^{2/3}|\chi|^{4/3}\).
The left side is exactly the eighth power of the state Gowers-\(3\) norm
([Arunachalam–Dutt, Lemma on the Weyl distribution](https://arxiv.org/abs/2408.06289)).
The polynomial inverse theorem of
[Arunachalam, Bravyi and Dutt](https://arxiv.org/abs/2410.22220)
therefore supplies a stabilizer state \(s\) with
\[
 |\langle s|\psi\rangle|\ge L^{-c}
\]
for a universal constant \(c\). Only the structural theorem is used; we
do not have access to its quantum testing procedure.

More generally, if \(C|0^n\rangle=s\) and \(|\langle s|\psi\rangle|>0\),
\[
 \|C^\dagger\psi\|_1
       \ \le\ {\cal D}(\psi)/|\langle s|\psi\rangle|.                 \tag{1}
\]
Indeed the Pauli expansion of \(\rho=|\psi\rangle\langle\psi|\) applied to
\(s\) gives \(\rho s=\langle\psi|s\rangle\psi\). Each Pauli sends \(s\) to
a single coordinate of the orthonormal basis \(\{C|x\rangle\}\) up to a
unit phase; adding these coordinates costs no more than \(\|\rho\|_{P,1}\).
In particular the exact stabilizer extent, defined as the minimum squared
coefficient mass of a stabilizer-state decomposition, is at most
\({\cal D}(\psi)^2/F_{\rm stab}(\psi)\le{\cal D}(\psi)^{2+2c}\), where
\(F_{\rm stab}\) denotes squared overlap. Neither exact coordinate support
nor exact stabilizer nullity is bounded by this conclusion. This norm
promise differs from the logical stabilizer density representations used
by [Aziz et al. for adaptive low-magic dynamics](https://arxiv.org/abs/2508.20252).

## 2. Finding an anchor from the explicit sparse previous step

Let \(H=L^{-k}\) for a fixed integer \(k\ge c\). If the promised bound is
imposed by the class rather than passed as a number, its fixed cap can be
used for \(L\). Let \(B=8L/H\), and choose
\(\delta\le\min(H/8,\epsilon/4,1/8)\). We maintain a sparse approximation
\(\widehat\psi_{j-1}\), in a known Clifford basis, with Euclidean error at
most \(\delta\), and with sum of the absolute values of its real and
imaginary coordinate parts at most \(B\).

Apply the next gate \(G\) to obtain \(v=G\widehat\psi_{j-1}\).
In the **old** basis this still has an explicit polynomial support: a
local gate has a fixed-size expansion into Paulis, each of which permutes
basis coordinates up to phase. Its complex amplitude mass is at most
\(A=2^aB\) for an \(a\)-qubit gate, since the Pauli mass of an \(a\)-qubit
unitary is at most \(2^a\). The error to the next true state is unchanged.
A stabilizer anchor of the true state with overlap at least \(H\) thus has
overlap at least \(7H/8\) with \(v\).

In the old basis, every stabilizer is supported on an affine subspace of
dimension \(r\) and has constant coefficient magnitude \(2^{-r/2}\)
times fourth-root-of-unity quadratic phases, up to a global phase.
A candidate of overlap at least \(H/2\) must have
\(r\le 2\log_2(2A/H)\). Moreover, project that candidate onto the
**affine span of its support points present in \(v\)**, and renormalize.
The result is a stabilizer (restriction of the mod-4 quadratic to this
affine set), and the overlap magnitude only increases. Consequently an
anchor can be found by enumerating affine spans of at most \(r+1\)
points from the explicit support of \(v\), and all quadratic phases on
each span (at most \(2^{O(r^2)}\)). Its intersection with the support
of \(v\) determines the overlap exactly. A valid anchor with
\(|\langle s,v\rangle|\ge H/2\) exists, so the returned one has true
overlap at least \(3H/8\). If the old support has size \(m\), the
enumeration takes
\[
 \operatorname{poly}(N,m)\,m^{O(1+\log L)}\,2^{O((1+\log L)^2)}
\]
time. The exponent counts support generators, not ambient qubits.

Synthesize a Clifford \(C\) for the returned anchor in physical
coordinates: on its affine generators first prepare uniform bits and add
the quadratic phase using \(S\) and \(CZ\), then use a binary invertible
linear extension and the affine offset, followed by the old Clifford
basis transform. This choice fixes all phases consistently for the
re-expression of \(v\). By (1), the true state is in the real/imag
coordinate \(\ell_1\) ball of radius \(B\) in this new basis. The frame
depends on the sparse record, not on access to the true state.

## 3. Sparse re-expression and cumulative error

The re-expression \(y=C^\dagger v\) need not be sparse. Nevertheless,
for each computational prefix \(u\) we can compute its total square
mass
\[
 M(u)=\sum_{x:\,x\text{ extends }u}|y_x|^2
\]
exactly in polynomial time in the size of the old list. Expand the inner
product into pairs of its old basis states. The transformed basis
vectors are known stabilizers with phase, and projection onto a
specified computational prefix is a sequence of Pauli projections.
Each pair contribution is an exact stabilizer overlap times the
projection factors. One can equivalently evaluate the pair by an
explicit Clifford path sum with affine constraints and a mod-4 quadratic
phase, eliminating binary variables. This preserves global phases, as
needed for the cross terms.

Walk the prefix tree, not descending a prefix with \(M(u)\le\lambda^2\).
Every surviving coordinate after real/imag soft thresholding at
\(\lambda\) must lie in this tree. Since
\(\|y\|_2^2=\|v\|_2^2\le(1+\delta)^2\), each depth has at most
\((1+\delta)^2/\lambda^2\) open nodes. At a reached leaf compute its
individual amplitude from a sum of known stabilizer overlaps. Apply
\(S_\lambda(a)=\operatorname{sign}(a)(|a|-\lambda)_+\) separately to its
real and imaginary parts. Then project this **finite support** vector to
the real/imag \(\ell_1\) ball of radius \(B\) by the usual common
nonnegative shrink. This order is important: it does not require us
to know the mass of the exponentially many unseen small coordinates.

For real scalars and any target coordinate \(x\),
\((S_\lambda(a)-x)^2\le(a-x)^2+2\lambda |x|\) (if \(a\) is
positive or negative, consider whether the shrink reaches 0).
Consequently the thresholding increases squared Euclidean error by at
most \(2\lambda B\). Euclidean projection onto the convex ball is
nonexpansive and fixes the true state. Returning to physical
coordinates accounts for no further error. Use
\(0<\lambda\le\delta^2/(2TB)\) of comparable dyadic scale and start
with the exact given stabilizer state. The squared error stays at most
\(2T\lambda B\le\delta^2\); this also justifies the anchor guarantee
inductively. At the last cut a Pauli expectation against the short
vector is exactly computable with
\[
 \big|\langle\widehat\psi|P|\widehat\psi\rangle-
     \langle\psi|P|\psi\rangle\big|\le\delta(2+\delta)<\epsilon .
\]
The same guarantee holds for a projector onto a specified stabilizer
state; the readout of the short list is also efficiently computable.
There is no operation of deciding in advance that the true trajectory
satisfies its promise.

In native Clifford+\(T\), all pair overlaps and coordinate amplitudes
are in \(\mathbb Q(\sqrt2,i)\) with explicit phases. Thresholding real
and imaginary parts separately keeps exact common-threshold
projections inside that field. Phase enumeration, comparisons of
squared magnitudes, and field arithmetic take polynomial bit time.
A common denominator grows per step by only powers of 2 of polynomial
exponent and the number of surviving real coordinates used in the
common threshold; sums over polynomial lists and products by fixed
algebraic Clifford overlap factors keep numerator bit lengths
polynomial. This establishes the stated runtime without idealized
real-number access. The same proof works for bounded-local gates
given over this field with polynomial bit sizes. Promised runtime can
be made a total clock bound by returning an arbitrary value off
promise.

## 4. A shorter existential certificate and the marker implication

If \(L\) is polynomial and the output has a known inverse-polynomial
threshold gap, (1) gives short **witnesses**, even though the anchor
search above costs quasipolynomial time. At each cut choose a good
Clifford basis and keep the largest polynomial number of its true
amplitudes; for \(\ell_1\) mass at most \(B\), retaining \(m\) gives
Euclidean error at most \(B/\sqrt m\). Round those amplitudes on a
polynomial-bit dyadic grid. Thus there exist short records \(q_j\)
within any supplied inverse-polynomial tolerance of every true state.
The verifier does not need the states or the mass promise to check a
record: it verifies \(q_0=\psi_0\) and bounds each
\(\|q_j-G_jq_{j-1}\|_2\) by \(\delta/T\), using only pair overlaps of
short lists and the local gate's Pauli expansion. Exact unitary
telescoping implies final error at most \(\delta\). The final estimated
bias certifies either sign of the promised gap with slack. (For
completeness choose the record approximation error at most
\(\delta/(2T)\) so the local check passes.) This is a polynomial
witness for *both* sides under the promise, not a deterministic
method of searching for that record.

As one precise link to the backwards-observable problem, suppose on a
segment of the actual backwards walk the nontrivial part of the
observable is a supplied structural identity
\[
 O_j=B_j+\nu_j P_{\rm flag}\otimes|\psi_j\rangle\langle\psi_j|,
\]
with flag Pauli \(P_{\rm flag}\), \(|\nu_j|\ge\eta>0\), and
\(\|B_j\|_{P,1}\le L_0\). Suppose the rank-one marker is initialized
in a specified stabilizer state and its evolution on that segment is
given by the explicit bounded-local gate list. If the actual
\(\|O_j\|_{P,1}\le L_1\) at every such cut, then
\[
 {\cal D}(\psi_j)\le (L_1+L_0)/\eta,
\]
by the triangle inequality and the Pauli tensor factor. This is
exactly the state promise above, and does not require estimating
coefficients of the unknown marker. Hence in this architecture the
nonattenuated marker's final contribution against a known stabilizer
input is deterministically estimable at physical bounded error. If a
uniform gap-preserving BQP compiler always produced this form at
constant \(L_0,L_1,1/\eta\) and had a polynomially computable
baseline contribution and readout scale, it would imply
\(\mathsf{BQP}\subseteq\mathsf P\). With polynomial bounds the same
hypothetical compiler would give a deterministic quasipolynomial
simulation and polynomial witnesses for both sides (on total
languages, \(\mathsf{BQP}\subseteq\mathsf{NP}\cap\mathsf{coNP}\)).
No such compiler is constructed here. The conclusion also does not
apply when exponentially small \(\eta\) hides the hard part.

Importantly, low backwards-observable mass alone does not imply low
forward state mass. Even an exactly untouched readout Pauli can
coexist with \(m\) spectators prepared as
\((T|+\rangle)^{\otimes m}\), whose mass is
\(((1+\sqrt2)/2)^m\). This example refutes that inference only, not a
possible more refined algorithm using just the actual readout. The
unresolved bridge is general low backwards-observable mass without
a persistently identifiable rank-one marker. On the pure-state
subproblem with polynomial \(L\), the only quasipolynomial step of
the algorithm is the deterministic anchor search in Section 2.

## Verification

Run `python3 verify_factor_stabilizer_anchor.py` (standard library only).
The exact small checks cover the anchor-basis mass inequality,
affine-support restriction and phase enumeration, phased basis
re-expression through a prefix tree, and a native circuit with a
frame change and nonzero truncation error. Explicit small vector
computations are used as cross-checks, not as the claimed
asymptotic implementation of the pair-overlap subroutine. The inverse
Gowers theorem is used as a cited mathematical result, not as a test
assumption about the random examples.
