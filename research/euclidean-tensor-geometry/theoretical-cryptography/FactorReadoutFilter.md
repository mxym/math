# Gowers-moment obstruction for readout-conditioned code compression

This note tests a specific route to bounded-error simulation: instead of
retaining the full forward state, retain only the actual accepted or
rejected **coherent output branch**, possibly after a readout-dependent
filter. Even this smaller target need not fit in a low-rank,
low-Pauli-mass code. There is a bound for arbitrary filters and mixtures,
not just for the projector onto the original input trajectory.

We use the sign-free Hermitian Pauli basis on \(n\) qubits and write
\[
 \|A\|_{P,1}=\frac1d\sum_P|\operatorname{Tr}(PA)|,\qquad
 \mu(v)=\frac1d\sum_P|\langle v|P|v\rangle|^4,\qquad d=2^n,
\]
for any square \(A\) and unit vector \(v\). The mass of a projector
is unnormalized. In particular a rank-one stabilizer projector has
mass 1. Stabilizer ancillas may be appended; they do not change
\(\mu(v)\).

**Filter bound.** Let \(\psi\) be any unit vector, \(K\) any linear
operator, and \(Q\) any orthogonal projector of rank \(r\).
Then
\[
 \|QK\psi\|^2
 \ \le\
 \|Q\|_{P,1}^{1/2} r^{1/4}\,
 \|K\|_{P,1}^2\,\mu(\psi)^{1/4}.                         \tag{1}
\]
A version with an arbitrary positive effect \(E\) in place of \(Q\)
bounds \(\langle K\psi|E|K\psi\rangle\), with
\((\operatorname{Tr} E^2)^{1/4}\) in place of \(r^{1/4}\).
If \(K\) occurs with probability \(p=\|K\psi\|^2>0\) and \(Q\) captures
a fraction \(q\) of the resulting normalized pure branch, then
\[
 \|K\|_{P,1}^8\,\|Q\|_{P,1}^2 r
 \ \ge\ \frac{p^4q^4}{\mu(\psi)}.                         \tag{2}
\]
In particular, this concerns even inverse-polynomial branch coverage;
exact containment is not required. The estimate is pointwise; allowing
the filter and the code to depend arbitrarily on all gates and on the
input does not change it.
The same bounds hold with the coefficient mass of *any* coherent
Clifford decomposition of \(K\) in place of \(\|K\|_{P,1}\).

## 1. Proof of the filter bound

