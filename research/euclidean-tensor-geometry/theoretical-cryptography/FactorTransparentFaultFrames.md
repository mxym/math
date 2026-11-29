# Computing transparent fault symmetries and their Fourier coset

Previous bounds use a supplied fault-character list or a dynamic [coherent stabilizer certificate](FactorCoherentFaultRetrieval.md). This note gives a different, directly computable route to a character list. Follow the physical **error frame forwards** and find the whole binary subspace on which that frame stays monomial Clifford and respects the marked fault axes. Its computed codimension gives an exact Fourier enumeration bound without oracle queries or a supplied symmetry witness.

## 1. Statement and scope

Take an explicit real circuit over \(H,X,\mathrm{CNOT}\) and Boolean diagonal phases of degree at most three (in particular \(Z,\mathrm{CZ},\mathrm{CCZ}\)). Its specified terminal observable is \(Z_o\). As in [the fault character convention](FactorMaskStabilizerSectors.md), the complete Hadamard fault table allows a binary \(Z_i\) after each \(H_i\). Select a set \(J\) of marked positions where faults are allowed to vary; the other \(u\) positions are pinned to no fault. Write \(m=|J|\).

For a pattern \(s\in\mathbb F_2^m\) let \(E_s\) at a given prefix be the unitary of that prefix with mask \(s\) times the inverse of the same ideal prefix. Call \(s\) **transparent for this frame test** if:

* the frame is a real monomial Clifford after every gate, and also just before each marked \(Z_i\) insertion;
* at a marked \(H_i\), the frame immediately after \(H_i\), before that insertion, takes \(Z_i\) to itself up to sign;
* at the output it takes \(Z_o\) to itself up to sign.

These are conditions on actual frames, not a promise of an ordinary Pauli trajectory or on the size of a state simulation.

**Theorem.** All transparent patterns form a linear space \(S\le\mathbb F_2^m\). Given the marked positions, \(S\) and its output sign character \(\ell:S\to\mathbb F_2\) are computed deterministically in polynomial bit time. With \(r=m-\dim S\), the noiseless basis-input expectation, or its value under given independent rational biases on the marked masks, is then exactly computable in
\[
                                   2^{r+u}\operatorname{poly}(N)
\]
bit time. There is no optimization over representations or the marked set in this claim. For all-H marking, \(u=0\); a logarithmic computed \(r+u\) gives ordinary deterministic P on the resulting circuit family. Neither the logarithmic bound nor a suitable gap-preserving compilation is shown for general BQP.

This computes the exact space for the stated frame test, **not** the largest symmetry space of the actual scalar readout; other symmetries may be invisible to the test.

## 2. Frame algebra and linearity of the transparent patterns

Represent a real monomial Clifford, ignoring global sign, by
\[
        E(A,b,q)\,|y\rangle = (-1)^{q(y)}|Ay+b\rangle ,
\]
with invertible binary \(A\), binary \(b\), and Boolean quadratic \(q\). Multiply frames using
\[
 (A_1,b_1,q_1)(A_2,b_2,q_2)
   =(A_1A_2,\ A_1 b_2+b_1,\ q_2(y)+q_1(A_2y+b_2)).
\]
Drop the constant of \(q\) when desired. The real Clifford action on phase-free Pauli labels is also explicit: \(Z^z\) maps to \(Z^{A^{-\mathsf T}z}\); \(X^x\) maps to the flip \(Ax\) with \(Z\)-label \(A^{-\mathsf T}B_qx\), where \(B_q\) is the alternating quadratic polarization. Signs and scalars are not part of these labels.

Process the circuit in chronological order. At a prefix let \(S_j\) be the patterns satisfying all tests up to that step; maintain basis frames for its elements. The frame map is a group homomorphism modulo global phase from this binary vector space, and its image consists of commuting involutions modulo phase. This holds at the empty prefix. Restricting to a subgroup preserves it, and so does conjugating by the next ideal gate. At a marked position the required frame commutation with the newly introduced fault \(Z_i\), modulo phase, permits the fresh fault bit to extend the domain directly by one generator \(Z_i\). Consequently updates on a basis suffice, provided the gate's admissible patterns are obtained as a subgroup. The tests below are exactly of this form. The induction proves both that \(S\) is a space and that the stored basis frames give every element.

