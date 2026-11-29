# Exact winding trellises and the normalization of a universal pair-phase form

The mixed [Clifford winding normal form](FactorCliffordWinding.md) does not make the eight winding bins cheap merely by naming them. Here are two deterministic aggregation criteria that avoid listing individual characters, and a universal pair-phase rewrite that isolates the gap still missing from those criteria.

## 1. Gaussian marginal of the oriented path labels

For an explicit Clifford+\(T\) circuit and basis-input terminal \(Z\), let \(h\) be its data Hadamard count. In the paired computational path expansion, the output-matched pair variables form an explicit affine binary space \(M\). Let \(z\) list the ket and bra data bits at the marked \(T^{\pm1}\) positions, in any chosen fixed order: \(z=L(v)\) is affine in the path coordinates \(v\). Let \(R(v)\) modulo four be the Clifford part of the paired phase, including the terminal readout sign. In free coordinates it is a quadratic with even cross coefficients. Let \(S(z)\) be the signed sum modulo eight of the indicated ket bit minus bra bit at every marked position, with the source \(T\) signs. The bin values of the preceding note are exactly
\[
                  A_s=2^{-h}\sum_{v\in M:\,S(L(v))=s} i^{R(v)}.
\]
Indeed a pair's raw Hadamard XORs and cyclic phase differences specify precisely one character in that expansion. Summing over those characters with fixed winding includes each surviving pair once.

One can eliminate the kernel directions of \(L\) exactly. Choose an affine parametrization of \(M\) by kernel coordinates and independent image coordinates. Apply mod-four Gaussian elimination only to the kernel variables. An odd linear pivot has fixed odd parity; its possible even shift from other variables just changes the affine argument \(L_0\) in \((1+i^a)i^{-a L_0}\). A cross pivot has constant even coefficient two. Both leave a mod-four quadratic with even cross coefficients in the remaining variables. After the pivots, each remaining kernel variable has an even affine coefficient, so its sum enforces a binary affine equation on the image and contributes two. Stop if those equations are inconsistent. Otherwise this gives
\[
             A_s=\kappa\,2^{-h}
                     \sum_{z\in A:\,S(z)=s} i^{Q(z)},           \tag{1}
\]
where \(A\) is an explicit affine subspace of the label space, \(Q\) is an explicit mod-four quadratic with even cross coefficients in affine coordinates of \(A\), and \(\kappa\) is a fixed nonzero Gaussian integer. All are computed in polynomial bit time without enumerating the image. If the eliminated kernel has dimension \(k\) and restricted quadratic polar rank \(r_K\), then \(|\kappa|=2^{k-r_K/2}\): the one-wire odd pivots contribute \(\sqrt2\), pairs contribute two, and the free directions contribute two each. The phases of the pivot scalars are retained exactly. A supplied fixed physical mask can be included as extra affine signs in \(R\); no step requires physical Fourier sparsity.

The problem left is a weight enumerator of an affine code with an explicit quadratic phase, at the **quantum** normalization \(2^{-h}\kappa\), not a normalized classical bias of unspecified precision.

## 2. Exact cut rank and deterministic trellis

Write \(A=a_0+V\) and split the chosen label order into prefix and suffix at cut \(j\). Let \(V_j^-\) and \(V_j^+\) be the directions supported wholly in the prefix and wholly in the suffix respectively. Put
\[
             w_j=\dim V-\dim V_j^- -\dim V_j^+,\qquad
             c_j=\operatorname{rank}(B_Q|_{V_j^-\times V_j^+}),
\]
where \(2B_Q\) is the polarization of \(Q\) modulo four (possibly with a nonzero diagonal, which is immaterial for the cross restriction). Both quantities are computed by binary elimination. The exact complex rank of the prefix-versus-suffix matrix of \({\bf1}_A(z)i^{Q(z)}\) is
\[
                               2^{w_j+c_j}.                    \tag{2}
\]
Multiplication by nonzero one-site phases, such as the winding factor, does not change it.

