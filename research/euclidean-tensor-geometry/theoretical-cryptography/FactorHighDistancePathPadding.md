# Exact Reed–Muller padding of high-support Pauli path checks

A polynomial-size exact unitary rewrite demonstrating a limit of **local** projection-check simplification. Every Clifford+T rotation list can be expanded, while retaining its full unitary and the strict and corrected ranks, so that all nontrivial Pauli path checks have large support. In particular none of the singleton/pair fusions in [the preceding note](FactorMagicProjectionFusion.md) need be available for a general presentation. The rewrite is reversible when its block structure is known, so this is not a hardness result for semantic compilation or P versus BQP.

## Statement

Write \(U=R_1\cdots R_m\) in written algebraic order on \(n\) qubits, \(R_j=\exp(i\theta_jP_j)\) with \(\theta_j\) an odd multiple of \(\pi/8\). Let \(A\) be the source X-mask map relative to \(|0^n\rangle\), and \(G\) its strict lower-triangular anticommutation matrix. The original strict and fixed-input quotient ranks are
\[
 r=\operatorname{rank}G,\qquad d=\operatorname{rank}(G|_{\ker A}).
\]
For an integer \(s\ge1\), put \(g=2^{s+1}\) and \(M=2^{3s+1}-1\). There is a constructive replacement using \(M\) odd-angle rotations and at most \(M\) fresh tag qubits per source slot, with total description cost polynomial in the original size and \(g\), such that:

1. The resulting unitary is exactly \(U\otimes I\), not only the same acceptance probability on a special tag input. In particular all one-bit gaps are preserved using the same input and output on the data and fixed-zero tags.
2. The new strict rank and fixed-input quotient rank are exactly \(r,d\).
3. Every nonidentity Pauli path check of the expanded list, on the fixed-zero product input, has X-mask weight at least \(g-1\). Thus it has Pauli support at least \(g-1\), and a check with nonzero Z mask has at least \(M\) nonidentity sites. The same lower bounds hold for checks from the full-label Choi path expansion. The check language here is the coefficient-qubit projection of [the path compilation](FactorProjectedMagicStabilizers.md), not the physical gate-weight geometry.

Hence the source can be padded so that any specified polynomially bounded local-check cutoff in the original input size becomes inoperative, without changing the output gap or \(d\). The residual mixed rank need not be small; in this padded presentation a local check search cannot force it down. No restriction on other optimizers is inferred.

## 1. A divisible evaluation code and its dependency distance

Let \(l=3s+1\), let \(x\) run over \(\mathbb F_2^l\), and let \(\Phi(x)\) be the vector of all squarefree monomials of degree at most \(s\) evaluated at \(x\), starting with the constant 1. Write \(\Phi(x)=(1,v_x)\). Then \(v_0=0\), and every other \(v_x\) is nonzero because the degree-one coordinates distinguish \(x\).

Every Boolean polynomial \(f\) of degree at most \(s\) on these \(l\) coordinates has weight divisible by eight. To see this directly, express \(f\) as the XOR of its monomials. As an integer identity modulo eight, this is the sum of the monomials, minus twice all pair products, plus four times all triple products. A product of \(j\) monomials is again a squarefree monomial of degree at most \(js\), whose number of ones is a power of two divisible by \(2^{l-js}\). Multiplying by \(2^{j-1}\) gives a multiple of eight for \(j=1,2,3\), since \(l=3s+1\). Summing establishes divisibility.

Every nonempty zero sum of **distinct** columns \(\Phi(x)\) has at least \(g\) terms. This can also be shown directly. A zero sum means the selected set \(D\) has even evaluation sum for every polynomial of degree at most \(s\). For \(s=0\), \(D\) has even size, hence at least two. For \(s\ge1\), choose a coordinate on which two of the distinct points differ. Both slices \(D_0,D_1\) are nonempty. Multiplying any polynomial in the remaining coordinates of degree at most \(s-1\) by the coordinate or its complement shows the corresponding even-sum condition on each slice. Induction gives \(|D_i|\ge2^s\), so \(|D|\ge2^{s+1}\). Equality is achieved by any affine \((s+1)\)-dimensional subspace, since every restricted polynomial has degree at most \(s\) and sums to zero in \(\mathbb F_2\) on that subspace.

## 2. Exact substitution of every source rotation