If \(w\) is any allowed pattern and \(s\in S\), the prefix unitaries obey \(U(w+s)=E_s U(w)\) up to phase at every checkpoint. Induct on gates. At a marked fault the relation follows by commuting the actual \(Z_i^{w_i}\) past the already propagated \(E_s\) up to phase, so the only new error on the frame is \(Z_i^{s_i}\). No frame assumption is made on \(w\) itself. At the output \(E_s^\dagger Z_o E_s=(-1)^{\ell(s)}Z_o\), where \(\ell(s)=b_o\) since the Pauli label is fixed. The homomorphism makes this sign linear on \(S\). Thus
\[
        O(w+s)=(-1)^{\ell(s)}O(w),\qquad
        O(w)=U(w)^\dagger Z_o U(w).
\]
The partial Fourier support on marked masks lies in the affine coset of all \(d\) such that \(d\cdot s=\ell(s)\) for every \(s\in S\).

## 3. Executing the restrictions without enumerating masks

**Affine gate.** Conjugation by \(X\), CNOT and their affine products preserves the representation. No restriction is needed.

**Diagonal cubic gate \(D_F\).** Its conjugation adds the phase \(F(y)+F(Ay+b)\) to \(q(y)\). It is again quadratic exactly when \(A\) fixes the alternating third-difference tensor \(T_F\) of \(F\). Affine translations do not change the leading tensor. On the current basis take the represented \(A\)'s acting by pullback on the polynomial-dimensional vector space of third-degree tensors. These actions are commuting involutions, since the bases represent a commuting group modulo phase. Restrict the mask space to the stabilizer of the single vector \(T_F\) under those actions; the algorithm for that stabilizer is given below. For the new basis compute the phase \(F(y)+F(Ay+b)+q(y)\) exactly.

