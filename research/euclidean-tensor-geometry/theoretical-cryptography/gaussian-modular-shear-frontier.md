# Sharp shear thresholds and a short-span algorithm for Gaussian residue factorization

The coordinate residues of a correlated lattice Gaussian can be independent even when the coordinates themselves are not: the true orthogonal splitting can use an integral projection that agrees with the coordinate projection only modulo the modulus. We give the sharp cost of this effect, identify the next change of projector structure, and recover all independent partitions by rational block elimination in that range. A second construction replaces the coordinate split by the span of short integral vectors; it yields polynomial time for every fixed bound on the ratio of condition number to squared modulus, with a bounded-condition fallback for the finitely many small moduli. Neither algorithm evaluates theta values or enumerates possible projection matrices.

This concerns a fully supplied Gram matrix and residue map. In particular it does not infer a distribution from observations, recover a hidden quantity, or claim an algorithm or security consequence for a cryptographic scheme.

## 1. Statements

Let \(q\ge2\) be any integer, \(Q\) real symmetric positive definite on \(\mathbb R^n\), and let a centered Gaussian on \(\mathbb Z^n\) have mass proportional to \(\exp(-t x^{\mathsf T}Qx)\) for any \(t>0\). Write \(Y_i=x_i\bmod q\). Denote \(\lambda=\lambda_{\min}(Q)\) and \(\kappa=\lambda_{\max}(Q)/\lambda\), with eigenvalues in the supplied coordinate system. For \(r\ge0\) define
\[
                   K(r)=(\sqrt{1+r^2}+r)^2,\qquad
                   K_1(q)=K(q),\quad K_2(q)=K(\sqrt2\,q).
\]
For a cut \(A,A^{\mathrm c}\) let \(D=\operatorname{diag}({\bf1}_A)\). An **aligned projector** is an integral matrix \(P\) with
\[
       P^2=P,\qquad QP=P^{\mathsf T}Q,\qquad P\equiv D\pmod q.
  \tag{1}
\]
Throughout, matricial congruence is entrywise. We call a non-diagonal \(2\)-by-\(2\) block consisting of its diagonal entries \(1,0\) and exactly one off-diagonal entry \(+q\) or \(-q\) a **shear block** for the cut.

**Theorems.**

1. At any one \(t>0\), independence of \(Y_A,Y_{A^{\mathrm c}}\) is equivalent to existence of (1), and then it holds at every \(t>0\). If \(\kappa<K_1(q)\), the only possibility is \(P=D\): independence means the ordinary zero cross block \(Q_{A,A^{\mathrm c}}=0\). This bound is sharp in dimension two, including with a rational Gram matrix.
2. If \(\kappa<K_2(q)\), every aligned projector consists of singleton diagonal coordinates and disjoint shear blocks, each across the cut. The threshold \(K_2(q)\) is sharp for this structural statement. If \(\kappa=K_1(q)\) and a non-diagonal aligned projector exists, each of its shear pairs is a coordinate plane invariant under \(Q\); its metric is forced up to the common scale \(\lambda\). The remaining coordinates have no cross-cut coupling and have eigenvalues in \([\lambda,K_1(q)\lambda]\).
3. Under the same strict promise \(\kappa<K_2(q)\) and rational input \(Q\), a single deterministic bit-polynomial algorithm finds the **finest partition of all coordinate residues into mutually independent blocks**, simultaneously for every \(t>0\). The modulus is binary encoded, so the polynomial bound is in \(\log q\), not in \(q\).
4. For any fixed positive integer \(c\), all independent residue blocks are also deterministically computable in bit-polynomial time under \(\kappa\le c q^2\), for all \(q\ge2\). When \(q^2>c\), the new short-span algorithm takes \((n+1)^{O(c)}(c+1)^{O(c)}\operatorname{poly}(\text{bit length})\) time; when \(q^2\le c\), a bounded-condition orthogonal decomposition takes \((n+1)^{O(c^2)}(c+1)^{O(c^2)}\operatorname{poly}(\text{bit length})\). This includes many matrices beyond the shear band (for example Theorem 4 with \(c=9\) and \(q\ge4\) includes the second endpoint). The canonical compression uses a short-span subspace, not a larger list of sparsity patterns.

### The graph for Theorem 3

