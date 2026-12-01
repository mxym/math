# Constant all-cut Pauli mass and the cost of exact resolution

This note concerns deterministic simulation of a **single actual expectation**
from an explicit, unitary Clifford+\(T\) gate list. The input is \(|0^n\rangle\)
(or a specified stabilizer state for the upper bound), and the output is one
Pauli expectation, for example \(Z\) on an output qubit. Write
\[
 C=\sum_P c_P P,\qquad \|C\|_{P,1}=\sum_P |c_P|,\qquad
 \|C\|_{P,2}^2=2^{-n}\operatorname{Tr}(C^\dagger C).
\]
Paulis here are the Hermitian sign-free basis. An actual checkpoint is the
observable obtained by conjugating the output Pauli through precisely the
already processed native gates. We prove two complementary statements:

* With a fixed number \(b\) of contiguous **commuting banks of \(T\) axes**,
  a polynomial mass promise at the bank boundaries implies polynomial-time
  **exact** evaluation. There is no term cutoff, no bound on the number of
  \(T\) gates, and no dependence on a phase-merge count. One can omit the mass
  promise at the last bank.
* For unrestricted numbers of banks, exactly evaluating the same actual
  one-bit probability is \(\#P\)-hard even on explicit Clifford+\(T\) words
  whose actual observable has \(\|C\|_{P,1}\le\sqrt6\) at every native cut.
  The reduction hides the answer at exponentially fine resolution. It does
  not make additive-error simulation or a BQP-gap decision problem hard.

## 1. Bank description from the gate table

Write \(T^{\pm1}\) as a signed Pauli rotation \(\exp(i s\pi Z/8)\)
up to global phase (\(s=\mp1\) in the usual convention). Move all Clifford gates to the input in a
backward Heisenberg sweep by conjugating the signed Pauli axes of the
\(T^{\pm1}\)'s. This is an exact tableau computation, not a change of the
promised norm: at every corresponding cut the removed Clifford frame merely
signs and permutes the Pauli coefficients. Absorb the final input Clifford
into the specified stabilizer input. A bank is a contiguous subsequence whose
axes pairwise commute. Banks are not claimed to commute with other banks.
The maximal-prefix greedy partition is computable by pairwise binary
symplectic products and minimizes the number of contiguous banks: replacing
a first bank by the maximal prefix only removes a prefix from a valid
partition of the remaining word, then apply induction. No search for a
different circuit or a reordered word is needed. The axes in a bank can be
long and dependent; the native gates are still local.

## 2. Exact support across a commuting bank

Let \(W\) be the binary span of a bank's signed Pauli axis labels (signs
ignored in labels). Its symplectic form vanishes on pairs from \(W\).
Partition the current Pauli coefficient vector into cosets of \(W\).
In one coset \(\mathcal A\) all labels \(Q\) anticommute with the very same
list of bank axes. Therefore there is a common Clifford \(K_{\mathcal A}\)
such that the entire bank sends
\[
 Q\longmapsto Q K_{\mathcal A},\qquad
 K_{\mathcal A}=\prod_{\ell:\,Q P_\ell=-P_\ell Q}
                 \exp(i s_\ell\pi P_\ell/4).
\]
This follows by commuting each rotation past \(Q\); axes commuting with
\(Q\) cancel. The map preserves each coset and is orthogonal on its real
coefficient vectors (it is part of a unitary adjoint).

