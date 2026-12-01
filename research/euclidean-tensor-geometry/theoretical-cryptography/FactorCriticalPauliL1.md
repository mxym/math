# What the critical Heisenberg Pauli norm does and does not certify

**Target.** Start from a specified computational-basis input, an
explicit list of bounded-locality gates, and one physical final
occupation bit. The standard task is the unrelativized
PromiseBQP-complete \(2/3\)-versus-\(1/3\) circuit readout. Let
\(O_j\) be its true observable after the first \(j\) successive
backward gate conjugations. The proposed critical promise is a
known polynomial bound
\[
                       \|O_j\|_{\mathcal P,1}\le L
                       \quad(0\le j\le T)
\]
on the sum of absolute Pauli coefficients. No coefficient,
support, or state oracle is allowed. This note gives an upper
bound at small **constant** \(L\), and two precise limits on
bridging from it to arbitrary \(L\). The full polynomial-\(L\)
case is not settled.

This is the order \(1/2\) case of the
[true Heisenberg entropy boundary](FactorOperatorRenyiBoundary.md),
since \(M_{1/2}(O)=2\log_2\|O\|_{\mathcal P,1}\) for a Hermitian
unitary in the normalized Pauli convention.

## 1. Deterministic readout in the near-minimal critical regime

Let \(1\le L<\sqrt2\), and define
\[
                       r=\frac{L+\sqrt{2-L^2}}2,\qquad s=L-r .
\]
If \(O\) is a Hermitian involution with \(\|O\|_{\mathcal P,1}\le L\),
the magnitude \(a\) of its largest Pauli coefficient is at least
\(r\). Indeed \(\|O\|_{\mathcal P,2}=1\) by purity of the
normalized Hilbert–Schmidt norm. First \(a\ge 1/L>L/2\); then
\(1\le a^2+(L-a)^2\) by putting the rest of the absolute mass
in a single term. This has precisely the displayed lower solution
on the dominant branch. The signed dominant Pauli \(P\) is unique.

A stronger conclusion than a normalized Hilbert–Schmidt estimate is
\[
                         \|O-P\|_{\rm op}\le\sqrt{2-2r}.              \tag{1}
\]
First the triangle bound in Pauli norm gives
\(\|O-P\|_{\rm op}\le L+1-2a\le1-\sqrt{2-L^2}<1\).
In the positive and negative eigenspaces of \(P\) write
\[
               O=\begin{pmatrix}A&B\\ B^\dagger&D\end{pmatrix}.
\]
This preliminary strict bound ensures \(A>0,D<0\). From \(O^2=I\)
we have \(A=\sqrt{I-BB^\dagger}\) and
\(-D=\sqrt{I-B^\dagger B}\).
Only the Pauli terms that anticommute with \(P\) contribute to the
off-diagonal block, so \(\|B\|_{\rm op}\le L-a\le s\).
The identity \((O-P)^2=2I-\{O,P\}\) is block diagonal and now gives
(1) since \(r^2+s^2=1\). If \(P\) is scalar, the preliminary
strict bound instead already gives \(O=P\).
The bound (1) is sharp as a static bound at every \(L<\sqrt2\):
take \(O=rZ+sX\) on one qubit.

The dominant labels are **not** supplied to the simulator.
Start at the known output Pauli. Given \(P_{j-1}\), obtain
\(P_j\) by selecting the nearest signed Pauli to
\(G_j^\dagger P_{j-1}G_j\) in the normalized Hilbert–Schmidt
metric. The true \(O_{j-1}\) and \(O_j\) are each at spherical
angle at most \(\arccos r\) from their dominant Pauli, so this
local gate calculation is at angle at most \(2\arccos r\) from
the next one. Distinct nonopposite signed Paulis are orthogonal.
If \(L<\cos(\pi/8)+\sin(\pi/8)\), it follows that the nearest
Pauli is uniquely the true dominant one. Its labels outside
the gate support are unchanged, and the search has only
\(2\cdot4^k\) choices for a \(k\)-local gate. A known fixed
positive margin to the threshold suffices for polynomial-bit
comparisons, and no tracking error accumulates in the selected
labels. This uses the local recovery mechanism of
[the nearby-Pauli analysis](FactorHeisenbergPauliBoundary.md)
with a new noncumulative physical error bound from \(\ell_1\).

Evaluate the final signed Pauli directly on the basis input.
For example:

* \(L\le5/4\) gives physical **bias** error strictly below \(1/3\),
  enough to distinguish the standard acceptance promises.
* \(L\le26/25\) gives bias error strictly below \(0.05\).

These comparisons include determining the actual labels using the
explicit gates, not assuming a decomposition. This is a deterministic
polynomial-time **promise** algorithm, not a polynomial-time test that
an arbitrary circuit satisfies its norm promise. A different,
unconditional check of any returned label trajectory can sum the
local residual bounds
\(\|G_j^\dagger P_{j-1}G_j-P_j\|_{\mathcal P,1}\), by telescoping;
that extra certificate can be loose even when the promised bound is
valid. Vanishing critical entropy at all primitive checkpoints
therefore gives deterministic P, unlike the known strict
above-half behavior. A reduction of arbitrary PromiseBQP with
this promise preserved would imply the ordinary \(BQP\subseteq P\)
as well; such a reduction is not supplied.

## 2. A polynomial-budget circuit with an exponentially dense signed tail

There are explicit fixed-alphabet, bounded-locality circuits
satisfying a certified polynomial bound at **every true primitive**
for which discarding all but polynomially many actual Pauli terms
cannot certify the physical bias, even at the exact final cutoff.
This is not about false estimated coefficients.