Use any certified \(\underline\lambda\in[0.9\lambda,\lambda]\), and put
\[
  L=\{i:Q_{ii}<12\underline\lambda\},\qquad H=[n]\setminus L.
\]
Use the matrices \(A_0=Q_{LL}\), \(B_0=Q_{LH}\), \(C_0=Q_{HH}\), in that order, and set
\[
                   F=A_0^{-1}B_0,\qquad
                   S=C_0-B_0^{\mathsf T}A_0^{-1}B_0 .
  \tag{2}
\]
Use the usual empty-dimensional interpretation if \(L\) or \(H\) is empty. Build a graph on the coordinate indices:
* within \(L\) join the distinct indices with a nonzero entry in \(A_0\);
* within \(H\) use the nonzero entries of \(S\);
* between \(L\) and \(H\) join \(i,j\) exactly if \(F_{ij}\notin q\mathbb Z\).

Its connected components are the answer. Above the promise the graph still gives an independent partition, but need not be finest, even at the endpoint \(K_2(q)\). The endpoint failure in §5 is a limitation of this test, not a computational hardness statement.

## 2. From Gaussian independence to modularly aligned orthogonal projections

For two additive sublattices \(M,N\) of a centered Euclidean lattice Gaussian, equality in their membership correlation is equivalent to an orthogonal direct sum \(L_0=L_1\perp L_2\) with \(L_1\subseteq M\) and \(L_2\subseteq N\). We use this [centered sublattice equality theorem, §§1–2 and 4](https://github.com/mxym/math/blob/3a03c4f072b87a752060c1bb6a4270d54ed3c291/research/euclidean-tensor-geometry/theoretical-cryptography/lattice-sublattice-independence.md), including the single-width quantifier. The underlying positive correlation is due to [Regev and Stephens-Davidowitz, Theorem 5.1](https://arxiv.org/abs/1502.04796); it does not by itself provide the equality implication. The fixed equality proof uses the [Gaussian shift equality lemma](https://github.com/mxym/math/blob/b07a6b91c604765deaa01446a0e5f442b746e603/research/euclidean-tensor-geometry/theoretical-cryptography/lattice-gaussian-equality-kummer.md).

Apply the equality theorem in the \(Q\) inner product to \(M=\ker Y_{A^{\mathrm c}}\) and \(N=\ker Y_A\). Independence of the full residues implies independence of their two zero events. The orthogonal splitting assigns a summand contained in \(M\) to the residue coordinates of \(A\), and one contained in \(N\) to the other coordinates. The projection onto the former is integral, and the two containment conditions say precisely \(Px\equiv D x\bmod q\) for every \(x\in\mathbb Z^n\). Conversely an integral idempotent gives a direct sum of its image and the image of \(I-P\) on \(\mathbb Z^n\); self-adjointness makes the sums orthogonal. The Gaussian weights factor, and the two residue blocks depend on separate summands. This proves (1) as an equivalence and removes \(t\) from the rest of the problem.

## 3. Sharp spectral thresholds and arithmetic of projection matrices

For a real idempotent \(P\), write it in Euclidean orthonormal coordinates \(\operatorname{im}P\oplus(\operatorname{im}P)^\perp\) in the form
\[
            P=\begin{pmatrix}I&C\\0&0\end{pmatrix}.
\]
It follows directly that \(r=\|P-P^{\mathsf T}\|_2=\|C\|_2\). The largest absolute inner product of a unit vector \(u\in\operatorname{im}P\) and a unit vector \(v\in\ker P\) is \(c=r/\sqrt{1+r^2}\), since the latter space consists of pairs \((-Cw,w)\). If \(P\) is \(Q\)-self-adjoint, choose a maximizing pair with \(u\cdot v=c\ge0\). Orthogonality in \(Q\) yields
\[
       \lambda(2+2c)\le \|u+v\|_Q^2
       =\|u-v\|_Q^2\le \lambda\kappa(2-2c).
\]
Hence \(\kappa\ge(1+c)/(1-c)=K(r)\), the subspace-angle version of [the generalized Wielandt inequality](https://www.mathnet.ru/links/eff68f3dd941e6f5255e21bc98c79bcd/emj75.pdf). Empty image or kernel gives the trivial symmetric cases.

By (1), \(P-P^{\mathsf T}\) has entries in \(q\mathbb Z\). If it is nonzero, its norm is at least \(q\). If it is zero, \(P\) is a symmetric integral idempotent: its diagonal entries lie in \([0,1]\) and hence are \(0\) or \(1\), and \((P^2)_{ii}=P_{ii}\) forces every off-diagonal entry to vanish. Congruence then gives \(P=D\). For sharpness let
\[
       P=\begin{pmatrix}1&q\\0&0\end{pmatrix},
       \qquad Q=\begin{pmatrix}1&q\\q&1+2q^2\end{pmatrix}.
   \tag{3}
\]
The identities in (1) are immediate and the eigenvalues are
\(1+q^2\pm q\sqrt{1+q^2}\), whose ratio is \(K(q)\). This proves Theorem 1, including failure of the zero-cross-block criterion at exact equality.

For Theorem 2 suppose \(\kappa<K_2(q)\). Set \(J=P+P^{\mathsf T}-I\), \(U=P-P^{\mathsf T}\). Then
\[
                    JU+UJ=0,\qquad J^2+U^2=I .
  \tag{4}
\]
Each column of \(U/q\) is an integer vector of norm \(<\sqrt2\). Since \(U\) is skew, its nonzero support is a matching with entries \(\pm q\). The paired and unpaired coordinate subspaces are the distinct eigenspaces of \(U^2\) and are preserved by \(J\). On the unpaired space \(\|J\|\le1\) and all off-diagonal entries of \(J\) are multiples of \(2q\); hence \(J\) there is diagonal. On the paired space \(\|J\|=\sqrt{1+q^2}<2q\), and off the matching \(J_{ij}\) is again a multiple of \(2q\), so it is zero. On a matched pair \(J_{ij}\) is an odd multiple of \(q\), hence it is \(\pm q\). Now the diagonal of \(J^2=(1+q^2)I\) on the pairs gives \(J_{ii}=\pm1\). Its off-diagonal on a pair gives \(J_{ii}+J_{jj}=0\). Therefore the diagonals of \(P\) are exactly \(D\), the endpoints have opposite diagonal values, and \(P=(I+J+U)/2\) has just one \(\pm q\) departure from \(D\) on each pair. This is the asserted structure.

At the first threshold each shear pair achieves the maximal angle in the above estimate, and both Rayleigh inequalities for its \(u\pm v\) are equalities. These vectors span its two-coordinate plane and must be extreme eigenvectors of \(Q\); their eigenvalues, ratio and eigendirections fix the pair metric up to the common \(\lambda\). The planes are reducing subspaces. On the remaining coordinates \(P=D\), so there \(Q\) commutes with \(D\). Conversely these prescribed pair metrics with an allowed remaining block realize equality by the same Rayleigh argument and (1).

## 4. The high-to-low mechanism and one graph for every cut

Suppose a nonzero shear entry is \(P_{ij}=\pm q\) with target row \(i\) and source column \(j\). No other coordinates take part in this pair. The \(ij\) equation of \(QP=P^{\mathsf T}Q\) and opposite diagonal values show \(|Q_{ij}|=qQ_{ii}\). The \(ij\) principal minor of \(Q-\lambda I\succeq0\) gives, with \(a=Q_{ii}/\lambda>1\),
\[
 \frac{Q_{jj}}{\lambda}
      \ \ge\ 1+\frac{q^2 a^2}{a-1}\ \ge\ 1+4q^2\ \ge\ 17.
  \tag{5}
\]
On the other hand
\[
 \frac{a^2}{a-1}
      <\frac{K_2(q)-1}{q^2}
      =4+2\sqrt{\,4+2/q^2\,}<9.
\]
This implies \(a<9\). Thus every shear points from a source in \(H\) to a target in \(L\), uniformly over all cuts, since \(12\underline\lambda/\lambda\in[10.8,12]\). In particular \(P\) has diagonal \(D\), no \(HL\) block, and its \(LH\) block \(R\) has entries in \(q\mathbb Z\). We no longer need to impose disjointness while deciding whether such a projector exists.

Block completion of squares in (2) reads
\[
        Q=T^{\mathsf T}\operatorname{diag}(A_0,S)T,\qquad
        T=\begin{pmatrix}I&F\\0&I\end{pmatrix}.
\]
Conjugating \(P=\begin{pmatrix}D_L&R\\0&D_H\end{pmatrix}\) by \(T\) gives an upper block triangular matrix with diagonals \(D_L,D_H\) and \(LH\) block \(R+F D_H-D_L F\). A block upper triangular matrix is self-adjoint for the block diagonal positive metric \(\operatorname{diag}(A_0,S)\) only if its upper off-block vanishes. The diagonal equations are \(A_0D_L=D_LA_0\) and \(S D_H=D_H S\). Therefore \(P=T^{-1}DT\) is the only candidate with the indicated structure, with cross block
\[
                         R=D_LF-FD_H.
  \tag{6}
\]
Whenever the two commute equations hold and \(R\in q\mathbb Z^{L\times H}\), this formula gives an actual aligned projector: its idempotence follows by conjugation, without assumptions about \(F\) being integral. These equations are equivalent to the cut not crossing a graph edge in §1. This proves necessity under the promise and sufficiency without it. It avoids comparing tiny probabilities or making cancellation assumptions about them.

A partition is independent if and only if every one of its blocks is independent of its complement. One implication is immediate; for the other, remove a block at a time from the joint law, keeping the remaining block-independence implications under marginalization. Therefore the graph components give its finest independent partition. They also certify a simultaneous lattice splitting: for each component \(B\), the integer projector in (6) is \(T^{-1}D_B T\), so the projectors add to \(I\) and have pairwise zero product. Their images are pairwise \(Q\)-orthogonal. For rational \(Q\), compute a certified relative bracket on \(\lambda\) by rational bisection and a positive-definiteness test. For example clear denominators to a positive definite integer matrix \(M\); if \(U_0\ge\|M\|_2\) is the dimension times its maximum absolute entry then \(\lambda_{\min}(M)\ge U_0^{1-n}\) by its positive integer determinant. This is a polynomial-bit starting bracket; Sylvester's criterion or exact rational elimination performs each definiteness test. Obtain a lower point at least \(0.9\lambda\) after polynomially many bisection steps in that bracket and rescale. Rational linear algebra computes (2) with polynomial bit sizes. All graph comparisons are exact, including the divisibility test in (6), and require no factorization of \(q\).

## 5. The second threshold is sharp

Take two target coordinates and one source, \(b=(q,q)^{\mathsf T}\), \(r=\|b\|=\sqrt2\,q\), and put
\[
 P=\begin{pmatrix}I_2&b\\0&0\end{pmatrix},\qquad
 Q=\begin{pmatrix}A_1&b\\ b^{\mathsf T}&1+2r^2\end{pmatrix},
  \tag{7}
\]
where \(A_1\) acts as \(1\) in the \(b\) direction and as \(4q^2\) in the perpendicular line. In particular \(A_1\) is rational. One verifies (1) with \(D=\operatorname{diag}(1,1,0)\). The two-dimensional extreme block in the normalized \(b\) direction and the third coordinate has eigenvalues \(1+r^2\pm r\sqrt{1+r^2}\); the remaining eigenvalue \(4q^2=2r^2\) lies strictly between them. Hence \(\kappa=K_2(q)\). The projector has two departures in a single column, so it is not a matching of shear pairs. In fact no other aligned projector for this cut can have the matching structure. To see uniqueness, every integral orthogonal splitting groups the intrinsic indecomposable lattice summands (as in the linked centered equality theorem, §2); two such projections commute. Their difference has spectrum in \(\{-1,0,1\}\) and is divisible by \(q\). If it had a nonzero eigenvalue, division by \(q\) would give an integer matrix with rational nonintegral eigenvalue, impossible by the monic characteristic polynomial. Thus two aligned projectors for a cut coincide.

For (7), the smallest eigenvalue is \(1/(1+r/\sqrt{1+r^2})<2/3\), so every diagonal entry is \(>8>12\lambda\) for \(q\ge2\). The graph method would put all coordinates in \(H\); the cross entries \(b\) of \(Q\) would connect the cut that (7) actually splits. This demonstrates failure of the coordinate high/low formula beyond the strict band. The short-span formula below, with \(c=9\) and \(q\ge4\), already succeeds on this entire boundary family.

## 6. One short span replaces coordinate sparsity at every fixed ratio

Assume \(\kappa\le c q^2\) and \(q^2>c\), for a fixed positive integer \(c\). Use a rational upper bracket \(\bar\lambda\) with
\(\lambda\le\bar\lambda\le(1+1/(2c))\lambda\), and set \(E_0=c\bar\lambda\). Thus
\[
             \lambda_{\max}(Q)/q^2\le E_0<q^2\lambda .
  \tag{8}
\]
Let \(W=\operatorname{span}_{\mathbb R}\{z\in\mathbb Z^n:Q[z]\le E_0\}\), where \(Q[z]=z^{\mathsf T}Qz\). This is a supplied, deterministically computable rational subspace; it is not necessary to find short vectors of energy beyond this cutoff.

Suppose \(P\) is aligned for any cut \(D\). Each column of \((P-D)/q\) is either \(P e_j/q\) or \(-(I-P)e_j/q\), according as \(D_{jj}=0\) or \(1\). Since \(P,I-P\) are orthogonal in the \(Q\) metric, each such integral column has \(Q\)-energy at most \(Q[e_j]/q^2\le E_0\). Thus \(\operatorname{im}(P-D)\subseteq W\). Conversely on each short integral generator \(v\), \(Pv\) is still integral and short, so \(P\) preserves \(W\). In Euclidean coordinates, \((P-D)v\) equals the coordinates of \(Pv\) outside the cut and the negatives of those of \((I-P)v\) inside. This gives
\[
  \|(P-D)v\|_2^2
      \le \|Pv\|_2^2+\|(I-P)v\|_2^2
      \le \lambda^{-1}\bigl(Q[Pv]+Q[(I-P)v]\bigr)
      =\lambda^{-1}Q[v]<q^2 .
\]
It is an integral multiple of \(q\) in each coordinate and therefore vanishes. Consequently \(D\) preserves \(W\), \(P|_W=D|_W\), and \(P\) induces \(D\) on the quotient by \(W\). These are the two pieces of a common block triangular form, even when the shear graph of \(P-P^{\mathsf T}\) is not a matching.

Here is an explicit graph for the whole partition. Let \(E_W\) be the ordinary Euclidean orthogonal projector onto \(W\). A coordinate projector \(D\) preserves \(W\) exactly when it commutes with \(E_W\). Consequently \(D\) is constant on each cell \(B_a\) of the graph of nonzero off-diagonal entries of \(E_W\), and conversely. These cells split both \(W\) and its Euclidean orthogonal complement into coordinate-supported subspaces. Within each cell take rational basis matrices \(U_a\) of \(W\cap\mathbb R^{B_a}\) and \(V_a\) of \(W^\perp\cap\mathbb R^{B_a}\). Concatenate them as \(\mathcal R=[U,V]\) (all \(U_a\) first) and write
\[
       \mathcal R^{\mathsf T}Q\mathcal R=
       \begin{pmatrix} A&B\\ B^{\mathsf T}&C\end{pmatrix},\qquad
       F=A^{-1}B,\quad S=C-B^{\mathsf T}F,
       \quad Z=[0,I]\mathcal R^{-1}.
  \tag{9}
\]
All are rational with the usual conventions for empty blocks. The rows of \(Z\) corresponding to \(V_b\), denoted \(Z_b\), are supported on \(B_b\); they extract the \(V_b\)-coefficients. Use \(A_{ab},S_{ab},F_{ab}\) for blocks by the indicated cells in these bases.

Make a graph on the cells. Join two different cells \(a,b\) if at least one of
\[
      A_{ab}\ne0,\qquad S_{ab}\ne0,\qquad
      U_a F_{ab} Z_b\notin q\mathbb Z^{n\times n},\qquad
      U_b F_{ba} Z_a\notin q\mathbb Z^{n\times n}
  \tag{10}
\]
holds. Expand its connected components back to coordinate sets. These sets give the finest independent partition.

To prove this, a cut with constants \(d_a\in\{0,1\}\) on the cells has a diagonal matrix in the basis \(\mathcal R\), with blocks \(D_U,D_V\). The necessary properties of \(P\) just proved say that its matrix in this basis is upper triangular by blocks, with the same diagonals. The identical Schur argument as in §4 shows that an orthogonal projector of this form must commute with \(A,S\) on these diagonal blocks and have upper block \(D_UF-FD_V\). It is then idempotent by conjugacy with \(D\) and has the required orthogonality. Back in the original coordinates its difference from \(D\) has \(B_a\times B_b\) block
\[
                       (d_a-d_b)\, U_a F_{ab}Z_b .
  \tag{11}
\]
The right-hand matrix has no entries outside this coordinate block. Different pairs of cells therefore never cancel in the congruence test, and (10) is precisely the full self-adjointness and divisibility condition. This proves necessity and sufficiency for every cut, and hence for the finest partition, without guessing or bounding the number of off-diagonal projector entries.

An equivalent basis-free implementation is to put \(V_0=I-E_W\) and let \(P_Q\) be the \(Q\)-orthogonal projector onto \(W\). The coordinate blocks tested by (10) are then those of \(E_WQE_W\), \(V_0(Q-QP_Q)V_0\), and \(P_QV_0\), respectively. For the first two, vanishing of a block is invariant under the rational basis change within its two cells. The last is literally the off-diagonal operator \(UFZ\) from (11).

Finally \(Q[z]\le E_0\) implies \(\|z\|_2^2\le c+\tfrac12\), so integral vectors to consider have squared Euclidean norm at most \(c\). Enumerate their supports of size at most \(c\) and entries of magnitude at most \(\sqrt c\); evaluate \(Q[z]\) exactly and retain a rational basis of their span. There are \((n+1)^{O(c)}(c+1)^{O(c)}\) trials. All subsequent steps are bit-polynomial rational linear algebra in the input and basis size, including the certified eigenvalue bracket, splitting projections, and checks in (10). This proves the large-modulus part of Theorem 4.
When \(q^2\le c\), use \(\kappa\le c^2\) and the elementary orthogonal decomposition by short indecomposable vectors. Here are the details to keep the full parameter statement constructive. Set \(E_1=\max_i Q[e_i]\), and enumerate the nonzero integral vectors \(x\) with \(Q[x]\le E_1\). Their squared Euclidean norms are at most \(c^2\). Keep those not expressible as a sum \(x=y+z\) of nonzero integral vectors with \(\langle y,z\rangle_Q\ge0\). Such a splitting uses strictly shorter vectors, so testing against the enumerated list suffices. By induction on the finite ordered energy list, the kept vectors generate every \(e_i\), hence the full lattice. Join two kept vectors when their \(Q\)-inner product is nonzero. Connected components generate mutually orthogonal summands, and any orthogonal decomposition must place each kept vector wholly in one summand. Therefore these are exactly the intrinsic indecomposable blocks from the earlier equality theorem (equivalently, one can use [Hemkemeier–Vallentin](https://arxiv.org/abs/math/0604320)). For each such block, form the union of coordinate supports of its generators modulo \(q\). A cut is possible exactly when it puts each of these supports entirely on one side: this is precisely the grouping of integral orthogonal summands in (1). Join the coordinates within each such support to get the finest partition. Enumeration and pairwise tests take \((n+1)^{O(c^2)}(c+1)^{O(c^2)}\operatorname{poly}(\text{bit length})\) time. This fallback has no growing numerical parameter \(q\).

There is no polynomial-time claim for an unbounded ratio \(\kappa/q^2\).

**Comparison with prior work.** The exact locus as a union over integral orthogonal projections is already in the linked centered sublattice equality theorem, §4. This note adds the sharp two numerical thresholds, the arithmetic matching description, and both Schur-complement graphs: coordinate-based in the strict band and short-span-based under an arbitrary fixed condition-number ratio. [Hemkemeier and Vallentin](https://arxiv.org/abs/math/0604320) study general orthogonal lattice decomposition via lattice-vector methods; our complexity claim is limited to the supplied coordinate residue map and condition-number promise. A proof of Theorem 1's first equivalence inherits the stated centered Gaussian equality theorem; it does not apply to arbitrary shifts of the center or arbitrary non-Gaussian laws.

**Replay.** Run `node verify-gaussian-modular-shear-frontier.js`. It checks the two rational boundary families, enumerates congruent small integral idempotents, and compares every cut of generated rational forms to an exhaustive disjoint signed-shear search. It also replays the short-span graph on the same lower-band inputs and on/beyond the second endpoint where the coordinate graph can fail. Small-modulus boundary examples are also checked via the short indecomposable-vector fallback. The spectral and rational block checks use exact arithmetic.