The Pauli coefficient vector of \(K_{\mathcal A}\) is supported on an affine
subset of \(W\), of dimension \(d_\mathcal A\), and all its nonzero
coefficients have magnitude \(2^{-d_\mathcal A/2}\). Here is a direct,
phase-aware way to find it. Choose independent commuting Hermitian
generators \(B_1,\dots,B_r\) for \(W\). Each included axis is a signed product
of generators; absorb that sign in \(s_\ell\), and let \(u_\ell\) be its vector
of exponents. On joint eigenvalue bits \(x\), the Clifford's eigenvalue is
\[
 \zeta_8^{\sum_\ell s_\ell} i^{q(x)},\qquad
 q(x)=-\sum_\ell s_\ell(u_\ell\cdot x)\pmod4,
 \quad \zeta_8=e^{i\pi/4}.
\]
A binary parity on the right is evaluated as 0 or 1. The polar form obeys
\(q(x+z)-q(x)-q(z)=2x^\top Mz\pmod4\), where
\(M=\sum_\ell u_\ell u_\ell^\top\) over \(\mathbb F_2\).
The squared magnitude of the normalized Walsh coefficient at \(y\) is
\(2^{-r}\sum_{z\in\ker M}i^{q(z)}(-1)^{y\cdot z}\).
On the radical \(q\) is additive and even. This sum is zero except on the
affine solution set of \(2y\cdot z+q(z)=0\bmod4\) for a radical basis, and
equals \(2^{-\operatorname{rank} M}\) on that set. Thus \(d_\mathcal A\)
and the support follow by binary elimination. To evaluate a nonzero
coefficient it suffices to sum over a complement of the radical, of
dimension \(d_\mathcal A\); all radical translates have exactly the same
phase for that \(y\). This yields a simple \(2^{O(d_\mathcal A)}\) per-coset
construction. It accounts for cancellations from dependent axes before
enumerating any exponential expansion in the number of axes.

Let \(v\) be the nonzero input vector on an occupied coset, and \(w\) its
output. Since a shifted Clifford expansion has coefficients of magnitude
at most \(2^{-d_\mathcal A/2}\), and the map preserves the Euclidean norm,
\[
 \|w\|_\infty\le 2^{-d_\mathcal A/2}\|v\|_1,\qquad
 \|w\|_1\ \ge\ 
 2^{d_\mathcal A/2}\frac{\|v\|_2^2}{\|v\|_1}. \tag{1}
\]
The second inequality is valid **with** interference, not a count of
uncancelled paths. Deceptively small coset inputs are the only way around
this rank test when the outgoing total mass is bounded.

## 3. A Galois lower bound and the algorithm

All actual coefficients lie in \(\mathbb Q(\sqrt2)\); let
\(\sigma:\sqrt2\mapsto-\sqrt2\). Each native adjoint action has an orthogonal
matrix over this field. It remains orthogonal under \(\sigma\), since its
orthogonality relations are field identities. Starting from the signed
Pauli, the real Galois-conjugate vector thus also has Euclidean norm 1.
If \((\sqrt2)^D c_P\in\mathbb Z[\sqrt2]\), then every **nonzero** coefficient
has
\[
 |c_P|\ \ge\ |c_P\sigma(c_P)|\ \ge\ 2^{-D}. \tag{2}
\]
Indeed the algebraic norm of the nonzero numerator is a nonzero integer,
and \(|\sigma(c_P)|\le 1\). This estimate does not assume that all real
coefficients have the same denominator parity.

Start with \(D=0\). Suppose the next boundary has actual mass at most
\(L\ge1\). Using (2) in (1), for every occupied coset
\(L\ge2^{d_\mathcal A/2-D}\), so \(d_\mathcal A\le2D+2\log_2 L\).
A conjugated Hermitian Pauli has real coefficients, hence its nonzero
entries from the common Clifford are exactly signed \(2^{-d_\mathcal A/2}\).
We can align the powers of \(\sqrt2\) across cosets by multiplication inside
\(\mathbb Z[\sqrt2]\) and update \(D\) by \(\max_{\mathcal A} d_\mathcal A\).
Consequently after \(j\) promised banks,
\[
 D_j\le (3^j-1)\log_2 L,\qquad
 |\operatorname{supp} C_j|\le L2^{D_j}\le L^{3^j}.
\]
For each represented nonzero coset, synthesize its common Clifford
expansion by the preceding algorithm, multiply the represented entries,
sum signed duplicates exactly, and continue. Neither the computation of
the occupied cosets nor this multiplication enumerates the ambient
Pauli space. Exact arithmetic has polynomial bit cost in gate-list size
(the native exponents are at most linear in the \(T\) count; integer
coordinates have bit length at most polynomial because both field
embeddings are bounded at actual cuts). The resulting running time is
\(\operatorname{poly}(N)\, L^{O(3^b)}\), where \(N\) encodes the explicit
list and width. If the promised polynomial bound is not supplied as a
number, fix the polynomial promise for the class and impose that resource
cap; the algorithm need not certify the promise.