For the proof partition \(V\) into cosets of \(V_j^-+V_j^+\). Distinct cosets have disjoint suffix projections and disjoint prefix projections: an overlap of either projection would put the difference in one of the two subspaces. There are \(2^{w_j}\) cosets, each giving a rectangular submatrix. In the coset of \(a\in A\), write \(z=a+u+v\) with \(u\in V_j^-\), \(v\in V_j^+\). Its phase factors as a nonzero row phase and a nonzero column phase times \((-1)^{B_Q(u,v)}\), by the polarization identity. The distinct resulting row characters on \(V_j^+\) are linearly independent and number \(2^{c_j}\). This proves (2). It is the affine/quadratic form of a stabilizer Schmidt-rank calculation, cf. [Fattal et al.](https://arxiv.org/abs/quant-ph/0406168). The use here is to compute the winding contraction and to distinguish the classical code trellis width \(w_j\) from the additional phase memory \(c_j\).

Let \(b=\max_j(w_j+c_j)\). There is an exact deterministic \(2^{O(b)}\operatorname{poly}(N)\) procedure for **all eight** bins, with no bound on \(|A|\) or on the number of physical nonzero characters. One convenient constructive proof uses the preceding rows. Two nonzero rows are proportional exactly when their prefix cosets coincide and their relative past-only direction has the same linear functional \(B_Q(u,\cdot)\) on the future-only space. A class descriptor and a canonical prefix representing it are found by binary elimination. Store the accumulated row scalar for each descriptor, and an additional residue in \(\mathbb Z_8\) for the winding already contributed by that prefix.

To extend a descriptor by the next bit, restrict its canonical row to that bit. Incompatible bits are discarded. Otherwise the truncated row is proportional to the next descriptor's canonical row; solve for any compatible suffix and evaluate the ratio there. Equal old rows up to scalar necessarily have the same next compatibility and the same proportionality relation, so this update accounts for all past histories. Enlarge the winding residue by the appropriate integer coefficient times the extended bit. At the final cut there is only one nonzero phase descriptor; summing its stored scalars with the ending phase and \(\kappa 2^{-h}\) gives each bin. All comparisons and extensions are explicit affine calculations, and ratios are unit fourth roots. Bit lengths are polynomial, as branch counts and fixed powers of two have polynomial logarithm. Thus low ordered cut rank gives deterministic aggregation even when a term-by-term sparse approximation cannot preserve the readout. Independent copies of the two-pad parity witness from the winding note, ordered block by block, are a simple instance of low-width aggregation with exponentially many physical terms.

This is an exactly checkable criterion for a given order; it does not assert that an arbitrary circuit admits a low-width order or a polynomial rewrite to one.

## 3. A graphic label criterion for deterministic additive aggregation

Let \(d=\dim V\) and write the coordinates of \(z\in A\) as affine bit forms \(\ell_i(x)+b_i\) of \(x\in\mathbb F_2^d\). If the binary matroid of the spanning forms \(\{\ell_i\}\) is graphic, there is a binary coordinate change placing each form on at most two variables (the reduced incidence vectors of a graph, with a spanning-forest vertex root per component). Conversely such a representation is graphic. Graphic recognition and graph realization for binary representations is polynomial, e.g. [Bixby–Wagner](https://pubsonline.informs.org/doi/10.1287/moor.13.1.99). Over \(\mathbb F_2\) the reduced incidence representation aligns by an invertible row map: once a basis is aligned, all other columns are fixed by their fundamental dependence vectors. Loops, repeated label forms and affine constants cause no problem.

In that basis the integer lift of each label bit is an integer polynomial of degree at most two. Thus all eight Fourier probes of the bin vector, \(\sum_s\zeta^{js}A_s\), are the known scalar \(2^{-h}\kappa\,2^d\) times an ordinary independent-fair-bit average of a degree-at-most-two phase modulo eight. The [robust modular pair-phase estimator](FactorRobustModularPairFPTAS.md) applies, with fixed binary alphabet and each atom of probability \(1/2\). It estimates these normalized averages with polynomial inverse-accuracy cost. After the fixed eight-point inverse, the bins and desired expectation have a deterministic additive estimator polynomial in
\[
                 N,\quad 1/\epsilon,\quad
                    \max\{1,\ 2^{-h}|\kappa|\,2^d\}.
\]
This does **not** require low trellis width, even if the pair graph is dense. The normalization factor cannot be omitted. A graphic label representation does not by itself give a polynomial bound on it. If \(A\) is empty, the exact value is zero without calling either method.

## 4. Pairwise phases can be made universal; their normalization is the gap

Let \(\mathrm{CS}\) mean the diagonal phase \(i^{ab}\). All \(H\)/CCZ circuits can be rewritten exactly to use only \(H,X,\mathrm{CS}^{\pm1}\), and diagonal CZ if convenient, with polynomial overhead and **no remaining CNOT primitives**. For example
\[
             i^{ab+ac-a(b\oplus c)}=(-1)^{abc}.
\]
Compute and undo the indicated XOR by CNOTs on \(b,c\); those CNOTs, and any original ones, are implemented by \(H\mathrm{CZ}H\) on their targets. The \(\mathrm{CZ}\) can be kept or viewed as \(\mathrm{CS}^2\). This exact rewrite preserves the ordinary BQP decision gap.

In a circuit displayed in this alphabet, a computational path bit on any wire is just that wire's most recent Hadamard output (possibly complemented by \(X\)'s), or a fixed constant before its first Hadamard. Thus each diagonal phase is an integer pair interaction of these bits, and each Hadamard contributes twice a product of its old and new wire bits modulo four. If \(h\) is the total number of Hadamards and \(s\) the number of wires with at least one, terminal basis matching identifies exactly the \(s\) final Hadamard variables of the ket and bra. No other constraints are needed. Therefore the expectation is exactly
\[
                         2^{h-s}\;\mathbb E\, i^{P(v)},         \tag{3}
\]
where the expectation is over \(2h-s\) independent fair bits and \(P\) is an explicitly constructed polynomial of degree at most two modulo four. This reduction is universal and deterministic; the pairwise phase structure is not the missing step. Related reductions of quantum circuits to complex Ising sums appear in [Iblisdir et al.](https://arxiv.org/abs/1208.3918) and [Van den Nest](https://arxiv.org/abs/1405.2749). Here the simple terminal paired readout gives the explicit factor in (3), which is the quantity to compare with the independent pair-phase estimator, not an asserted new connection between circuits and Ising models.

The deterministic pair-phase additive estimator requires error \(\epsilon\,2^{-(h-s)}\) in the normalized average to give constant readout accuracy. The exponent \(h-s\), counting reused Hadamard wires in this display, is not automatically logarithmic. Even displays with ideal value one can have arbitrary many repeated \(H\)'s; the count can be large on completely easy sources. There is a simple exact \(2^{h-s}\operatorname{poly}(N)\) check in this display too: fix every XOR of the two Hadamard outcomes (zero on the matched final slots). For a fixed XOR, subtracting the two mod-four pair polynomials leaves even quadratic cross coefficients, so each of the \(2^{h-s}\) terms is Gaussian. This agrees with the scaling obstruction of the additive estimate and does not eliminate it.

In particular a relative-to-quantum-normalization algorithm for the explicitly paired instances in (3), not merely an absolute-error estimator for a normalized pair phase, would settle the positive BQP simulation question. Neither the basis rewrite nor the finite-bin wording supplies such an algorithm. The exact winding trellis and graphic low-scale conditions are restricted alternatives, not general proofs.

Run `python3 verify_factor_winding_trellis.py` in ordinary mode for exact cut-rank, Gaussian marginal, physical pair-phase and bin comparisons.
