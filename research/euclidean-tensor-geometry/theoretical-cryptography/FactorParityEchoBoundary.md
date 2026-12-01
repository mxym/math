# A native-cut obstruction to low-codimension parity echo amplification

The [scalar echo amplifier](https://github.com/mxym/math/commit/b20696a165424c791155f1d35e74a47c5798c787)
uses one system register, coherent flags from tests of \(RS\), and a
final majority. Its rank-one input reflection can be replaced, at the
level of final probability, by an explicit family of high-rank parity
reflections. We show that this probability substitution **does not
preserve the all-native-cut Pauli mass promise** on general source
words. The result holds for arbitrary parity choices computed from
the complete source word, not just the proposed field hashes.

Here is the precise architecture. The all-zero input of the source
\(U\) is padded by \(|+\rangle_c|+\rangle_z\), and on the system
\[
 S=|0\rangle\langle0|_c\otimes U^\dagger Z_tU
           +|1\rangle\langle1|_c\otimes Z_z.
\]
For \(a_i\) the \(i\)-th flag, a forward test is \(H_{a_i}\),
controlled \(S\), controlled \(R_i\), \(H_{a_i}\).
Controlled \(S\) is compiled as **unconditional** \(U\), the
constant-size controlled middle gate, unconditional \(U^\dagger\).
The reflection \(R_i=2P_i-I\) is about a stabilizer code containing the
known padded input. Such a code is specified by \(k_i\) independent
binary parity checks in the padded input's Clifford frame. The tests
are performed in order, with separate idle future flags; only after
them does a reversible majority of an odd number \(r\) of flags
toggle a distinct output target. The checks may vary between
rounds, but are chosen nonadaptively given the word. Idle stabilizer
ancillas and restored scratch do not affect the result.

**Dichotomy.** There are native Clifford+\(T\) sources on \(m+O(1)\)
wires, of length \(O(m)\), with actual Pauli \(\ell_1\) mass bounded
by a constant at every native cut and with source bias
\(\beta=+1/2\) or \(-1/2\), for which:

1. If the echoed majority has error below \(1/4\), some round \(i\)
   must have an actual backwards observable of Pauli mass at least
   \(2^{1+m/2-k_i}/r\) at an inner source gate boundary.
2. With \(r=\operatorname{poly}(m)\) and \(k_i=O(\log m)\), in
   particular for any of the polynomial-field hash choices,
   polynomial mass at **every** native cut forces error at least
   \(1/4\). A deterministic list-average of such light words has the
   same cap. For a coherent seed kept as a control, a detecting seed
   forces the same native lower bound by taking its stabilizer block.

The error target is the amplified sign, not deciding whether the
unamplified source already has a constant bias. The proof also explains
why this is a limitation of the particular echoed native schedule,
rather than a lower bound for the easy source's readout probability.

## 1. A light source whose detecting parity is expensive in transport

Use \(m\ge2\) GHZ wires, with root wire \(\ell\), one source
selector \(b\), and output target \(t\). Prepare the GHZ state using
\(H_\ell\) and CNOT fanout, denoting the Clifford by \(C\), and prepare
\(b\) in \(|+\rangle\). Apply \(T\) to each GHZ wire, then Toffoli
with controls \(b,\ell\) and target \(t\). For \(\sigma=-1\) also flip
\(t\) conditioned on \(b=0\); for \(\sigma=+1\) omit this last flip.
These sign/Toffoli operations are exact on the three stated wires.
At the cut \(V\) immediately before the final local operations the
pulled \(Z_t\) is
\[
 O_V=Z_t\big(\sigma |0\rangle\langle0|_b+
                       |1\rangle\langle1|_b Z_\ell\big).
\]
Its mass is 2, it commutes with the data \(T\)'s, and the earlier
Cliffords preserve mass; the only non-Clifford cuts left to consider
are in the constant-size three-wire suffix, where the mass is at
most \(2^3\). Thus this bound is on **all actual source native cuts**.
Pulled to the original all-zero input, the observable is
\[
 O_0=Z_t\left(\sigma\frac{I+X_b}{2}
                       +\frac{I-X_b}{2}X_\ell\right),       \tag{1}
\]
since \(C^\dagger Z_\ell C=X_\ell\). Its actual bias is
\(\beta=\sigma/2\).

Write the padded input in its all-zero Clifford frame, using
\(H\) on \(c,z\). A stabilizer code containing this input is exactly
\[
 P_i=2^{-k_i}\sum_{w\in W_i} Z^w,\qquad \dim W_i=k_i .
\]
Indeed all its generators must be stabilizers of the known pure
input, so they are \(+Z\)-parities in this frame. Arbitrary
alternative input Clifford frames give the same family of
projections. Call a round *detecting* when some \(w\in W_i\)
has \(w_\ell=1\), that is, the checks exclude the singleton
coordinate \(e_\ell\).

At the cut \(V\), \(C\) transports \(Z_\ell\) to
\(X^{\otimes m}\), while each other GHZ input \(Z_j\) becomes
\(Z_\ell Z_j\). Thus the summands with \(w_\ell=1\) have
\(X\) or \(Y\) on **every** GHZ wire; the other summands have
only \(I,Z\) there. The two families still have disjoint
coefficient supports after the product \(T\)'s. Let \(J>0\)
count the summands in the first family. Before those \(T\)'s
they have distinct signed Pauli labels, hence their
coefficient squared Euclidean norm is \(J2^{-2k_i}\).
The tensor rotation of each \(X,Y\) pair is orthogonal with
entries of absolute value \(2^{-1/2}\). Consequently after
the \(T\)'s the squared norm is unchanged and each coefficient
has magnitude at most \(J2^{-k_i}2^{-m/2}\), allowing all
possible signed cancellations. The elementary
\(\|u\|_1\ge\|u\|_2^2/\|u\|_\infty\) bound (the same
unitary-entry mechanism as in finite
[uncertainty inequalities](https://arxiv.org/abs/2006.11206))
gives
\[
 \|VP_iV^\dagger\|_{P,1}\ge2^{m/2-k_i},\qquad
 \|VR_iV^\dagger\|_{P,1}\ge2^{1+m/2-k_i}.                  \tag{2}
\]
The reflection's identity term cannot cancel any coefficient
in this \(X/Y\)-only sector. Non-GHZ wires, which see just
constant-size Cliffords at this prefix, merely carry
distinct Pauli labels and do not change the inequalities.

## 2. Seeing (2) in the actual readout of any round

A large transported test would not by itself establish a
large **actual readout** checkpoint. To expose its coefficient,
take the cut inside round \(i\)'s unconditional \(U^\dagger\)
where the backwards traversal has passed \(V^\dagger\) and not
yet traversed the rest of that inverse. The other operations
already pulled from this test are its final \(H\) and
controlled \(R_i\). Use a product stabilizer matrix block of
the remaining full observable:

* Fix the \(i-1\) earlier flags to a computational pattern
  with vote sum \(d\) of magnitude at most 1, and fix the
  majority target to zero.
* Fix each of the \(f=r-i\) future idle flags in \(|+\rangle\).
  Its later first Hadamard sends it to zero, so its controlled
  operations are bypassed, and its later last Hadamard sends
  it back to \(|+\rangle\). Thus that flag contributes one
  independent fair vote in the compressed majority. No
  action on the shared system remains from those later tests.

Because \(r\) is odd, \(f\) and \(i-1\) have the same parity.
The compressed majority on the current flag is \(aI+bZ_{a_i}\),
where \(b=\Pr(\sum_{j=1}^f v_j=-d)\) with fair signs \(v_j\).
This is a central binomial mass and therefore
\(b\ge1/(f+1)\ge1/r\), including \(f=0\).
Pulling this actual block through the current final flag
Hadamard, controlled reflection, and \(V^\dagger\) gives
\[
             aI + bX_{a_i}\otimes VR_iV^\dagger .
\]
The displayed terms have disjoint flag support. Taking the
stabilizer block does not increase Pauli mass, so (2) now
lower-bounds the actual native operator by
\(2^{1+m/2-k_i}/r\). This argument isolates **any** detecting
test, not only the last test, and does not assume that one
test dominates the majority's physical probability. It also
applies after selecting a computational seed block for
nonadaptive code schedules. If polynomial mass is imposed,
any detecting test must therefore have
\(k_i\ge m/2-O(\log m)\) for polynomial \(r\), not \(O(\log m)\).

## 3. If every round misses that parity, its physical error is at least \(1/4\)

If no round is detecting, every \(R_i\) commutes with
\(X_\ell\). Equation (1) implies that \(S\) also commutes with
it. The all-zero state of this wire is an equal superposition
of the two \(X_\ell\) sectors; the outputs ignore this wire,
so the flag law is their equal mixture. The target \(t\)
remains zero in this input-frame computation, and all other
GHZ wires are idle here. In the sector \(X_\ell=-\sigma\),
equation (1) reduces to \(\sigma X_b\). With the padding's
\(H_c,H_z\) absorbed into the input frame, its signal is then
\[
 S_{\rm opp}=\sigma (I+X_c)X_b/2+(I-X_c)X_z/2 .
\]
The unitary \(J_0=Z_bZ_z\) fixes the all-zero state, commutes
with every parity reflection, and anticommutes with
\(S_{\rm opp}\). Hence conjugation by \(J_0\) sends *every*
\(R_i S_{\rm opp}\) to its negative. In the flag Hadamard
test the minus sign is an \(X\) on its output flag, so the
joint flag distribution in this sector is invariant under
complementing all flags. Odd majority is exactly fair.
Even if the other sector always reports \(\sigma\), total
success is at most \(1/2+1/4=3/4\).

The bound is tight as a probability limit among light tests
on this family. Use a reflection checking only \(b,c,z\)
in the padded input frame. In the aligned \(X_\ell=\sigma\)
sector this is a rank-one reflection on those three active
bits and the expectation of that sector's \(S\) is
\(\sigma/2\); the shared-register product flag law yields
success tending to 1. The opposite sector remains fair.
This last construction is genuinely native-light:
at completed tests the input-frame operator is supported
on the constant active bits and flag/work bits, and has
only \(I,X_\ell\) on the GHZ root. The source Clifford
prefix maps \(X_\ell\) to \(Z_\ell\) before any of the
product \(T\)'s, which leave it unchanged. Thus the inner
source traversals preserve the same \(2^{O(r)}\) mass
bound; the middle gates and controlled three-bit check
have constant support. Taking \(r=O(\log m)\) gives a
polynomial gate list and polynomial mass at every native
cut, but not error below \(1/4\).

This explains why increasing the field size in the previous
probability-only substitution is not a cure. Its low-error
seeds must contain a detecting code in this source family,
and that code has exponentially heavy native transport
at logarithmic codimension. More explicitly, in the canonical
input coordinates put \(\ell\) first in the field hash
polynomial: the missed singleton has polynomial \(1\), so
**every** field seed is detecting. In any other input
Clifford normalization the same singleton is just a different
nonzero computational label, since the relative Clifford
preserves the input's diagonal stabilizers. Its nonzero
polynomial excludes all but at most \(n_S-1\) seeds from
being light. The theorem does not apply to
a compiler that replaces the original source gate word,
interleaves it with reflections in a different schedule,
uses high-codimension reflections with separately analyzed
transport, or extracts an output statistic without testing
\(R_iS\). It proves neither general intractability of
low-mass scalar readouts nor a class separation.

## Reproduction

Run `python3 verify_factor_parity_echo_boundary.py` (standard library
only). The exact checks confirm the native source pullback on all
small basis columns, arbitrary check rowspaces' transported norm
bounds with signed cancellation, the balanced-flag extraction,
and actual majority symmetry under varying nondetecting codes.
