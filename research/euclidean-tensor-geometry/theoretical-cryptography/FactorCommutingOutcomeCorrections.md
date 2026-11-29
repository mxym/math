# Correcting commuting-dilation outcomes with input stabilizers

This extends [the ordered commuting dilation](FactorOrderedPauliCommutingDilation.md) from one selected outcome to many uniformly available outcomes. A useful parameter is no longer the entire strict commutation rank. It is the codimension of the boundary-correctable phase profiles inside one explicit row space. The same parameter bounds the total success probability of *any* wordwise-character instrument in this model, even on an arbitrary ancillary Hilbert space. This is a restricted deterministic simulation result, not a statement that every BQP circuit has small parameter.

## Statement

Let U = product_i exp(i theta_i P_i), in written algebraic order, with Hermitian Pauli axes P_i. Let G be the strict lower triangle of their binary anticommutation matrix, r its binary rank, and R = row(G). Let S be the binary stabilizer space of a pure stabilizer input s; specifying S together with its signs is the usual stabilizer-input description. For each c in S define its angle-flip profile
\[
 \sigma(c)_i = [c,P_i]_{\mathrm{sp}},
 \qquad T=\sigma(S),\qquad
 d=r-\dim(R\cap T).
\]
All the spaces and d are polynomial-time computable by binary elimination. Fix any single Pauli observable O.

There is an exact circuit consisting of a commuting Pauli rotation layer with r added qubits, followed by a terminal measurement and classical linear parities, such that:

* Only d independent outcome parities are fixed. The success probability is exactly 2^(-d), and the corrected conditional Pauli expectation is exactly that of U on s, for arbitrary angles. When d=0, no postselection is needed. If rejected outcomes are replaced by an independent fair sign, the unconditional expectation is exactly 2^(-d) times the source expectation.
* For pi/8-multiple angles, the corrected expectation is a sum of at most 2^d phase-aware, explicitly indexed Clifford overlaps. The entire evaluation, including finding the indices and computing every summand, takes 2^d poly(N) bit time. In particular d=O(log N) is sufficient for exact deterministic polynomial time on the readout task.
* Among exact wordwise-character dilations whose accepted profiles lie in T, no instrument can have total success probability greater than 2^(-d). More generally for any allowed set B of profiles, the sharp ceiling over such dilations is
  \[
     \max_{\beta\in\mathbb F_2^m}
       |B\cap(\beta+R)|/2^r.
  \]
  This is a bound on success of the defined type of instrument, not a lower bound on every algorithm for the expectation.

## Correction without selective sampling of individual outcomes

Use G=Z^T X and the r ancillary Paulis Q_i=X^(x_i)Z^(z_i) from the first note, with the input ancillary state |0^r>. All extended Paulis commute. Write V for the product of the extended rotations. Now measure the complete ancillary X basis, with binary outcome v. The exact operator induced on the data is
\[
 (I\otimes\langle v_X|) V (I\otimes|0^r\rangle)
 = 2^{-r/2} U_{b(v)},\qquad b(v)=X^Tv,
\]
where U_b uses angles (-1)^b_i theta_i. Indeed every ordered ancillary word reduces without sign to X^(Xa)Z^(Za), and the corresponding matrix element is 2^(-r/2)(-1)^(v dot Xa). All individual v therefore have probability 2^(-r) on any input, and b(v) runs bijectively over R.

Put K={v:b(v) in T}, a subspace of dimension r-d. Choose a linear lift v to c(v) in S with sigma(c(v))=b(v), by solving on a basis of K. Any Hermitian Pauli representative C(v) fixes s up to a sign. Conjugation by it gives U_{b(v)}=C(v) U C(v). Therefore the expectation in branch v is (-1)^ell(v) times the source expectation for ell(v)=[c(v),O]_sp, and ell is a known linear functional on K. If different lifts disagree on this sign, their difference is an input stabilizer that commutes with all U rotations and anticommutes with O; then the source expectation is identically zero. The stated equality and construction work for a chosen lift in either case.

Choose any w in F2^r extending ell, so ell(v)=w dot v for v in K. Keeping v in K means fixing d independent linear parities, and correcting the sign means multiplying the data outcome by (-1)^(w dot v). Both operations can be done from the terminal Pauli measurement record. At the operator level,
\[
 \sum_{v\in K}(-1)^{w\cdot v}|v_X\rangle\langle v_X|
 =2^{-d}\sum_{t\in K^\perp}X^{w+t}.
\]
Each retained branch gives the same corrected expectation. Dividing by the success probability 2^(-d) cancels this factor. Thus the source expectation is exactly the sum over t in K^perp of the expectations of O tensor X^(w+t) on V|s,0^r>. In fact all other ancillary characters have zero expectation: for every k in K and arbitrary v, conjugating U_{b(v)} by C(k) gives U_{b(v+k)}, so the branch expectation changes by (-1)^ell(k). Pairing v and v+k makes any Fourier component with a mismatched restriction to K vanish. The candidate support is hence an explicit affine space, though some of its coefficients can themselves vanish.

