# A fixed-input communication barrier for critical Pauli-norm compilers

The [critical Pauli-norm result](FactorCriticalPauliL1.md)
gave a deterministic simulation for near-minimal true
Heisenberg \(\ell_1\) and a barrier for a stabilizer encoding
that preserves all input states of one logical data register.
The latter does not address an all-zero-input reduction with
a nonstabilizer encoder. Here is a barrier to a precise such
route: **separate, source-dependent preparations followed
by one common compiled suffix**. Local preparation may be
arbitrarily nonstabilizer, may use arbitrary preshared
entanglement, and may communicate quantum bits in both
directions.

For a family of explicit all-zero-input circuits, each with
one measured physical bit, a compiler in this model cannot
preserve a constant decision gap while jointly using
polynomial critical Pauli norm and sublinear preparation
communication. The lower bound concerns an **actual**
Heisenberg checkpoint, not a coefficient count or a precision
oracle.

## 1. The compositional bridge being tested

Take two classical \(m\)-bit labels \(x,y\). The source
gate list starts all zero, prepares \(x,y\) by specified
\(X\) gates, then computes their inner product mod two with
one Toffoli into the output per pair. Its exact physical
readout bias is
\[
                            F_{xy}=(-1)^{x\cdot y}.
\]
Thus each instance is a separate explicitly described circuit
on a **fixed** basis input, not a promise of code fidelity on
an unknown quantum data state.

Suppose a compilation writes a different prefix for each
\(x,y\), followed by one common suffix \(D_m\) independent
of those labels. At the prefix-to-suffix boundary partition
the physical register between Alice and Bob. Initially they
can share any state independent of \(x,y\); Alice can compile
any local operations depending on \(x\), Bob any depending
on \(y\). Their prefix can exchange at most \(q\) qubits in
a fixed, possibly interactive and input-padded schedule.
For the true state \(\rho_{xy}\) at this boundary let
\[
              O=D_m^\dagger Z_{\rm out}D_m,\qquad
              L=\|O\|_{\mathcal P,1}.
\]
The claimed approximation may preserve just the standard
decision gap, not the exact bias. In fact only its condition
averaged over independent uniform \(x,y\),
\[
                        \mathbb E_{x,y}\,
                        F_{xy}\operatorname{tr}(\rho_{xy}O)
                        \ \ge\ \gamma>0
\]
will be needed. Then necessarily
\[
                      \boxed{\,L\ge\gamma\,2^{m/2-q}\,}.             \tag{1}
\]
With polynomial-size output, a polynomial upper bound at
all checkpoints in particular bounds \(L\), and therefore requires \(q\ge m/2-O(\log m)\)
at fixed positive margin. If the only cross-partition interactions
are \(b\) genuinely two-sided two-qubit prefix gates, moving one of those
qubits to the other side and back gives a protocol with
\(q\le2b\), and hence \(b\ge m/4-O(\log m)\).

## 2. A squared-norm communication bound for each physical Pauli

Purify the shared starting state \(|\psi\rangle\), and
keep local environments and measurement flags if needed.
Each local operation can then be an isometry. Split the
\(q\) sent qubits into basis indices \(s\). Inserting their
resolutions of the identity gives the exact, **coherent**
final ket
\[
             \sum_{s\in\{0,1\}^q}
                   (A_s(x)\otimes B_s(y))|\psi\rangle .
\]
This is not an independent classical sampling over \(s\).
A sent slot gives a row slice for the sender and a basis
injection for the receiver. Each accumulated local map depends
only on that party's own label and the selected slots.

For one party suppress the input label and write \(e,r\)
for qubits sent and received. The maps satisfy
\[
 \sum_s A_s^\dagger A_s\ \preceq\ 2^r I,\qquad
 \sum_s A_s A_s^\dagger\ \preceq\ 2^e I.                    \tag{2}
\]
Initially both sums are the identity. Local isometries
preserve the first bound and do not increase the second.
When sending a qubit, the slices \(S_i=\langle i|\otimes I\)
satisfy \(\sum_iS_i^\dagger S_i=I\) and
\(\sum_iS_iS_i^\dagger=2I\), so only the second bound doubles.
When receiving, the injections are the adjoints and only the
first doubles. This proves (2) for arbitrary interactive
prefixes.

