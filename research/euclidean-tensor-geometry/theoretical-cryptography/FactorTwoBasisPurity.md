# Deterministic quantum amplitude estimation with two global affine information sets

The [balanced affine-path construction](FactorBalancedAffinePaths.md) gives a randomized estimator for Pauli rotation amplitudes if their endpoint path code has two disjoint information sets. Here we obtain a deterministic receiver for the **whole** two-information-set class for a fixed biased angle alphabet, not just bounded projected blocks. The underlying theorem is a deterministic additive algorithm for a monomial Clifford matrix element between two product vectors with fixed finite local amplitudes. No triangular, geometric, or sparsity hypothesis on the affine permutation is used.

More precisely, consider the normalized complex sum
\[
 A=\sum_{x\in\mathbb F_2^n}
       i^{L(x)}(-1)^{Q(x)}
       \prod_{i=1}^n a_i(x_i)
       \prod_{i=1}^n b_i((Tx+\beta)_i)
       \prod_{j=1}^e d_j(\ell_j(x)),
\]
where \(T\) is any invertible binary \(n\)-by-\(n\) matrix, \(\beta\) is binary, \(L\) is an ordinary linear mod-4 expression, \(Q\) is binary quadratic, and the \(\ell_j\) are affine binary forms. The scalar entries come from a fixed finite algebraic alphabet. Each local amplitude pair is real positive and squared-normalized, \(a_i(0)^2+a_i(1)^2=1\) and likewise for \(b_i,d_j\). The first-side pair \(a_i\) is additionally **unequal**, so its occupation probability is bounded away from \(1/2\); it is also bounded away from 0 and 1 by the fixed alphabet. Then there is a uniform deterministic algorithm to compute \(A\) to additive \(\varepsilon\) in \(\operatorname{poly}(n+e,1/\varepsilon)\) bit time. It either certifies \(|A|\le\varepsilon\) by a cut argument, or finds a polynomial-width exact contraction.

The application has \(a_i,b_i\) the coefficient magnitudes on the two information sets, and \(d_j\) the remaining path coefficients. Both information sets are bases of the affine code, so projection to the first parametrizes all paths bijectively and the second is an invertible affine map \(Tx+\beta\). With \(\pi/8\) Pauli rotations the required unequal pair condition holds automatically. This does not cover arbitrary endpoint codes. In particular the duplicate columns in a generic \(U^\dagger O U\) echo do not by themselves give two disjoint information sets. There is no claim of a general \(P=BQP\) compiler.

As a large-gap example outside the original pairing criterion, take even \(n\ge4\), \(Tx=x+\operatorname{parity}(x)\mathbf1\), no phase or extra factors, and equal product profiles on both sides with squared one-weight \(p
e1/2\). The map is an involution; all \(2n\) coordinate functions of its graph are distinct and nonconstant, hence single in the pairing test. The two information sets still exist. The even words are fixed; the odd words are complemented, contributing equal products across all such words. The exact overlap is
\[
              \tfrac12\bigl[1+(1-2p)^n+(2\sqrt{p(1-p)})^n\bigr]\ge\tfrac12.
\]
Thus the new receiver cannot be reduced to discarding all examples with many singles as small.

## 1. Purity of an output cut from four copies

Define a unit vector \(\psi\) on output words \(y=Tx+\beta\) by
\[
             \psi(y)=i^{L(x)}(-1)^{Q(x)}\prod_i a_i(x_i).
\]
Without the \(d_j\) factors, the target is its overlap with a normalized output product. For **any** cut \(S\) of its output qubits, the overlap is at most \((\operatorname{tr}\rho_S^2)^{1/4}\) in magnitude, since the square of the largest Schmidt coefficient is at most \((\operatorname{tr}\rho_S^2)^{1/2}\).

A factor \(d_j(\ell_j(x))\) is the sum of a constant and a linear sign, with absolute coefficient sum \(\max(d_j(0),d_j(1))\le1\). Expanding any such extra factors adds only linear terms to \(Q\), which do **not** affect cut purity (proved just below). Consequently the same cut-purity bound holds for the full \(A\). Also \(|A|\le a_*^e\) for the fixed \(a_*=\max_{j,t}d_j(t)<1\), by ignoring phases and applying Cauchy--Schwarz to the two normalized main product vectors and the permutation. In any case that survives this test there are \(O(\log(1/\varepsilon))\) extra factors. They can be tracked explicitly at the end, with no exponentially long expansion in the size of the input.

