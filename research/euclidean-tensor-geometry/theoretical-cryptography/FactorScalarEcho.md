# Reusable scalar amplification: polynomial outer mass and a native-cut gap

The promise of interest is polynomial Pauli \(\ell_1\) mass of every
**actual** Heisenberg cut of a unitary gate list, not of a circuit with
large gates treated as black boxes. This note separates the two
notions for a direct, nonattenuated scalar amplification. It gives a
polynomial-mass amplifier at completed reflection calls, an explicit
native failure of that same construction, and a uniform way to
replace its rank-one input reflection by high-rank tests **for the
output probability**, not for the native mass guarantee.

For an explicit circuit \(U\), a stabilizer input \(|0\rangle\), and
one final \(Z_t\), let \(O=U^\dagger Z_tU\) and
\(\beta=\langle0|O|0\rangle\). Assume a constant promise
\(|\beta|\ge\gamma>0\). Write \(\|A\|_{P,1}=\sum_P|a_P|\) for the
coefficients in the Hermitian Pauli basis.

## 1. A reusable majority with fixed-degree mass in \(L\)

Use auxiliary system bits \(b,z\) initialized in \(|+\rangle|+\rangle\)
and let \(\psi=|0\rangle|+\rangle|+\rangle\) on the system. Set
\[
 S=|0\rangle\langle0|_b\otimes O+|1\rangle\langle1|_b\otimes Z_z,
 \qquad R=2|\psi\rangle\langle\psi|-I .
\]
Implicit identities are harmless. Then \(S\) is a Hermitian unitary,
\(\langle\psi|S|\psi\rangle=x=\beta/2\), and
\(\|S\|_{P,1}\le \|O\|_{P,1}+1\). The factor \(1/2\) is fixed
and keeps \(|x|\le1/2\), not an exponentially weak signal. The
controlled-\(S\) call can be compiled using **unconditional** \(U\)
and \(U^\dagger\), with a constant-size controlled middle gate
\[
 D=|0\rangle\langle0|_b\otimes Z_t+|1\rangle\langle1|_b\otimes Z_z,
 \qquad S=U^\dagger D U .
\]
There is no controlled-\(U\) black box. Controlled \(R\) is a
multi-controlled sign with a known Clifford input frame, and
has an explicit polynomial native compilation using restored dirty
scratch. The scratch can be restored for *every* basis state:
split controls into \(A,B\), flip a dirty bit conditional on \(A\),
and toggle the target conditional on that bit and on \(B\); the
four-gate echo cancels the old dirty bit. Balanced recursion ends
with Toffoli. The \(R\) sign uses a target Hadamard and the appropriate
known phase on its control. We do not infer a mass bound inside
this large sign from its synthesis.