For one source \(P=P_j\), allocate one fresh tag for each nonconstant monomial. For \(x\in\mathbb F_2^l\) set \(Q_x=P\otimes X^{v_x}\) on the data and this tag block. All these axes commute. In a joint eigenstate, the eigenvalue of \(Q_x\) is \((-1)^{f(x)}\), where \(f\) has degree at most \(s\); the data sign of \(P\) sets the constant term and the tag eigenvalues set the other coefficients. Thus
\[
 \prod_{x\in\mathbb F_2^l}\exp(i\theta Q_x)
 = I.
\]
Indeed the total angle on each eigenstate is \(\theta(2^l-2\,\mathrm{wt}(f))\), a multiple of \(2\pi\) by \(l\ge4\), 8-divisibility, and \(\theta\in(\pi/8)\mathbb Z\). The \(x=0\) factor is \(R_j\otimes I\), giving the exact replacement
\[
 R_j\otimes I
 =\prod_{x\ne0}\exp(-i\theta_j Q_x).
\]
No approximation, scalar reweighting or postselection appears in this operator identity. Independent source slots use disjoint tag blocks. The number of tags is \(\sum_{t=1}^s\binom lt\le M\), and enumerating the \(M=2^{3s+1}-1=O(g^3)\) axes and their binary masks is polynomial in \(g\). Ordinary Clifford field changes can be made before/after these replacements; the fixed-input normal form absorbs them as usual.

## 3. Width preservation and distance amplification

For the expanded selector \(e\), let \(B e\) be its vector of parities, one parity for each block of \(M\) positions. The strict triangle of the expanded circuit is
\[
 G'=B^{T}G B,
\]
because within a block the axes commute, and between blocks their commutator is exactly that of the two original data axes. Since \(B\) is surjective, its transpose is injective and \(\operatorname{rank}G'=\operatorname{rank}G\).

Let \(A'\) be the expanded X-mask map. An \(e\) in \(\ker A'\) has tag sum zero separately in each block and \(A B e=0\). Moreover \(B:\ker A'\to\ker A\) is *surjective*. In a block where a desired source bit is one, select all nonzero points of one \((s+1)\)-dimensional linear subspace: the sum of their full columns is \(\Phi(0)\), so their tag sum is zero and their parity is one. Use the empty selection for a zero source bit. The resulting lift has \(A'e=0\). This proves
\[
  \operatorname{rank}(G'|_{\ker A'})
     =\operatorname{rank}(G|_{\ker A}).
\]
The X-mask rank is also explicit: if \(t\) is the number of tag qubits per block, \(\operatorname{rank}A'=tm+\operatorname{rank}A\). The tag projections are surjective since the nonconstant monomials are independent functions even when restricted to \(x\ne0\) (they already vanish at zero). The data-only subspace has exactly the source X span by the same lift construction without imposing \(A B e=0\).

If a nonempty block selection has tag sum zero, its full column sum is either zero (even block parity) or \(\Phi(0)\) (odd parity). The first requires support at least \(g\). In the second, inserting the omitted zero point gives a nontrivial full dependency, so the selected support is at least \(g-1\). In the first case equality \(g\) is achieved by any affine \((s+1)\)-subspace not containing zero; in the second equality \(g-1\) is achieved as in the lift. For every nonzero \(e\in\ker A'\), some block is nonempty, proving the claimed X distance. The full-label Choi kernel is only smaller, so that bound applies there as well.

To check the Pauli rather than just binary-selector interpretation, the path projector has an element with X mask \(e\in\ker A'\) and Z mask \(G'e\), up to its determined sign, as in the previous note. Here the Z portion is the replication of \(G u\) across the corresponding full blocks, where \(u=B e\). Consequently, among lifts of any **specified nonzero** source \(u\in\ker A\), the minimum check support is exactly
\[
 M\,|\operatorname{supp}(G u)|
   +(g-1)\,|\operatorname{supp}(u)\setminus\operatorname{supp}(G u)|.
\]
The entire \(M\)-site block contributes when \((Gu)_j=1\) regardless of its X mask; when the Z mask is zero and \(u_j=1\), use a minimum odd lift; all other blocks can be empty. For \(u=0\), the minimum for a **nonidentity** lift is \(g\) when there is at least one source slot, using one entirely internal affine-subspace dependency. The displayed formula pertains to the fixed-input projector; the support lower bounds alone suffice for the Choi statement.

## Scope and known ingredients

Degree-divisibility phase identities and Reed–Muller connections in T synthesis are established (e.g. Amy–Mosca, [arXiv:1601.07363](https://arxiv.org/abs/1601.07363)); the elementary divisibility and distance facts are reproved above. The additional claim concerns this use as an exact *width-preserving padding* of a general ordered rotation word, with quantified check support, not a purported new code family. In particular the source presentation can often be restored by recognizing its commuting phase blocks. No lower bound on all possible classical simulators, all possible compilers, or the number of final-readout characters after a semantic rewrite follows.

Finite replay: run python3 verify_factor_high_distance_path_padding.py (normal mode, with the original commuting-dilation checker). It verifies exact eigenphase identities, the rank map and explicit shortest representative lifts at several code levels; it does not infer distance for all sizes from finite experiments.