Let \(P=T^{-1}D_S T\), where \(D_S\) is output coordinate projection on \(S\). The input-space decomposition for the cut is \(\operatorname{im}P\oplus\operatorname{im}(I-P)\), even if both spaces have heavily overlapping coordinate supports. The four input words in the purity expression are \(x,x+u,x+v,x+u+v\), where \(u=P w\), \(v=(I-P)w\) and \(w\) is arbitrary. The signed phase parallelogram is exactly \((-1)^{u^T C v}\), with symmetric binary \(C\) having off-diagonal entries the polar matrix of \(Q\) and diagonal entries the coefficients of \(L\) modulo 2. Indeed the sign second difference of \(Q\) is its binary polar form. For an integer linear term \(L_i x_i\) in the fourth-root expression, the alternating sum is zero if \(u_i v_i=0\), and is \(L_i(4x_i-2)\equiv2 L_i\bmod 4\) otherwise. Global constant and linear binary signs cancel. The output translation \(\beta\) changes neither the decomposition nor purity.

Put \(q_i=2a_i(0)^2a_i(1)^2\in(0,1/2)\) and \(t_i=q_i/(1-q_i)\). In a single input coordinate, summing the four positive amplitude factors over \(x_i\) gives \(1-q_i\) if \((u_i,v_i)=(0,0)\), and \(q_i\) otherwise. The maps \((u,v)\mapsto u+v=w\) are bijective across the complementary subspaces. Therefore the exact cut formula is
\[
 \operatorname{tr}\rho_S^2
    = \mathbb E_{w\sim\bigotimes_i\operatorname{Ber}(q_i)}
         \left[
              (-1)^{(P w)^T C (I-P)w}
              \prod_{i:\ w_i=0,\ (P w)_i=1} t_i
         \right].
 \tag{1}
\]
The product accounts for a coordinate where \(u_i=v_i=1\) but \(w_i=0\). In particular the unsigned state, with phase everywhere 1, has the same expression without the sign. The purity of the signed state is no greater than that unsigned purity. Thus large non-diagonal coupling can be screened without looking at the phases.

## 2. A cut screen for strong mixing and for strong phase coupling

Use positive alphabet constants \(q_0\le q_i\le q_1<1/2\) and \(t_1=q_1/(1-q_1)<1\), chosen rational bounds if desired. We first record a useful elementary inequality: for any full-row-rank \(r\)-row binary matrix \(M\) and independent Bernoulli variables \(z_i\) with parameters in \([q_0,1/2]\),
\[
    \mathbb E\, t^{|Mz+b|} \le (1-q_0(1-t))^r,\qquad 0\le t\le1 .
 \tag{2}
\]
Choose \(r\) pivot columns, condition on all other inputs, and decompose each pivot bit into an independent uniform refresh of probability \(2q_0\) and a residual bit. Conditional on the refresh set, the image is uniform on an affine subspace of dimension equal to the number of refreshes. Such a subspace has an information set of that size. Keeping just these output coordinates gives an upper bound \(((1+t)/2)^{\#\mathrm{refresh}}\). Average their independent indicators to prove (2).

**First screen.** Greedily find disjoint row and column index sets \(I,J\) with \(P_{I,J}\) invertible, extending by any distinct unused row-column pair that preserves invertibility. Let \(r=|I|=|J|\) at termination. In the unsigned expression (1), condition on \(w\) outside \(J\) and retain product factors only for rows \(I'=\{i\in I:w_i=0\}\). The matrix \(P_{I',J}\) has row rank \(|I'|\). By (2) the conditional value is at most \((1-q_0(1-t_1))^{|I'|}\). The row-zero events on \(I\) are independent of the pivot variables on \(J\), and each has probability at least \(1-q_1\). Hence both signed and unsigned purities are at most
\[
                 c_0^r,\qquad c_0=1-(1-q_1)q_0(1-t_1)<1.
 \tag{3}
\]
This certifies \(|A|\le c_0^{r/4}\).