The last bank can instead be handled without any outgoing norm promise.
For each represented input Pauli, calculate
\(\langle\psi|QK_\mathcal A|\psi\rangle\) as a single explicit Clifford
amplitude, including global phase, then sum the weighted answers.
For completeness, encode each quarter Pauli rotation as Clifford basis
changes and a phase gate with its known scalar \(\zeta_8^{\pm1}\); prepend
and append the known stabilizer preparation and its inverse. In the
resulting \(\langle0|\text{Clifford}|0\rangle\), each Hadamard introduces a
new path bit and a quadratic phase sign; each phase gate contributes
\(i^\ell\) for an affine parity \(\ell\); all current string bits and final
constraints are affine in the paths. Solve the final affine constraints.
The resulting mod-4 quadratic sum is polynomial time by eliminating a
variable: an odd diagonal coefficient gives a nonzero constant times
another phase on the parity coupling; an even coefficient gives a factor
of 2 and an affine constraint, which can be substituted. Affine
substitution preserves a mod-4 polynomial consisting of linear terms and
even quadratic terms. This proves the exact amplitude claim without a
coefficient or state oracle.

The fixed-bank result restricts the known transition described by
Zhang and Zhang, [Classical Simulability of Quantum Circuits with Shallow
Magic Depth](https://arxiv.org/abs/2409.13809): exact Pauli evaluation for
one \(T\) layer is polynomial without a mass promise, while without a
promise two \(T\) layers can already encode GapP-hard exact evaluations.
The increment here is the scale bound on all occupied cosets and the
resulting arbitrary **fixed** number of banks under checkpoint mass. It
does not assert an unconditional algorithm for two arbitrary layers.
In particular the above exponent is not polynomial in input size for a
general growing bank count.

## 4. Exact strong simulation is already hard at constant all-cut mass

We give an explicit uniform attenuation construction; no approximate
synthesis or hidden hard gate is needed. The near-identity commutator
mechanism is standard in [Solovay–Kitaev compilation](https://arxiv.org/abs/quant-ph/0505030);
here it is used only to make a nonzero exact native readout contrast small. Let \(V\) be any given
Clifford+\(T\) circuit on \(n\) bits with output flag \(a\); write \(p\)
for the probability of \(a=1\) on the all-zero input. Add a target bit \(t\).
We construct a polynomial-length one-qubit word \(R\), projectively
arbitrarily close to \(I\), such that
\[
 u = |\langle1|R X R^\dagger X|0\rangle|^2 >0.
\]
All comparisons and calculations of \(u\) are over the fixed field of
native matrices, with polynomial bit complexity.

Start with \(R_0=T\), choosing the global phase making it special unitary
for norm estimates. Then \(\|R_0-I\|<2/5\). For a noncentral near-identity
\(R_j\), choose a single-qubit Clifford \(D\) that sends its rotation axis
to a nonparallel one, and set \(R_{j+1}=[R_j,D R_j D^\dagger]\), where
\([A,B]=ABA^\dagger B^\dagger\). One of the quarter-turns about \(X,Z\)
always works, since each has only its own axis as an invariant real line.
Two noncentral special-unitary \(2\)-by-\(2\) matrices commute exactly
when their rotation axes are parallel; this follows directly from the
Pauli product and its cross-product commutator. Thus the new word is
nonidentity; its deviation satisfies
\[
 \|[A,B]-I\|=\|AB-BA\|\le2\|A-I\|\|B-I\|,
 \quad \|R_j-I\|\le\tfrac12(4/5)^{2^j}.
\]
It cannot be \(-I\). We can choose between the two candidates by exact
matrix equality; the initial global phase is immaterial in a commutator.
Taking \(2^j\ge4(n+5)\) at the first such \(j\) gives
\(\|R_j-I\|\le2^{-(n+5)}\) and word length \(O((n+1)^2)\).
A noncentral rotation this close to identity has a nonzero off-diagonal
entry in its three-dimensional Pauli rotation matrix (an orthogonal
diagonal matrix close to identity must be the identity). A known Clifford
permuting Pauli axes maps its input and output axes to \(X\) and \(Z\)
up to signs. After conjugating \(R_j\) by this Clifford, the \(Z\)
coefficient of \(R X R^\dagger\) is nonzero. Multiplying on the right by
\(X\) makes that coefficient the only off-diagonal contribution, which
proves \(u>0\).

Append the gate list
\[
 W=(I_a\otimes R)\,\mathrm{CNOT}_{a,t}\,
     (I_a\otimes R^\dagger)\,\mathrm{CNOT}_{a,t},
\]
where products act from right to left, to \(V\). This is exactly controlled
\(R X R^\dagger X\) and is the identity in the zero-control sector.
Consequently the output \(t\) has probability **exactly** \(up\).
Inside the appended gadget, the actual backward observable for \(Z_t\)
is block diagonal on \(a\), with two traceless Hermitian unitary
one-qubit blocks with real unit Bloch vectors \(v,w\). Its Pauli mass is
\[
 \sum_{\ell=x,y,z}\frac{|v_\ell+w_\ell|+|v_\ell-w_\ell|}{2}
 =\sum_\ell\max(|v_\ell|,|w_\ell|)\le\sqrt6.
\]
This includes every native cut inside the polynomial words for \(R\) and
\(R^\dagger\), not just cutpoints of a macro. Prior to the gadget,
\(\Delta=W^\dagger Z_tW-Z_t\) has
\(\|\Delta\|_\infty\le2\|W-I\|\le4\|R-I\|\).
At every earlier cut \(V\) acts only on the old bits, so \(Z_t\) is
unchanged and the other term is a unitary conjugate of \(\Delta\).
For \(n+1\) qubits,
\(\|\Delta'\|_{P,1}\le2^{n+1}\|\Delta'\|_{P,2}
\le2^{n+1}\|\Delta\|_\infty\); hence those cuts have mass at most \(5/4\).
Overall the actual bound is \(\sqrt6\).

For example, apply this wrapper to reversible evaluation of a Boolean
formula after Hadamards on \(r\) assignment bits. Toffoli is exactly
Clifford+\(T\), and the old flag probability is
\(\#\{\text{satisfying assignments}\}/2^r\).
An exact evaluator of the new one-bit probability allows exact division by
the efficiently computed nonzero \(u\) and recovers \(\#\mathrm{SAT}\).
Thus \(\#P\)-hardness already holds with a known constant all-cut
promise, under deterministic polynomial-time preprocessing and exact
arithmetic postprocessing. In particular a general **exact**
sparsification into explicit polynomial Pauli lists at every native cut,
sufficient for exact strong simulation, cannot follow from this
promise alone unless \(\mathrm{FP}=\# P\). For the same reason, a uniform
polynomial compiler that preserves the output **exactly** and always
produces the fixed-bank class of Sections 1–3 on these constant-mass
inputs would imply \(\mathrm{FP}=\#P\). This does not obstruct a compiler
certified only for bounded-error answers, nor one to a low coherent-merge
rank whose guarantee is only additive.

The new output contrast is exponentially small, by construction:
\(u\le4\|R-I\|^2\). A bounded-error simulator can ignore the hard part of
this example. The actual unresolved question is a polynomial-time
evaluation to constant or inverse-polynomial additive error on explicit
unrestricted words satisfying the all-cut polynomial mass promise, or a
general BQP-preserving compiler that gives a usable deterministic
contraction. Neither theorem resolves it, and the hardness statement
does not imply class separation.

## Reproduction

Run `python3 verify_factor_pauli_bank_resolution.py` (standard library
only). It checks the affine-radical formula against full exact Walsh
expansion, two overlapping coset inputs with the same Clifford and
signed interference, the conjugate norm and scale bounds on explicit
exact Clifford+\(T\) banks, and a small exact native attenuation wrapper.
The circuit families, runtime and hardness implications use the
proof above rather than an extrapolation from the checks.
