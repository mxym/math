# Unpinned moments of the local-square table: a readout test and a local compatibility theorem

This note uses the exact one-hot table model of [the moment-gap note at 2f104477](https://github.com/mxym/math/blob/2f10447787545336a5fb00c07ecfb4575d60eac7/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-degree-two-moment-gap.md), applied to [the pinned local-square panel](https://github.com/mxym/math/blob/7b62285603a3f20bca7e72161212894a645638a2/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-window-isolation.md). A level-\(d\) functional has total degree \(2d\). The variable \(s\) is **not fixed to a proposed value** in the statements below.

Two distinct results apply. In the full relaxation, sufficiently low rank of the scalar Hankel matrix forces genuine integer survivors. Separately, many proper subpanels can support exactly the same low-order sum-bit moments, without committing to a common integer. The latter does not construct a feasible full higher-order moment functional.

## 1. Low scalar Hankel rank really does give a global readout

Let \(L\) be a feasible level-\(d\) functional for the full table equations, \(d\ge2\), and form the \(d\)-by-\(d\) matrix
\[
                 H(s)=\big(L(s^{i+j})\big)_{0\le i,j\le d-1}.
\]
If this matrix is singular, let \(G\) be the monic polynomial of least degree \(k\le d-1\) satisfying \(L(G(s)^2)=0\). Then \(G\) has \(k\) distinct real roots, **each an actual integer survivor in the window**. In particular, when the integer survivor is unique, every feasible level-\(d\) functional satisfies exactly the following alternative:

* \(L((s-s_*)^2)=0\) at the true survivor \(s_*\);
* \(H(s)\) is positive definite.

At level 4, a feasible unpinned functional distinct in this sense therefore has full scalar Hankel rank 4. This is stronger than requiring the rank of the sum-bit submatrix to be greater than one. It does not say the second alternative occurs.

**The canonical row catches a pinned real, not only a pinned integer.**
First, in any feasible degree-four functional, \(L((s-u)^2)=0\) for a real \(u\) implies that \(u\) is an integer survivor. Extend the fixed-integer argument in the preceding note as follows. In a row of modulus \(Q\), the candidate targets for its quotient are the real numbers \((u-r)/Q\) for its canonical allowed residues \(0\le r<Q\). Their span is strictly less than 1. At an unread high quotient bit of weight \(W\), shift these targets by the already fixed prefix, preserving their span. Either all shifted targets are below \(W\), or all are above \(W-1\), since otherwise their span would be at least 1. The first condition forces high bit 0 and the second high bit 1, by the same bit and selector pair-positivity tests: the quotient times its high bit is at least \(W\) times the high-bit mean, while the quotient times the complement is at most \(W-1\) times the complement mean. These inequalities and the bounds obtained from the shifted targets use only products of two literals, nonnegative in degree four by their Boolean square reductions. Thus all quotient bits become deterministic, giving an integer quotient \(t\). If the quotient list is empty, it already equals zero.

The row identity and the zero norm of \(s-u\) then give
\[
        \sum_{r\in R} L(y_r)\big(r+Q t-u\big)^2=0.
\]
One-hot exclusions justify the sum of squares, and the nonnegative selector means sum to one. This forces \(u=r+Qt\) for an allowed residue. The window bounds follow from the sum and slack bit expectations, and the argument works for every row.

**Extracting every root.**
By \(L(1)=1\), \(k\ge1\). Give the space of polynomials in \(s\) of degree \(<k\) the inner product \(L(fg)\), which is positive definite by minimality of \(G\). Multiplication by \(s\) modulo \(G\) is self-adjoint: for \(f,g\) in the space, reducing \(sf\) or \(sg\) changes the tested inner product by a multiple of \(L(Gg)\) or \(L(Gf)\), both zero by positive semidefiniteness and \(L(G^2)=0\). The constant polynomial is cyclic for this operator, since its first \(k\) powers give the ordered monomial basis. Consequently the minimal polynomial of the real self-adjoint operator is \(G\), with all roots real and simple.

For each such root \(u_i\), let \(P_i\) be its Lagrange basis polynomial, of degree \(k-1\), and define
\[
              L_i(f)=\frac{L(P_i(s)^2f)}{L(P_i(s)^2)} .
\]
The denominator is positive by minimality. The conditioned functional satisfies all original equalities and moment positivity at level \(d-k+1\): multiplying any allowable test by \(P_i^2\) is within the original degree, and the square test is the square of \(P_i\) times its test polynomial. The identity
\((s-u_i)P_i(s)=G(s)/G'(u_i)\) now gives \(L_i((s-u_i)^2)=0\). Since \(d-k+1\ge2\), the preceding argument proves that \(u_i\) is a true survivor. If there is only one survivor, \(k=1\) and the zero-variance alternative follows. No atomic representation of the entire multivariate functional is being assumed.

**Two precise tests.**
Given exact rational moments of polynomial bit size, the Hankel nullspace and its least-degree polynomial are computable by exact linear algebra. For fixed \(d\), the genuine integer roots of the resulting polynomial can be isolated and checked in polynomial bit time. One may alternatively look for an input-only, sufficient equality certificate: in the rational linear span of all products of the defining equalities with monomials up to total degree \(d\), test for a nonzero scalar polynomial \(G(s)\) of degree at most \(d-1\). This intersection is calculable by rational linear algebra at fixed \(d\) on the explicit encoding. Multiplying an obtained representation of \(G\) by \(G\) proves \(L(G(s)^2)=0\) in any feasible level-\(d\) functional. If the instance has an integer solution, a nonzero constant cannot appear. Neither test guarantees that the required nullspace or equality certificate exists for the pinned family.

There is a second rank consequence: if the degree-one Gram submatrix indexed by \(1\) and all sum bits has rank \(r\le d-1\), then in a unique-survivor input those bits are deterministic at the true value. Select \(r-1\) sum bits whose vectors, together with that of 1, span this submatrix. Condition on each assignment to them with positive weight, using its product of \(r-1\) Boolean literals. Such conditioning consumes at most \(r-1\) levels: for an indicator \(I\) of degree \(r-1\), \(L(I f^2)=L((I f)^2)\) whenever \(\deg f\le d-r+1\), by the Boolean equalities. Each original affine vector dependence \(\lambda\) among the sum bits has \(L(\lambda^2)=0\), and \(L(I\lambda^2)=0\) by the original moment Cauchy--Schwarz inequality with \(\deg(I\lambda)=r\le d\). Hence all sum bits are pinned in each component. The remaining level is at least two; the canonical row argument applies. Summing over all positive-weight components gives the assertion. This rank condition is only a sufficient test on a given functional.

## 2. Many proper subpanels have exactly matching low-order sum-bit moments

Fix an integer moment degree \(k\ge1\). For the original panel, let \(Q_2=2^e\) and fix the low \(e\) sum bits so that \(s\equiv N+1\bmod Q_2\). More precisely, write \(s=A+\operatorname{bin}(\mathbf z)\), and choose \(0\le z_0<2^e\) with \(A+z_0\equiv N+1\bmod Q_2\). Choose the largest \(n\) with the full dyadic block
\[
                   s=A+z_0+2^e x,\qquad 0\le x<2^n,
\]
inside the window. Its \(n\) free bits are contiguous sum bits. For all sufficiently large input lengths, \(n=L/2-O(\log L)\).

Select any \(t\) of the odd-prime rows, and in **each selected row** prescribe an arbitrary allowed residue. If
\[
                t\le \frac{n}{512(2k+1)\log_2 L},                \tag{1}
\]
then there is a positive rational probability law on true solutions of these selected rows and the fixed 2-row, in the dyadic block, such that the free sum bits have all moments of degree at most \(k\) **exactly** as independent fair bits. The remaining sum bits are fixed by the block. Every complete local assignment here can use its actual quotient, slack and selected one-hot residues. No local condition is imposed for the other odd rows.

**Small discrepancy for low-degree Walsh tests.**
The specified odd residues put \(x\) in one residue class \(r\bmod M\), where \(M\) is the product of the selected odd moduli. Let \(\nu\) be uniform on that progression restricted to the dyadic block. For a subset \(S\) of the \(n\) bit positions let \(\chi_S(x)=(-1)^{\sum_{i\in S}x_i}\). For \(0<|S|\le2k\), a contiguous run of at least
\[
                    b=\left\lfloor \frac{n-2k}{2k+1}\right\rfloor
\]
positions avoids \(S\). Fix every bit outside that run. On the resulting subblock, \(\chi_S\) is constant and \(x\) runs along a progression of step a power of 2. This step is coprime to \(M\), so the count in the required residue differs from \(2^{b'}/M\) by at most 1 for a run of length \(b'\ge b\). Over the whole dyadic block the unfiltered sum of \(\chi_S\) is zero; thus the filtered sum has absolute value at most \(2^{n-b'}\). The progression contains at least \(2^n/(2M)\) points once \(2^n\ge2M\), giving
\[
                         |E_\nu\chi_S|\le 2M\,2^{-b}.
\]

**A positive exact correction.**
Index \(P=\sum_{h=0}^k\binom nh\) functions \(\chi_S\) by \(|S|\le k\), including the constant. Their Gram matrix \(K\) under \(\nu\) has diagonal 1 and all other entries bounded in absolute value by \(2M\,2^{-b}\), since \(\chi_S\chi_T=\chi_{S\triangle T}\). The maximum absolute column sum of \(K-I\) is therefore at most \(2P M\,2^{-b}\). Each row modulus is at most \(L^{128}\), so by (1) this bound tends to zero for fixed \(k\), uniformly over the rows and prescribed residues. For sufficiently large \(L\) it is less than \(1/3\). Let \(e_0\) denote the coordinate vector of the constant, \(c=K^{-1}e_0\). The Neumann bound gives \(\|c-e_0\|_1<1/2\). Therefore
\[
                            w(x)=\sum_{|S|\le k}c_S \chi_S(x)
\]
is a strictly positive rational weight, with \(E_\nu w=1\) and \(E_\nu(w\chi_S)=0\) for all nonempty \(|S|\le k\). The corrected probability measure proves the statement. This is an existence proof; it makes no claim that the exact Gram entries on an exponentially wide block can themselves be computed in polynomial bit time.

**Boundary of the comparison.**
These distributions match only the stated sum-bit moments. They need not agree on shared auxiliary-variable or window-slack moments, and constructing a positive-semidefinite **full** matrix including arbitrary mixed row monomials is a separate condition. In particular this is not a level-2 or level-4 counterexample for the full one-hot model. Unique integer existence, compatible central marginals of subpanels, and global semidefinite feasibility are distinct assertions.

**Finite checks.**
For the correction formula, exact rational elimination and direct positive-weight tests on \((n,k,M,r)=(10,1,15,2),(11,1,21,7),(12,2,3,2),(13,2,5,4)\) give respectively \(69,98,1365,1638\) support points, with positive weights and all stated Walsh moments exact (11, 12, 79 and 92 moment equations). Exact scalar Hankel elimination for every 1-, 2- or 3-element subset of \(\{0,\ldots,8\}\), with weights proportional to atom plus 1, recovers the product of the distinct linear factors in all 129 cases. These are small tests of the Gram and spectral calculations, not full higher-order SDP runs or factor searches.

The spectral compression uses classical truncated-moment ideas, as in [Curto and Fialkow](https://doi.org/10.1090/memo/0648); the added constraint is preservation of all specified row equations under the reduced-degree tests. The two results together leave open whether unpinned higher-order moments for the full pinned panel always satisfy a low-rank readout test, or instead admit false spread-out functionals. There is no algorithm for general integer factorization in this note.