A small greedy \(r\) is useful regardless of whether the selected submatrix is largest. On the unused rows/columns \(W=[n]\setminus(I\cup J)\), the Schur complement of the \(I,J\) pivot block must vanish at every off-diagonal position; otherwise it gives a legal extension. Choose the corresponding diagonal matrix \(D\) so that \(P-D\) agrees on \(W\times W\) with \(P_{:,J}P_{I,J}^{-1}P_{I,:}\). The latter has rank at most \(r\); their difference is supported on the \(2r\) used rows or \(2r\) used columns, hence has rank at most \(4r\). This constructs \(D\) with \(k=\operatorname{rank}(P-D)\le5r\). These are ordinary elimination operations; \(D\) need not be an optimal or input-aligned projection.

**Second screen.** Set \(I_D=\{i:D_{ii}=1\}\) and \(h=\operatorname{rank} C_{I_D,I_D^c}\). Condition (1) by inserting affine indicators for \(z=(P-D)w\), enumerating the \(2^k\) possible \(z\). On such a slice, \(u=Dw+z\), \(v=(I-D)w+z\). The magnitude factor is \(\prod_{i:z_i=1,w_i=0}t_i\), because \(Dw\) vanishes at a coordinate where \(w_i=0\). For \(z_i=1\) this tilts the independent \(\operatorname{Ber}(q_i)\) law on \(w_i\) to a fair bit times mass \(2q_i\le1\); for \(z_i=0\) it does nothing. The phase becomes
\[
         (-1)^{(Dw)^T C (I-D)w+\text{affine linear in }w}.
\]
The quadratic polar matrix of this sign has rank exactly \(2h\). Write the slice indicator as the normalized average of dual linear characters; this leaves the polar rank unchanged and does not introduce a scaling cost. The [biased quadratic rank bound](FactorBiasedQuadraticRank.md) on each product law (all parameters in \([q_0,1-q_0]\)) gives absolute expectation at most \(c_1^h\) for \(c_1=1-2q_0^2<1\). Thus
\[
                    \operatorname{tr}\rho_S^2\le 2^k c_1^h .
 \tag{4}
\]
Conservatively bound the \(2^k\) slice masses by 1 each. In particular one can screen using an upper bound \((2^k c_1^h)^{1/4}\) on \(|A|\), without evaluating any exponential cut-purity sum.

Test (3) and (4) on all prefixes of an **arbitrary fixed order** of output coordinates. If none warrants returning zero to tolerance \(\varepsilon\), the constructed \(D\)'s have both \(k=O(\log(1/\varepsilon))\) and \(h=O(\log(1/\varepsilon))\) at every tested cut. Constants depend only on the alphabet. These screens only need comparison of rational powers with \(\varepsilon^4\), so neither magnitude thresholds nor powers require uncontrolled numerical certification.

## 3. Uncrossing the cut choices into a compatible trellis

Let \(E\) consist of the \(n\) input and \(n\) output coordinate labels; their associated linear functionals on \(x\) are the \(n\) coordinate vectors and the \(n\) rows of \(T\). Use the linear matroid rank \(r_E\) and symmetric connectivity
\[
        \lambda(A)=r_E(A)+r_E(E\setminus A)-n .
\]
Also let \(\gamma(A)=\operatorname{rank} C_{I_A,I_A^c}\), where \(I_A\) is the input part of \(A\). Both are nonnegative submodular integer functions. For \(\gamma\) one can group each input pair of columns \(e_i,C_i\) in a matrix \([I,C]\): the rank of the grouped columns from \(I_A\) is \(|I_A|+\operatorname{rank} C_{I_A^c,I_A}\); use symmetric \(C\) and subtract the modular part. Put \(f=\lambda+\gamma\).

