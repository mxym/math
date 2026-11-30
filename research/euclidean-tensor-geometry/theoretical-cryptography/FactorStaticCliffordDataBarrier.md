# Exponential loss at a one-copy static Clifford data port

A proposed route from general Clifford+\(T\) circuits to the [static receiver](FactorCliffordCoherentPorts.md) would replace adaptive non-Pauli corrections by fixed Clifford operations, input-independent magic resources, and unrestricted classical decoding of the static outcomes. A composable version of that route must handle an **unknown quantum data register supplied once**, not just a particular data state whose description is available for global recompilation. In this one-copy model there is an explicit obstruction even for a single output bit:

* There are individual orthogonal **product** inputs labelled by \(s\in\{0,1\}^n\), and a uniformly generated \(O(n)\)-size Clifford+\(T\) circuit which returns \(\operatorname{parity}(s)\) with certainty.
* Every static Clifford protocol on the same data port, allowing **arbitrarily many and arbitrarily entangled input-independent quantum ancillas** and arbitrary classical decoding, succeeds with probability at most \((1+(25/32)^{n/2})/2\) on the uniform label. In particular, no such protocol has a worst-case constant decision gap.
* For a protocol with an abort option, if its average probability of keeping a run is \(q>0\), its average success conditioned on keeping the run is at most
\[
 \frac12+\frac{(25/32)^{n/2}}{2\sqrt q}.
\]
A constant gap therefore requires an exponentially small keep probability. More generally an adaptive protocol that uses at most \(L\) distinct complete outcome-dependent **quantum schedules** has signed decision correlation at most \(\sqrt{L}(25/32)^{n/2}\).
* The same phenomenon also holds in the **usual** single-qubit \(T|+\rangle,T|-\rangle\) basis, with an explicit cubic four-label predicate XORed over \(t\) blocks, \(n=4t\). The corresponding static correlation cap is \(2^{-t/2}\), and the keep/branch bounds use the same replacement.

These are information bounds on a proposed **local compilation rule**, not a classical time lower bound. In particular they do not address a simulator allowed to see the classical input and the full preparation circuit, change the architecture globally, or obtain additional preparations of the unknown data.

## 1. A covariance bound with normalization included

The input data has dimension \(d=2^n\). A static protocol adjoins any fixed density matrix, applies a fixed Clifford, and measures some computational output coordinates. Any predetermined Clifford sequence with Pauli measurements can instead coherently record all the outcomes and perform a single terminal computational measurement: map each measured Pauli to a bit temporarily, copy that bit to a fresh clean wire by Clifford gates, undo the temporary basis change, and never access the archival wire again. Discarded or reset wires may likewise be saved and replaced by new zero wires. There is no conditioning on a quantum outcome at this stage. Independent random preselection of the static protocol is allowed by conditioning on the random seed.

Write \(E_y\) for the effective data POVM of the raw record. If \(P_g\) is a Hermitian representative of the Pauli labelled by \(g\in\mathbb F_2^{2n}\), propagate \(P_g\otimes I\) through the fixed Clifford. Its \(X\) bits on the measured coordinates give a shift \(\ell(g)\) of the record, independently of the ancilla state, so
\[
                        P_g E_yP_g=E_{y+\ell(g)}.
 \tag{1}
\]
No injectivity or surjectivity of \(\ell\) is assumed. The identity follows by comparing the two outcome distributions on an arbitrary input density matrix.