All this is linear algebra in the supplied circuit and stabilizer labels. Enumerate K^perp using a computed basis; there is no search for exponentially rare outcomes. For the doubled angles each term is exactly a Clifford overlap by the conjugation identity in the first note. Linear bit growth in the number of qubits and a common cyclotomic denominator give the stated total bit bound.

For example, on n data qubits in |0^n>, use X_1,...,X_n first in written order and Z_1Z_2,...,Z_(n-1)Z_n,Z_n last, at angles pi/8. These are non-Clifford rotations and the nearest-neighbor diagonal block connects all n wires. The binary cross matrix is triangular with ones on its diagonal, so r=n. Input Z stabilizers let T contain the entire X-block profile space R, so d=0. The O=Z_1 expectation is cos(pi/4), a true constant-gap readout, with a single candidate rather than 2^n. This example is not a hardness instance.

## Sharp ceiling for any wordwise-character instrument

Specify the model exactly. Let Q_i be arbitrary Hermitian involutions with the prescribed commutation signs, on any ancillary Hilbert space, with unit input psi. As before W(a)=Q_1^(a_1)...Q_m^(a_m). A wordwise-character instrument has an ancillary outcome map given by a contraction A into an orthogonal sum of output spaces; let A_e denote its component for outcome e. An accepted outcome e with profile b_e satisfies
\[
 A_e W(a)\psi=(-1)^{b_e\cdot a}u_e
 \quad\text{for all selectors }a,
\]
for one fixed vector u_e independent of a. Coherent dilation of a measurement or just a family of Kraus maps can be described this way, allowing a residual space per outcome. The squared norm ||u_e||^2 is its probability for every data input because the data evolution in that outcome is a scalar-weighted U_b_e. This model allows multiple accepted outcomes with the same profile; rejected components need not obey any such identity.

Let \(F_b=\mathbb E_a(-1)^{b\cdot a}W(a)\psi\). Then A_e F_b is u_e if b=b_e and zero otherwise for accepted e. Since the full A is a contraction, the sum of squared weights of the accepted outcomes with a given profile is at most ||F_b||^2. Fourier mass is particularly simple. With a' = a+t, the word cocycle gives
\[
 \begin{split}
 \|F_b\|^2
 &= \mathbb E_{a,t}(-1)^{b\cdot t+a^TGt}
       \langle\psi|W(t)|\psi\rangle\\
 &=2^{-m}\sum_{t\in\ker G}(-1)^{b\cdot t}
       \langle\psi|W(t)|\psi\rangle.
 \end{split}
\]
On ker G, W(t) is an ordinary commuting unitary representation of the elementary abelian group: the cocycle vanishes whenever its second argument lies in ker G. Thus \(2^{-(m-r)}\sum_{t\in\ker G}(-1)^{b\cdot t}W(t)\) is its orthogonal character projector Pi_[b]. The index [b] is the restriction of b to ker G, or equivalently its coset modulo R. Therefore
\[
 \|F_b\|^2=2^{-r}\langle\psi|\Pi_{[b]}|\psi\rangle .
\]
The orbit's Fourier mass is uniform inside each R coset and the masses of the cosets sum to one. An outcome set B can consequently keep at most the stated maximum fraction. This also proves the bound without any minimum dimension or assumption that the outcomes themselves are rank-one.

To attain that bound, choose a maximizing beta and multiply the signs of the constructive Q_i by (-1)^beta_i. The construction then gives the uniform full outcome profile coset beta+R, with exactly the desired fraction allowed. No efficient access to an arbitrarily supplied B is claimed; for B=T the maximizing coset can always be R itself, and all constraints are linear. In the linear case every intersection with an R coset is empty or a translate of R intersect T, proving that exactly 2^(-d) is optimal. Taking B={0} recovers the single-profile scale-squared bound, but the uniform-coset statement and boundary cancellations give the stronger many-outcome conclusion.

## Relation to prior work and limits

Postselected commuting universal computation is standard, e.g. Bremner, Jozsa and Shepherd, [arXiv:1005.1407](https://arxiv.org/abs/1005.1407). Correcting measurement byproducts is also standard in measurement-based computation, e.g. Jozsa, [quant-ph/0508124](https://arxiv.org/abs/quant-ph/0508124); adaptive IQP measurement models are discussed by Jozsa, Ghosh and Strelchuk, [arXiv:2408.10093](https://arxiv.org/abs/2408.10093). Here all rotations are fixed in advance, and the specific quantitative statement is the exact computable residual d for input-stabilizer corrections, with its matching upper bound on wordwise success and explicit low-support deterministic readout. Selinger's [T-depth-one obstruction](https://arxiv.org/abs/1210.0974) concerns simulating a full unitary with clean ancillas, not this fixed-input, fixed-Pauli task. We do not infer that all possible output-specific or non-wordwise compilers must pay this scaling, nor that general Clifford+T input circuits admit a low-d rewrite.

Finite replay: run python3 verify_factor_commuting_outcome_corrections.py (normal mode; uses the helper routines in the preceding note's checker). It independently computes the Gaussian-integer orbit Fourier vectors as well as the kernel average, then compares the readout with direct noncommuting Heisenberg expansion. The checks include phases and coset-uniformity for nonstabilizer ancillary vectors, and an explicit 32-to-1 character-reduction example; the proof does not depend on these finite tests.