At output prefix \(S\) the screen's \(D\) supplies a low-\(f\) cut \(A=S\cup I_D\). The rows of \(P\) span exactly the linear functions of \(y_S\), and those of \(I-P\) span those of the complementary outputs. If \(D_{ii}=1\), the row \(e_i^T\) equals the \(i\)-th row of \(P\) plus a row of \(P-D\); this adds at most \(k\) dimensions to the left span. Likewise the rows with \(D_{ii}=0\) add at most \(k\) to the right span. Thus \(\lambda(A)\le2k\) and \(\gamma(A)=h\). At every output prefix the minimum of \(f\), with those output coordinates prescribed on the left and the rest prescribed on the right, is therefore at most a common \(K=O(\log(1/\varepsilon))\).

Use polynomial-time [submodular function minimization](https://homepages.cwi.nl/~lex/files/minsubm6.pdf) with the rank-evaluable integer oracle to find the inclusion-minimal minimizer \(A_j\) at each prescribed output prefix of length \(j\). It is unique, since minimizers are closed under intersections (tie-break by \(|A|\) after multiplying \(f\) by \(2n+1\)). The \(A_j\)'s are nested: for \(j<j'\), intersection and union of their minimizers are feasible at \(j\) and \(j'\), respectively. Submodularity forces them both optimal, and minimality at \(j\) forces \(A_j\subseteq A_{j'}\).

This also gives a fine-grained order of all \(2n\) coordinates. At such a cut with \(j\) output labels and \(\lambda\le K\), the number of input labels lies in \([j-K,j+K]\), since each half contains its appropriately sized independent subset of the output basis, and each contains its independent input labels. Between successive nested cuts insert their one new output and at most \(1+2K\) new inputs, in any order. Changing one label changes \(\lambda\) by at most 1 and \(\gamma\) by at most 1. Thus **all** intermediate cuts have \(f\le5K+4\). This argument finds compatible low widths; using unrelated low-rank decompositions at each cut would not by itself provide a contraction.

## 4. Exact low-width contraction

The affine graph \(y=Tx+\beta\) has a parity check matrix \(H=[T\,I]\) of rank \(n\) in the original labeling. At a cut \(A\), carry the partial syndrome from assigned coordinate bits; it must belong both to the column span of \(H_A\) and to \(\beta+\operatorname{im} H_{A^c}\). This affine intersection has dimension \(r_H(A)+r_H(A^c)-n=\lambda(A)\). For example \(r_H(A)=|A|-n+r_E(A^c)\), since its nullspace is the homogeneous graph code restricted to support in \(A\). These equalities also justify the state count with an affine target.

Carry additionally the vector of accumulated binary linear phases on unassigned input bits from the quadratic \(Q\), with at most \(2^{\gamma(A)}\) possibilities. The diagonal mod-4 powers are local scalar weights. A third register stores one accumulated parity per extra factor \(\ell_j\), with at most \(2^e\) possibilities. Process coordinates in the nested order, inserting their two possible bit assignments and their local weight; a new input bit obtains the accumulated quadratic phase with earlier inputs and passes its own cross contribution forward. Prune invalid syndromes by binary span membership. At the end multiply by the exact extra factors and sum the states on syndrome \(\beta\). This is an exact algebraic computation with at most
\[
                         2^{5K+4+e}
\]
live states. The fixed number field and bounded local alphabet imply polynomial bit growth: each matrix element is a sum of products with known length \(O(n+e)\), even though the underlying path count is exponential. The screen already ensures \(K,e=O(\log(1/\varepsilon))\), proving the uniform deterministic bound. The zero-dimensional code is just its unique path.

The distinction between normalized scalar approximation and exact or full-distribution simulation is essential. The high-purity branch has an exact trellis; the other branch may still have difficult exponentially small values. [Van den Nest's computationally tractable-state overlap framework](https://www.rintonpress.com/xxqic13/qic-13-12/0054-0072.pdf) gives randomized estimation for related monomial overlaps; the contribution here is deterministic screening followed by a provably discoverable common rank order, applied to the global two-basis decision-amplitude certificate. Neither the full quantum circuit decision problem nor sampling hardness is settled.

Run \(\texttt{python3 verify_factor_two_basis_purity.py}\) in normal mode. The checker independently compares explicit reduced density matrices with (1), confirms the two rank screens and diagonal approximants, exhaustively selects minimal prefix cuts on small instances (not a scalable SFM implementation), and verifies the algebraic trellis against direct summation.