**Unmarked \(H_i\).** The monomial requirement on \(H_i E H_i\) is exactly \(A e_i=e_i\). Indeed the conjugates of \(Z_j\) for all \(j\ne i\) must stay diagonal after the last \(H_i\), forcing \(A^{-1} e_i=e_i\); for \(Z_i\) itself the possible \(i\)-coordinate \(Z\)-label of \(E X_i E^\dagger\) is then zero by alternation of \(B_q\), so it introduces no \(X\)-component after the last \(H_i\). The criterion is a one-vector stabilizer test in the binary action of \(A\). An explicit update once it passes can place coordinate \(i\) first, write
\[
 A=\begin{pmatrix}1&v^{\mathsf T}\\0&B\end{pmatrix},\quad
 b=(b_i,b'),\qquad q(t,y)=q_0(y)+t(c+\lambda\cdot y).
\]
Direct Walsh elimination of \(t\) gives the new output position
\((a+c+\lambda\cdot y,\; By+b')\) on input \((a,y)\), with phase
\(q_0(y)+(v\cdot y+b_i)(a+c+\lambda\cdot y)\). This is affine position and quadratic phase, including the case \(\lambda\ne0\).

**Marked \(H_i\).** Require the current frame to fix the phase-free label \(X_i\), a one-vector stabilizer test on its binary symplectic action. This is equivalent to \(A e_i=e_i\) and \(B_q e_i=0\). It ensures the above unmarked condition, and exactly enforces that the resulting frame is compatible with inserting an arbitrary \(Z_i\) fault. After conjugating, append a new free fault generator with frame \(Z_i\).

**Output.** Use the stabilizer of the phase-free \(Z_o\) vector in the symplectic action, then compute signs on the new basis. All operations above are necessary and sufficient for the particular frame requirements. In particular, no masks rejected by a test are needed later to compute *this* \(S\).

### A polynomial-time vector stabilizer for commuting involutions

For completeness, let \(R_1,\ldots,R_b\) be commuting binary linear involutions on a space of dimension \(D\), and \(v\) a specified vector. They define an action of \(\mathbb F_2^b\), with any redundant generators allowed. Compute the orbit **span** \(W\) of \(v\) by closing a basis under the \(R_i\), with at most \(D\) increases. An element fixes \(v\) iff it fixes \(W\) pointwise, by commutation.

On \(W\), choose a simultaneous upper-unitriangular basis. There is a common fixed line: sequentially intersect the kernels of \(R_i-I\), which remain invariant under all remaining generators, and a binary involution has a nonzero fixed vector on any nonzero invariant space because \((R_i-I)^2=0\). Recurse on the quotient to construct the flag. In this basis, process the successive superdiagonals. On the current subspace of patterns whose products vanish on all **earlier** superdiagonals away from the identity, the coefficients of the next superdiagonal add under multiplication: products of two strictly upper pieces with all earlier diagonals zero affect only later diagonals. Thus the next row of conditions is a linear kernel in the current pattern basis. Recombine the representative product matrices for the resulting basis and continue. The final space is the exact identity kernel on \(W\). All ordinary matrix and subspace computations are polynomial in \(D+b\).

This argument applies to each representation above: phase-free Clifford conjugation and the \(A\)-action are linear, and signs or projective phases disappear. Pullback of tensors reverses multiplication in general, which does not change the representation on this commuting image.

## 4. Cost, and why marking matters

Solve the explicit equations \(d\cdot s=\ell(s)\) on a basis of \(S\), then list \(2^r\) solutions. If some Hadamards were unmarked, a coefficient of the partial fault table with their bits fixed to zero is a sum of the complete-table coefficients extending its marked character. Enumerate the \(2^u\) extensions and use the [exact specified-character quadratic formula](FactorMaskStabilizerSectors.md). Weight a partial coefficient by its appropriate rational bias product (or by one in the noiseless circuit). The work and exact bit lengths have the claimed bounds. It is essential not to pretend that the partial Fourier table by itself fixes the missing Hadamard differences.

For **all-H marking**, the test cannot actually create a nontrivial \(A\) from the identity. At each marked \(H_i\) it has \(A e_i=e_i\) and \(\lambda=0\) in the displayed update; if \(A=I\) before, it remains \(I\). Before the first possible nontrivial \(A\), affine conjugations and diagonal gates also preserve \(A=I\). Thus in this case the algorithm simplifies to tracking translations plus quadratic diagonal phases and taking ordinary linear kernels of the quadratic couplings that touch each Hadamard wire. The orbit method genuinely expands the frame class only when a Hadamard is not marked.

For an explicit separation of these bookkeeping parameters, use a wire \(0\), pairs of data wires \(x_j,y_j\), \(1\le j\le b\), and the following displayed circuit: first a pair \(HH\) on each \(x_j\), then all \(\mathrm{CCZ}(0,x_j,y_j)\), then \(H_0\), and read \(Z_{x_1}\). For all-H marking, the first raw mask of each \(x_j\) pair becomes an independent flip on \(x_j\). At the final Hadamard the frame quadratic has one independent coupling \(y_0y_{y_j}\) per such flip (coordinates here are the computational position bits on wires \(0,y_j\)). Thus the marked test incurs codimension \(b\). If only \(H_0\) is unmarked, these couplings are converted into an affine shear on wire \(0\) and are allowed. The final axis \(Z_{x_1}\) is fixed, giving \(r=0,u=1\). The all-zero noiseless readout is \(+1\). This is strict for the stated physical descriptions and frame tests; in this example one could simply eliminate the irrelevant terminal wire by other reasoning. No optimal marking algorithm is asserted.

## Limits

The affine Fourier coset is a sufficient and exactly checkable **compiler target**: one may search for equivalent ordinary circuits for which \(r+u\) is logarithmic, and test the result without a supplied fault list. The existing gap-preserving [majority compiler](FactorCubicFaultMasks.md) is not asserted to satisfy it. Efficient vector stabilizers do not ensure that arbitrary BQP admits an equivalent marked circuit with this parameter. The output criterion is stricter than scalar sparsity, and the [two-character failures of another sufficient certificate](FactorCoherentFaultRetrieval.md) illustrate why sparse support should not itself be inferred from an operator frame test.

The broader use of transported frames to remove Fourier frequencies is related to the binary frame checker in [Sulimov–Lehmann, §4](https://arxiv.org/html/2611.01314v1#S4), for Pauli/antiunitary symmetries of trigonometric data encodings. Here the translations are independent binary gate-fault coordinates, with a space of relative frames propagated through actual cubic phases. The precise claim is the polynomial computation of the stated monomial-frame space and the resulting deterministic exact retrieval bound, not the general principle that symmetries constrain Fourier support.

Run `python3 verify_factor_transparent_fault_frames.py` in ordinary mode for exact finite checks.