For a vector \(w\) that may be unnormalized, put
\[
 {\cal U}(w)=
 \left(\frac1d\sum_P|\langle w|P|w\rangle|^4\right)^{1/8}.
\]
This is a norm: it is the state \(U^3\) norm of the amplitude function,
up to the standard dimension factor
([Arunachalam–Dutt, Gowers norm and Weyl distribution](https://arxiv.org/abs/2408.06289)).
The identity for normalized states extends by homogeneity to all
vectors. The triangle inequality is the ordinary Gowers–Cauchy–Schwarz
inequality applied to the mixed terms in the eighth-power expansion.
Each Pauli is an isometry for this norm, either by its translation
and modulation action on the amplitude or because Pauli conjugation
only changes signs in the Pauli expectation formula. A Clifford is
also an isometry by the latter argument. Therefore
\[
 {\cal U}(K\psi)
 ={\cal U}\!\left(\sum_P k_P P\psi\right)
 \le \|K\|_{P,1}{\cal U}(\psi).                            \tag{3}
\]
For \(p>0\) this says
\(\mu(K\psi/\sqrt p)\le \|K\|_{P,1}^8\mu(\psi)/p^4\).
The proof works with a decomposition into Clifford unitaries as well,
since they are also isometries of the state norm. Thus even a
high-Pauli-mass known Clifford gauge cannot evade the bound.
Equation (3) is a gate-independent operator norm bound on this state
norm; it is not a claim that normalizing a postselected state cannot
increase the moment. For related magic-resource questions, the
same fourth moment defines order-two
[stabilizer Rényi entropy](https://arxiv.org/abs/2106.12587);
here the filters can be arbitrary non-Clifford operators of bounded
Pauli mass.

For positive \(E\), let \(a_P=\operatorname{Tr}(EP)\). Expand \(E\)
and apply Hölder with measure \(d^{-1}\) per label:
\[
 \begin{aligned}
 \langle w|E|w\rangle
 &\le \|a\|_{4/3}\left(d^{-1}\sum_P|\langle w|P|w\rangle|^4\right)^{1/4}\\
 &\le \|E\|_{P,1}^{1/2}\,(\operatorname{Tr}E^2)^{1/4}\,{\cal U}(w)^2 .
 \end{aligned}
\]
The second line interpolates \(\|a\|_1,\|a\|_2\) at exponent \(4/3\)
and uses Parseval. Take \(w=K\psi\), use (3), and set \(E=Q\). This
proves (1) and (2). The case \(p=0\) is immediate. If a filter changes
the number of wires, the same statement applies whenever it is
represented by such a square filtered operator after padding fixed
stabilizer ancillas and accepting a specified stabilizer environment
state; a general discarded environment is discussed next.

## 2. Mixed filters and actual backwards readouts

For a flagged operation with Kraus operators \(K_a\) (operators may
already include the square roots of classical mixing probabilities)
and a code/effect \(E_a\) chosen separately for every flag,
\[
 \sum_a\langle K_a\psi|E_a|K_a\psi\rangle
 \ \le\
 \mu(\psi)^{1/4}
 \sum_a\|K_a\|_{P,1}^2\,\|E_a\|_{P,1}^{1/2}
                         (\operatorname{Tr}E_a^2)^{1/4}. \tag{4}
\]
Any output environment can be included and then resolved into Kraus
labels; the conclusion refers to the mass of the resulting
representation, not to the number of classical outcomes alone.
Taking \(E=|s\rangle\langle s|\) for a stabilizer \(s\) also gives
\(|\langle s|K\psi\rangle|\le \|K\|_{P,1}\mu(\psi)^{1/8}\).
Thus a bounded-weight stabilizer sum \(z=\sum_\ell c_\ell s_\ell\) has
\[
 |\langle z|K\psi\rangle|
 \le \Big(\sum_\ell|c_\ell|\Big)\,\|K\|_{P,1}\,\mu(\psi)^{1/8}.
\]
At nonnegligible \(\|K\psi\|^2\), such a sum cannot approximate the
normalized branch to constant Euclidean error if both coefficient
masses are polynomial and the input moment is exponentially small.
This conclusion does not require any bound on the Pauli mass of
the orthogonal projector onto the stabilizer atoms' span. It bounds
coefficient mass, not just the number of atoms.

Thus a polynomial collection of polynomial-mass filters and
low-rank, polynomial-mass codes cannot collectively capture
nonnegligible weight when \(\mu(\psi)\) is exponentially small.
Even many flags cannot help if the sum in (4) is still polynomial.
An explicit, cheap trace-out with exponentially many Pauli-mass
contributions can evade this condition. For example, resetting all
qubits by computational-basis measurement and conditional flips
has Kraus words \(|0^n\rangle\langle x|\), each of Pauli mass 1,
and exponentially many \(x\)'s. A succinct physical or classical
description of that operation is not a polynomial-burden
decomposition in (4). Pauli mass is not an unconditional lower
bound on the gate cost of a CPTP map.

At a cut of a circuit with forward state \(\psi_j\), let \(O_j\) be
the actual backwards \(Z\)-readout observable. Then \(O_j^2=I\)
and the two outcome projectors are
\[
 F_{j,\pm}=(I\pm O_j)/2,\qquad
 \|F_{j,\pm}\|_{P,1}\le (1+\|O_j\|_{P,1})/2.
\]
In fact equality holds because \(O_j\) is traceless. These are
exactly the mathematical projectors for the eventual outcome:
if \(\psi_{j+1}=G_{j+1}\psi_j\), then
\(F_{j+1,\pm}\psi_{j+1}=G_{j+1} F_{j,\pm}\psi_j\).
Thus choosing the actual observed branch is a well-defined
readout-specific trajectory. Nevertheless, if its probability
\(p_\pm\) is nonnegligible, every code \(Q\) capturing fraction \(q\)
of that conditional vector obeys
\[
 \|Q\|_{P,1}^2\,\operatorname{rank}Q
 \ \ge\ \frac{p_\pm^4q^4}
 {((1+\|O_j\|_{P,1})/2)^8\,\mu(\psi_j)}.                \tag{5}
\]
This implication uses exactly the promised actual low observable
mass, without assuming a projector model for \(O_j\). Adding a
coherent, readout-dependent gauge of polynomial Pauli mass does
not repair the bound: compose it with \(F_{j,\pm}\) as \(K\)
in (1), and use the submultiplicativity of Pauli mass. In contrast,
an explicitly factored high-mass gauge can be inexpensive as a
circuit and is outside this test.

## 3. A native constant-gap obstruction for each branch

Use the explicit selector family from
[Coherent tracking under a low-mass projector](https://github.com/mxym/math/blob/868a03b5efc5a8a8c038ff8a398ac39b7df99ac1/research/euclidean-tensor-geometry/theoretical-cryptography/FactorProjectorCover.md).
For completeness, it has \(m=2^k\) data qubits initialized as
\(Z^{b_i}T|+\rangle\), a coherent uniform binary address, and a target in
\(|0\rangle\). Apply a Hadamard to each data qubit and flip the target
by the addressed one. Each address condition uses only \(O(k)\)
qubits and dirty scratch exactly restored. Disjoint conditions and
local adjoint norms keep the actual backwards Pauli mass
polynomial at *every* native cut, as proved in that note. At the
cut before the data Hadamards,
\(\mu(\psi_j)=(3/4)^m\) by product multiplicativity and the one-qubit
Pauli expectations \(1,\pm1/\sqrt2,\pm1/\sqrt2,0\).

The actual \(Z\)-bias is \(m^{-1}\sum_i (-1)^{b_i}/\sqrt2\);
the all-zero and all-one sign assignments give opposite constant
biases, each outcome on either input still having probability at
least \((1-1/\sqrt2)/2\). Every data wire can affect the bias.
Hence (5) gives a lower bound of size \((4/3)^m/\operatorname{poly}(m)\)
on \(\|Q\|_{P,1}^2\operatorname{rank}Q\) for **either** actual readout
branch and even inverse-polynomial coverage. Equations (1) and (4)
then rule out first transforming those coherent branches by
polynomial Pauli-mass filtering and retaining substantial total
weight in such codes.

This example does not make the scalar readout itself difficult:
its bias is exactly the average of readily computable one-qubit
expectations. The distinction is the point. A method retaining the
coherent accept/reject vector, or low-mass filtered versions of it,
can be forced to keep high-magic data that a method retaining only
the output statistic need not remember. The remaining challenge
is to obtain that statistic for general explicit low-mass
observables without a branch-fidelity requirement, or to construct
a discard/gauge algebraically from gates with a proved readout
guarantee. The result does not rule out either strategy, and is
not a complexity-class separation.

## Reproduction

Run `python3 verify_factor_readout_filter.py` (standard library only).
The checker verifies the inequalities with exact fourth moments,
including non-Hermitian filters, mixed branch coverage and each
coherent readout branch on a small addressed circuit state. The
general statements and exponential bound use the proof rather
than extrapolating from the checker.
