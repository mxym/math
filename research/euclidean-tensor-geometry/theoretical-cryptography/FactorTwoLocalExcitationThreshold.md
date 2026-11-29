# Two-local fixed-field implementation of the mean-occupation threshold

The strict threshold and pointwise bounds of [the mean-excitation construction](FactorMeanExcitationThreshold.md) hold with **two-local nearest-neighbor primitives** and variable entries all in the fixed field \(\mathbb Q(i,\sqrt2)\), with explicit polynomial-bit rational coefficients. This is a strengthening of that construction, not a second separation. The individual two-local checkpoints also satisfy the promised resource bounds.

## 1. Remove the only two sorts of three-local primitives

The previous work-only three-local gates are Toffolis, used for OR scratch or to control source CNOTs on the flag. Take
\[
 V=\frac{1+i}{2}I+\frac{1-i}{2}X,\qquad V^2=X.
\]
For controls \(a,b\) and target \(t\), use the standard [controlled-root decomposition](https://arxiv.org/abs/quant-ph/9503016) in the following chronological order:
\[
    C_{b,t}(V),\quad {\rm CNOT}_{a,b},\quad
    C_{b,t}(V^\dagger),\quad {\rm CNOT}_{a,b},\quad C_{a,t}(V).
\]
With \(a,b\) fixed to a basis string the target sees \(V^{b-(b\oplus a)+a}=V^{2ab}\), and the two CNOTs restore \(b\). This is an exact identity, including for superposed controls. Every two-local gate in the sequence individually fixes the work vacuum because its positive control bit is zero there. The remaining source-controlled one-qubit gates are already two-local and fix that same vacuum on the flag-zero branch.

For a weak rotation controlled by readout site \(O=1\) and OR scratch \(J=0\), expand the projectors:
\[
 \exp(i\theta X_F P_1(O)P_0(J))=
 \prod_{u,v=0}^1
    \exp\!\left(i\frac{\theta}{4}(-1)^u X_F Z_O^u Z_J^v\right).
\]
The generators commute. Each factor is an \(X_F\) rotation conjugated by a product of at most two fixed controlled-\(Z\)'s, between \(F\) and \(O,J\) as indicated. The inverse weak rotation is handled by changing the rotation signs. The two-local conjugating gates act diagonally on all readout coordinates and fix the reference work vacuum \(F=J=0\). Removing only the small rotations, the enlarged prefixes therefore still fix the readout times work-vacuum reference. The total rotation norm cost of the four factors of each weak rotation is at most \(\theta\), just as before. In particular the old partial-macro \(4\theta\) estimate remains valid, and no factor of the number of readout sites enters the global sector error.

No extra work qubits are required. A temporary CNOT target in a Toffoli decomposition is a **work** bit, never a readout bit. The weak decomposition leaves the readout occupation exactly conserved at every new boundary; its only non-diagonal changes are to the flag. These details prevent a generic synthesis word from invalidating the pointwise conclusion.

## 2. Keep the alphabet in a fixed number field

The controlled-\(V\) gates above, the fixed controlled-\(H,T,Z\), and the diagonal and matching-exchange gates for the logical \(H,T,\mathrm{CZ}\) can use \(\mathbb Q(i,\sqrt2)\). Only the variable elementary phases and rotations used for preparation and the weak cycles need conversion. Approximate their scalar units by exact rational unit-circle points:
\[
                 e^{ia}\ \leadsto\
       q_0\,\frac{1-t^2+2it}{1+t^2},
       \qquad q_0\in\{1,-1,i,-i\},\quad t\in\mathbb Q.
\]
Choose a quadrant with bounded half-angle parameter and approximate that parameter to the desired binary precision. This construction preserves the exact unitary form; in particular a diagonal phase stays diagonal and an \(X\) rotation stays an \(X\) rotation. The absolute approximation needed for the full gate is at most a constant multiple of the phase approximation. Uniform approximations of these specified root powers and weak angles take polynomial bit time. The rational unit-circle representation uses polynomial-bit coefficients.

Let \(G\) be the count after the exact two-local decompositions, and round these scalar rotations to ensure total primitive error at most
\(\kappa=\min(q^{-2},\gamma/(1000N))\), using individual operator errors at most \(\kappa/G\). Unitary telescoping bounds **all** prefix states by \(\kappa\) in norm relative to the exact enlarged circuit. The total mean can rise by at most \(N\kappa\le\gamma/1000\), easily inside the slack of the threshold proof. The readout-site bound before rounding was \(1/q+2/q^2\); after rounding this is at most \(1/q+3/q^2\le2/q\) since \(q\ge16\). Work sites have the squared-vacuum-error bound plus \(\kappa\), also below \(2/q\). Thus \(6/N\) remains valid. The promised final probability and fixed-subspace errors acquire only the same \(\kappa\), which can be made smaller by increasing precision.

Use ordinary nearest-neighbor SWAP routing on a supplied line. A swap permutes the sites and leaves both the total excitation and the known vacuum-plus-one-excitation subspace invariant; the uniformly quantified site bound does not depend on names of sites. Every routed physical primitive now has at most two incident neighboring sites and belongs to the same fixed number field.

A fixed **number field** is not a fixed finite **gate alphabet**: the weak rotations still depend on the input precision. From exact all-zero input the first nonzero excitation of a fixed finite gate alphabet indeed has a positive site cost, so that distinction remains essential. The strict mean threshold and the readout scope of the previous theorem do not change.

[Exact regression](verify_factor_two_local_excitation_compilation.py) checks the Toffoli identity on each control branch, the expansion coefficients on both controls, rational unitarity, and the preserved error slack.