Any physical Pauli is \(P=P_A\otimes P_B\) across the
partition (and is identity on any purifying environment).
Its expectation \(p(x,y)\) has the factorization
\[
 p(x,y)=\langle u_x,v_y\rangle,
\]
taking direct sums over pairs \(s,t\) with entries
\[
 \begin{split}
  (u_x)_{s,t}&=((A_s^\dagger P_A A_t)^\dagger\otimes I)|\psi\rangle,\\
  (v_y)_{s,t}&=(I\otimes B_s^\dagger P_B B_t)|\psi\rangle.
 \end{split}
\]
By (2), summing over the first index and then the second
bounds either squared norm by \(2^{e+r}=2^q\). For example
the sum of \(R_{s,t}^\dagger R_{s,t}\) for
\(R_{s,t}=A_s^\dagger P_A A_t\) is at most
\(2^e\sum_t A_t^\dagger A_t\preceq2^qI\); the version
with \(R_{s,t}R_{s,t}^\dagger\) is identical after swapping
the two indices. The initial state may be entangled across
the cut, so this is stronger than a rank bound on a classical
transcript matrix.

Stack the \(u_x,v_y\) in their label order. For the
\(2^m\times2^m\) inner-product sign matrix \(F\),
\(F F^\top=2^m I\) by binary character orthogonality. Thus
\[
       |\mathbb E_{x,y} F_{xy}\,p(x,y)|
          \le 2^{-2m}\|F\|_{\rm op}
                      \Big(\sum_x\|u_x\|^2\sum_y\|v_y\|^2\Big)^{1/2}
          \le 2^{q-m/2}.
\]
Finally expand the **actual** \(O=\sum_P a_P P\). Apply
the last inequality termwise and sum \(|a_P|\), whether or
not there is an efficient way to find its nonzero terms. This
proves (1) with no coefficient oracle.

The argument is robust: if the original preparations are
only approximated on average by a \(q\)-communication model
with \(\mathbb E\|\rho_{xy}-\widetilde\rho_{xy}\|_1\le\delta\)
in trace norm, (1) holds with \(\gamma-\delta\) for
\(\delta<\gamma\). This is because \(\|O\|_{\rm op}=1\);
the approximation error is not multiplied by \(L\).

## 3. Sharpness and what remains open

The per-Pauli correlation exponent is sharp for even \(m\)
and \(0\le q\le m/2\). Preshared Bell pairs and dense coding
send the first \(2q\) bits of \(x\) using \(q\) qubits; their
inner-product contribution can be computed locally by Bob.
For the remaining \(m-2q\) coordinates, use a local
quadratic bent sign on each side. Its normalized Walsh
transform is the same sign multiplied by \(2^{-(m-2q)/2}\),
giving exactly the displayed inner-product correlation.
This sharpness concerns one coefficient's correlation,
not a compiler attaining constant pointwise margin at
every intermediate value of \(q\).

At \(q=m/2\) all bits are decoded. Alice's two-bit Bell
encodings are Pauli gates, Bob's decode is Clifford, and
Bob forms the parity by CNOTs chosen from his known \(y\).
The common suffix can be the identity, with exact
pointwise margin one and Pauli norm one at every actual
checkpoint in this family. Preshared pairs can themselves
be made by explicit common Clifford gates on zero input.
This checks that the message count scale in (1) cannot be
raised as a function of \(m\) for bounded \(L\) in this model.

The proof uses an explicit classically easy source
family to obstruct a **universal compositional** bridge,
not an oracle separation or a classical hardness assumption.
A general compiler processing the whole known source
instance jointly may change the suffix with \(x,y\), or
otherwise break this preparation boundary; this theorem
does not forbid that. No deterministic polynomial solver
for the full known-polynomial-\(L\) promise, and no
PromiseBQP-hardness at that promise, is obtained.
The ordinary unrelativized P versus BQP question is
unchanged.

The regression checks exact coherent transcript decompositions
and squared-map sums for several entangled interacting
protocols, the correlation bound and its sharp examples,
and the Bell decoding identity. The proof and the bound
use no query model for the source computation.

~~~sh
python -B verify_factor_critical_l1_communication.py
~~~