Use a many-control NOT on a target \(t\), with \(m\) controls
and borrowed scratch bits returned to their initial values.
A self-contained reversible compilation works even when
all scratch bits are dirty. Split the controls into two groups
with conjunctions \(f,g\), and borrow one bit \(a\) outside
their supports. The chronological sequence
\[
             X_a^f,\quad X_t^{ag},\quad X_a^f,\quad X_t^{ag}
\]
toggles \(t\) by \(fg\) and restores \(a\). Apply the same rule
recursively to each written controlled NOT, balanced so each
child's control count minus one is at most half its parent's,
rounded up. The leaves have at most two controls. With
\(D=\lceil\log_2(m-1)\rceil\) for \(m\ge2\), the depth is at most
\(D\), with at most \(D\) reused scratch bits and \(4^D\)
primitive classical gates. The verifier checks the word on
small dirty-scratch inputs independently of these identities.

At any actual elementary cut the remaining forward suffix is
at most \(3D+1\) complete controlled-NOT subwords: count the later
siblings at each ancestor of the cut. A complete subword
is a true many-control flip, including on arbitrary scratch.
It maps a \(Z\)-type Pauli to itself or to itself times
\(I-2\Pi_C\), where \(\Pi_C\) is the computational conjunction
projector. Since \(\|\Pi_C\|_{\mathcal P,1}=1\), that factor costs
at most 3 in diagonal Pauli norm. The measured \(Z_t\) remains
diagonal through all complete suffix subwords. Thus the genuine
checkpoint budget is at most \(3^{3D+1}\). To use a one-/two-qubit
native alphabet, expand the leaf Toffolis by the usual parity
CNOTs and single-site \(T,T^\dagger\) rotations of their cubic
phase, with target Hadamards. A partial leaf is a unitary on at
most three qubits and contributes at most an additional factor
\(64\) by \(\|U\|_{\mathcal P,1}\le8\).
These bounds, including the decomposition and scratch, are
computable directly from the explicitly compiled list.
Initial control \(X\) gates are ordinary Cliffords.

Use those initial \(X\)'s to put the active trigger at the
**all-zero** physical basis input. The exact pullback there is
\[
      O_T=Z_t\bigl(I-2|0^m\rangle\langle0^m|\bigr)
        =(1-2^{1-m})Z_t
                 -2^{1-m}\sum_{\emptyset\ne S}Z_t Z^S .
\]
It is identity on the scratch. The physical bias is \(-1\).
The terminal Pauli \(\ell_1\) is \(3-2^{2-m}\); the normalized
Hilbert–Schmidt distance from \(Z_t\) is only \(2^{1-m/2}\).
Yet retaining the dominant term and any other \(K-1\) exact
coefficients gives bias \(1-K2^{1-m}\). Without the dominant
term, a \(K\)-term list has magnitude at most \(K2^{1-m}\).
So no polynomial list of **original terms with unchanged
coefficients** approximates the physical bias here. All those
small coefficients have the same relevant sign on the actual
input. This excludes the generic critical-norm-to-truncation
implication, not structured projector compression, reweighted
approximations, or a white-box solver that recognizes the gate
pattern. The example itself has a simple classical answer.

## 3. A robust obstruction to an input-uniform stabilizer embedding

One cannot always bridge to a polynomial-\(L\) promise by a
stabilizer encoding that preserves the readout on all basis
inputs of a common logical work register.

For a Clifford isometry \(V\) adding stabilizer ancillas, every
\(V^\dagger P V\) for a physical Pauli is either zero or a signed
logical Pauli. Thus
\(\|V^\dagger O V\|_{\mathcal P,1}\le\|O\|_{\mathcal P,1}\).
This includes simply pinning spectator qubits to stabilizer
states; it explains why the strict above-half scaling argument
cannot suppress \(\ell_1\) of a full source observable by that
operation.

For a quantitative obstruction already with only **gap**
preservation, take \(f(x,y)=(-1)^{x\cdot y}\) on two \(m\)-bit
basis registers. One final-bit readout implements it by applying
a Toffoli for each input pair into a common output initialized
to zero. Let a physical observable \(O\) in a proposed
input-uniform isometric encoding have
\[
          f(x,y)\,\langle x,y|V^\dagger O V|x,y\rangle\ge\gamma
              \qquad\text{for every }x,y .
\]
The measured diagonal function \(g(x,y)\) has Walsh spectral
norm at most \(\|V^\dagger O V\|_{\mathcal P,1}\).
The normalized Walsh coefficients of \(f\) have uniform
magnitude \(2^{-m}\), as follows by summing the \(y\) register
first. Hence
\[
       \gamma\le \mathbb E(fg)
            \le 2^{-m}\|\widehat g\|_1
            \le 2^{-m}\|O\|_{\mathcal P,1}.
\]
Even constant-gap preservation forces exponential critical
norm in this model. The source function is deliberately
classically easy: the obstruction is to the **embedding**,
not to classical evaluation. It does not apply to a reduction
that consumes a known instance and recompiles its scalar from
scratch, uses a nonstabilizer encoding, or preserves only one
prescribed all-zero input. The general polynomial-\(L\)
simulation question and any such fully general compiler remain
open here. No external oracle, relative separation, or claim
of \(P=BQP\) is used.

The exact regression checks the geometry constants, the
dirty-scratch construction and all backward Pauli norms on
small words, the endpoint coefficients, and the flat
inner-product Walsh spectra. A larger test only compiles the
gate list, not the Hilbert space.

~~~sh
python -B verify_factor_critical_pauli_l1.py
~~~