Apply \(r\) Hadamard tests of the **same** \(RS\) to the one system
register, each with a fresh flag and with its final Hadamard. Take
\(r\) odd and compute the majority of these flags into a separate
target by a reversible circuit on \(O(r)\) flag/work bits. No
measurement or input replacement is needed inside the word.
This uses familiar two-reflection geometry from
[in-place amplification](https://arxiv.org/abs/0904.1549); the
mass accounting below is the point here.

Indeed \(K=\operatorname{span}\{\psi,S\psi\}\) is invariant.
In the orthonormal basis
\(\psi,\xi=(S\psi-x\psi)/\sqrt{1-x^2}\), \(RS\) has eigenvalues
\(x\pm i\sqrt{1-x^2}\). In each eigenvector sector a Hadamard
test outputs a \(Z\)-flag with mean \(x\); every flag has the same
law and the tests are independent conditional on the eigenphase.
The two conditional flag distributions coincide, and cross
terms vanish when the system is traced out. Thus the observed
flag law is **exactly** the product Bernoulli law of mean \(x\),
even though all flags use the same system. A Chernoff bound
amplifies the sign to error \(\epsilon\) for
\(r=O(\gamma^{-2}\log(1/\epsilon))\). One may compute majority
by its truth table using dirty-scratch reversible controlled
flips on \(O(r)\) wires; for constant \(\gamma\) this gate
count is polynomial in \(1/\epsilon\).

Let \(a=O(r)\) count auxiliary flag, work and output bits
which are not idle at completed calls. At every cut between
completed controlled-\(R\) or controlled-\(S\) calls, and through
the flag-only part, the actual backwards output has the form
\[
 A_+\otimes (I+S)/2+A_-\otimes (I-S)/2+
    \sum_{j,k=0}^1 B_{jk}\otimes |u_j\rangle\langle u_k|,\quad
    (u_0,u_1)=(\psi,\xi).                                  \tag{1}
\]
This follows by reducing all system gates on \(K^\perp\) to
the scalar actions \(R=-1,S=\pm1\) on its two sectors. The
baseline on the whole system is the first two terms, with
\(\|A_\pm\|_{\rm op}\le1\); the discrepancy is supported on
\(K\), with each entry satisfying \(\|B_{jk}\|_{\rm op}\le2\).
Equivalently the \(A_\pm\) can be defined by the flag evolution
with the respective scalar calls, even if an outside sector is
empty. Idle dirty scratch is an identity tensor at these cuts.

In a Clifford basis starting at \(\psi\) the amplitude \(\ell_1\)
mass of \(S\psi\) is at most \(\|S\|_{P,1}\), because a Pauli moves
a basis vector to a single coordinate. A computational dyad
\(|y\rangle\langle v|\) has Pauli mass 1, so each dyad in (1)
has Pauli mass \(O((1+\|S\|_{P,1})^2)\). For the \(a\) small
flag/work bits, normalized Hilbert–Schmidt to \(\ell_1\)
bounds each block's mass by \(2^a\) times its operator norm.
Consequently (1) has actual mass
\[
   2^{O(r)}\,O\big((1+\|O\|_{P,1})^2\big).                  \tag{2}
\]
In particular with constant gap and inverse-polynomial error
this is polynomial if the original mass is polynomial. The
exponent of the original mass does not grow with the number of
uses of \(U\). This is a **completed-call** guarantee, not
closure of the native all-cut promise.

More generally let \(V_j\) be a native prefix of the original
\(U\), \(S_j=V_jSV_j^\dagger\), and \(\psi_j=V_j\psi\).
At any native cut in either \(U\) or \(U^\dagger\) inside the
unconditionally compiled controlled-\(S\) above, apply (1) to
the appropriate macro boundary and conjugate by \(V_j\).
The dyads now are linear combinations of \(\rho_j\),
\(S_j\rho_j\), \(\rho_j S_j\), \(S_j\rho_j S_j\), with
\(\rho_j=|\psi_j\rangle\langle\psi_j|\) and bounded scalars.
Thus a sufficient local estimate is
\[
 2^{O(r)}\,O\big(1+\|S_j\|_{P,1}
                  +(1+\|S_j\|_{P,1})^2\|\rho_j\|_{P,1}\big).
 \tag{3}
\]
The original all-cut observable promise bounds \(\|S_j\|_{P,1}\)
but need not bound the state projector in (3). Nor does (3)
assert anything about intermediate gates in controlled-\(R\).

## 2. Native failure at a specified cut, even though all outer calls are light

For an exact source family choose \(m\) spectator wires and
\[
 U=B_t\otimes (TH)^{\otimes m},
\]
where \(B_t=I\) or \(X\) gives \(\beta=+1\) or \(-1\).
The original native backwards observable always has mass 1;
the factors never interact. After applying \(U\) to \(\psi\),
the spectator factor is \((T|+\rangle)^{\otimes m}\), with
pure-state Pauli mass \(((1+\sqrt2)/2)^m\).

Use the forward order controlled-\(S\) then controlled-\(R\)
in each test of \(RS\), as above. At the **last** flag test,
fix the preceding \(r-1\) flags as a balanced computational
pattern and the majority target as \(|0\rangle\) for taking
a matrix block. The previous flags do not participate in that
last test, so the pulled majority on this block is the last
flag's \(Z\). This restriction is just a lower-bound device; it
need not be the actual flag state. Taking a product
stabilizer diagonal block of the operator cannot increase
Pauli mass, since it sends each Pauli to zero or a signed
Pauli on the remaining bits. Across the test's final Hadamard,
controlled-\(R\), and the following backwards traversal of
the whole \(U^\dagger\) part of controlled-\(S\), this block is
\[
             X_{\rm flag}\otimes U R U^\dagger .
\]
This is an actual gate boundary in the proposed word, just
before \(U^\dagger\) in forward time. Thus the full observable's
mass is at least
\[
 \|2|U\psi\rangle\langle U\psi|-I\|_{P,1}
 =1+2\big((1+\sqrt2)/2\big)^m-4/d_S ,
\]
where \(d_S\) is the system dimension. The same proof gives a
scoped barrier to replacing \(R\) by \(2\Pi-I\) of polynomial
rank containing \(\psi\) in this schedule: \(U\Pi U^\dagger\)
then contains \(U\psi\), so the moment inequality from
[the projector-cover result](https://github.com/mxym/math/commit/868a03b5efc5a8a8c038ff8a398ac39b7df99ac1)
gives
\[
 \|U\Pi U^\dagger\|_{P,1}^2\,\operatorname{rank}\Pi
       \ \ge\ (4/3)^m .
\]
The corresponding reflection has mass at least
\(2\|U\Pi U^\dagger\|_{P,1}-1\).
This lower bound is for the actual echoed compiler and its
rank-preserving replacement, **not** a complexity lower
bound for this easy source. Removing these spectators or
correlating the physical calls differently is not ruled out.
The same reflected block occurs at an arbitrary original prefix
\(V_j\) during that backwards \(U^\dagger\) traversal, with
\(V_jRV_j^\dagger\) in place of \(URU^\dagger\). In particular
one can use the polynomial-mass
[address selector source](https://github.com/mxym/math/blob/868a03b5efc5a8a8c038ff8a398ac39b7df99ac1/research/euclidean-tensor-geometry/theoretical-cryptography/FactorProjectorCover.md):
every data wire can influence the constant-gap readout, yet
at the cut before routing, every data factor is a product
magic state and this compiler has the same exponential lower
bound. Thus explicit unused wires are not essential to the
failure of the stated schedule.

## 3. Gate-independent high-rank substitutes: the scalar guarantee only

There is no probability-level necessity to reflect about a
rank-one subspace. Conjugate the known input Clifford frame so
\(\psi=|0^{n_S}\rangle\). For each \(\alpha\) in a binary field
\(\mathbb F_q\) define the computational projector
\[
 H_\alpha=\sum_{\substack{y\in\{0,1\}^{n_S}\\
              \sum_{j=0}^{n_S-1} y_j\alpha^j=0}}
                |y\rangle\langle y| .
\]
It is a stabilizer-code projector specified by at most
\(\log_2 q\) binary parities, contains \(\psi\), and has rank at
least \(2^{n_S}/q\). For any nonzero label \(y\), its nonzero
polynomial has at most \(n_S-1\) roots. This is the elementary
polynomial-evaluation hashing used in
[small-bias constructions](https://epubs.siam.org/doi/abs/10.1137/0222053).
For the unknown unit vector \(\xi\perp\psi\) in Section 1, this
therefore guarantees
\[
 \frac1q\sum_\alpha \|H_\alpha\xi\|^2\le n_S/q.
\]
Replace every controlled-\(R\) by controlled
\(R_\alpha=2H_\alpha-I\), using the **same** \(\alpha\) throughout
one amplified word. On the ideal trajectory the system lies
in \(K\) even when entangled with its flags. Put \(e_\alpha=\|H_\alpha\xi\|\).
Writing \(P\) for projection onto \(K\) with arbitrary flag
registers, the in-plane block of the controlled-reflection
difference has operator norm at most \(2e_\alpha^2\):
the \(\psi\) row and column vanish and
\(\langle \xi|H_\alpha|\xi\rangle=e_\alpha^2\).
The two off-plane coupling blocks have norm at most
\(2e_\alpha\), and all the other operations preserve \(P\)
exactly. Hence the actual outside norm after \(j\) replaced
reflections is at most \(2j e_\alpha\); the error of the
actual in-plane vector from the ideal vector increases by
at most \(2e_\alpha^2+2e_\alpha(2(j-1)e_\alpha)\) at step \(j\).
It is therefore at most \(2r^2 e_\alpha^2\) at the end.
The output effect acts only on flags, so its cross terms
between the system plane and its complement vanish. The
absolute **scalar probability** error is at most twice the
in-plane error plus the squared outside norm, hence
\(8r^2 e_\alpha^2\), rather than the usual vector hybrid's
\(O(r e_\alpha)\) bound. Averaging over the explicit list
of all \(\alpha\)'s costs at most \(8r^2 n_S/q\) in additive
error. Choose the power of two \(q\) of order \(n_S r^2/\epsilon\),
with ideal amplifier error at most a fixed fraction of
\(\epsilon\). The list of modified circuits is constructible
deterministically in polynomial time, without coefficients
of \(S\psi\), and averaging the physical outputs retains
the amplified gap. One can also realize the average in a
single coherent circuit by a uniform seed register kept
as a control and ignored at output. Neither description is
a classical algorithm to evaluate those outputs.

Unlike the rank-one reflection, \(R_\alpha\) has a large
plus-sector, so the rank lower bound in Section 2 does not
exclude it. But neither the Pauli mass of the transported
test \(V_j H_\alpha V_j^\dagger\) nor the macro bound (2) for
the modified word follows from this probability argument.
The ideal two-dimensional invariant space is generally
not invariant under \(R_\alpha\). A deterministic compiler
preserving polynomial mass on **all native cuts** for
general low-mass readouts remains open. The results separate
a genuine scalar amplification from the still-missing
native mass bridge.

## Reproduction

Run `python3 verify_factor_scalar_echo.py` (standard library only).
The checker verifies the shared-system Bernoulli law on exact
algebraic states, the pulled controlled-reflection mass at
the nested native cut, and the explicit field-hash collision
and scalar versus vector squared-leakage bounds. These small exact checks do not
substitute for the proofs of (2), the native lower bound, or
the parallel list construction.