Let \(\{|v_s\rangle\}_{s=0}^{d-1}\) be an orthonormal input basis and \(f(s)\in\{\pm1\}\) the desired label. Set \(O=\sum_s f(s)|v_s\rangle\langle v_s|=\sum_p o_pP_p\), where \(o_p=d^{-1}\operatorname{tr}(P_pO)\) under the Hermitian Pauli convention. For each outcome, the decoder may output either sign or abort, with arbitrary classical randomization. Put \(e_y=\Pr[\text{not abort}\mid y]\in[0,1]\) and \(h_y=\Pr[+\mid y]-\Pr[-\mid y]\), so \(|h_y|\le e_y\). With \(w_y=\operatorname{tr}(E_y)/d\) and \(\sigma_y=E_y/\operatorname{tr}(E_y)\) for \(w_y>0\), uniform \(s\) gives
\[
 q=\mathbb E_{y\sim w}e_y,\qquad
 B=\mathbb E_{y\sim w}h_y\operatorname{tr}(O\sigma_y).
\]
Here \(B\) is the signed success minus failure *before* dividing by \(q\). The maximally mixed input induces \(w\), invariant under (1). Average over uniformly random \(g\) to rewrite \(B\) as
\[
            \mathbb E_{y\sim w,g}
               h_{y+\ell(g)}\operatorname{tr}(OP_g\sigma_yP_g).
\]
Pauli conjugation changes the sign of \(P_p\) by the character \((-1)^{[g,p]}\) of the nondegenerate symplectic form. With \(s_{y,p}=\operatorname{tr}(\sigma_yP_p)\), orthogonality gives
\[
 \mathbb E_g\left|\operatorname{tr}(OP_g\sigma_yP_g)\right|^2
      =\sum_p o_p^2s_{y,p}^2
      \le \bigl(\max_p|o_p|\bigr)^2d\,\operatorname{tr}(\sigma_y^2)
      \le d\bigl(\max_p|o_p|\bigr)^2.
\]
Since \(h_y^2\le e_y\), Cauchy–Schwarz proves
\[
           \boxed{|B|\le D(O)\sqrt q,\qquad
                   D(O)=\sqrt d\,\max_p|o_p|.}
 \tag{2}
\]
Equivalently, success conditioned on retention is \(1/2+B/(2q)\). If the circuit and its decoder are independently randomized, the same bound follows by averaging and using concavity of the square root, or directly by including the random seed in the raw record. In particular, this argument allows the actual retention probabilities to differ between the two classes or between individual input states.

A useful exact qualitative consequence: a *sharp* two-valued observable \(O\) can be measured by a static protocol on all states iff its nonzero Pauli labels mutually commute. In one direction its sharp spectral projector \(Q=(I+O)/2\) is a coarse-graining of \(E_y\). Any effect with positive coefficient in \(Q\) is supported on \(Q\), and any with positive coefficient in \(I-Q\) is supported on \(I-Q\); a nonzero effect cannot have both. Thus every \(E_y\) commutes with \(Q\). Every Pauli translate of \(Q\) is another coarse-graining of the same raw POVM, by (1), so all translates of \(Q\) commute pairwise. Fourier extraction of each \(o_pP_p\) from the translates of \(O\) proves the support condition. Conversely a Clifford can diagonalize a commuting Pauli subgroup, and its computational outcomes determine the eigenvalue of \(O\) by classical postprocessing. This characterization has no classical time bound. The sharp-compatibility step and orbit formalism are standard; the quantitative receiver restriction here uses (2).

## 2. Two exact uniform families

First take \(M=UXU^\dagger\), where \(U\) applies negative \(\pi/4\) Bloch rotations around the axes \(Y,X,Y,Z,X,Y,Z\), in that chronological order. Each is a Clifford conjugate of \(T^\dagger\) up to a global phase. The coordinate change about axis \(j\), on the remaining cyclic coordinates \(u,v\), is \((u,v)\mapsto((u+v)/\sqrt2,(v-u)/\sqrt2)\). Starting from \(X\) this gives
\[
             M=\left(\frac18+\frac{5\sqrt2}{16}\right)X+
               \left(\frac58-\frac{\sqrt2}{16}\right)Y+
               \frac58 Z .
\]
All three coefficients are nonnegative and at most \(5/8\). Supply \(|v_s\rangle=\bigotimes_i UZ^{s_i}|+\rangle\). Apply \(U^\dagger\) on each wire, measure \(X\), and take the parity of the outcomes to read \((-1)^{\sum_i s_i}\) exactly; Clifford+CNOT gates can accumulate the parity in one output wire. The target is \(O=M^{\otimes n}\), with Pauli maximum \((5/8)^n\), hence \(D(O)=(25/32)^{n/2}\). This is an **exact** Clifford+\(T\) construction and does not require a limiting nonstandard gate alphabet.

Second use \(M=(X+Y)/\sqrt2=TXT^\dagger\), and on each four-bit block \((a,b,c,d)\) set
\[
               F(a,b,c,d)=a+c+abc+ad+bd+abd \pmod 2.
\]
Use \((-1)^{F}\) within each block and take the product of these signs across blocks. In order \(k=0,\ldots,15\), with \(a\) the least significant bit, the unnormalized Walsh spectrum \(W(k)\) of the four-bit sign is
\[
              (0,0,0,0,4,4,4,4,-4,4,4,-4,0,8,-8,0).
\]
Expanding the block observable in its \(M\)-parities gives a Pauli coefficient of magnitude \(|W(k)|\,2^{-4-|k|/2}\) wherever its nonidentity support is \(k\), since each selected factor has exactly \(X,Y\), and different supports cannot collide. The computed \(\max_k W(k)^2/2^{4+|k|}=1/2\) gives \(D=2^{-1/2}\) for a block. The norm \(D\) in (2) multiplies under tensor products of targets, even though the receiver and its resources need not factor, so \(D=2^{-t/2}\) across \(t\) blocks. The ordinary quantum readout uses \(T^\dagger\) and \(X\) per wire, then the fixed cubic predicate and an XOR. It has a uniform \(O(t)\) Clifford+\(T\) implementation with an exact Toffoli decomposition for the cubic bits.

## 3. Distinct adaptive schedules and exclusions

Condition on the decoder's entire independent initial seed. An adaptive outcome history determines a schedule: the sequence of quantum gates and measurements with their targets and timing, including any selected resource preparations. If there are at most \(L\) different such complete schedules, fix each schedule \(j\) separately; simulate it statically with the same outcomes recorded, keeping precisely records that would select that schedule in the original adaptive protocol. This test is purely classical. For a record which passes, every chosen operation agrees at every step with the original history, so its joint unnormalized probability and output agree, with arbitrary ignored final outcomes still summed out. This implementation uses independent fixed ancillary states for each selected schedule; no states that depend quantum-mechanically on the unknown label may be introduced. Deferred recording makes each fixed schedule subject to (2), even if its successive measured Paulis do not commute before the recording transformation. The average keep probabilities \(q_j\) sum to \(1\). Therefore
\[
                        |B_{\rm adaptive}|
                          \le D(O)\sum_{j=1}^L\sqrt{q_j}
                          \le D(O)\sqrt L .
\]
In either family, worst-case success \(\ge2/3\) forces \(L\ge 1/(9D(O)^2)\). Only **quantum** schedule choices count, not all raw outcome records or independent random choices. This lower bound also leaves open circuits that prepare several copies from a *known* classical source, implement other non-Clifford primitives directly, or recompile a full circuit globally rather than replace its operations at an unknown intermediate data port. It does not settle standard \(P\) vs. \(BQP\).

For context, [Chiribella–D'Ariano](https://arxiv.org/abs/quant-ph/0603168) treat general finite-dimensional covariant POVMs, and [Heinosaari–Reitzner–Stano](https://arxiv.org/abs/0811.0783) discuss sharp joint measurability. [Jozsa–Van den Nest](https://arxiv.org/abs/1305.6190) and [Yoganathan–Jozsa–Strelchuk](https://arxiv.org/abs/1806.03200) study computational power and simulation of extended Clifford models on initially specified inputs. Their distinctions about output records, adaptivity, and postselection should not be conflated with this one-copy data bound. The examples here are orthogonal-state label discrimination with one receiver, not the multiplayer [BB84 monogamy game](https://arxiv.org/abs/1210.4359) or its [XOR decision variant](https://arxiv.org/abs/2509.01831).

Run \(\texttt{python3 verify_factor_static_clifford_data_barrier.py}\) in normal mode. It exactly verifies both explicit constants, tests Pauli readout translations against complete small probability vectors with a separate nonstabilizer entangled ancilla, and checks the unnormalized postselection bound on their raw records. The asymptotic statement uses (1)–(2) and not a numerical extrapolation.
