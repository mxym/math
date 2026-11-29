# Uniform two-row tree width, with a sharp split-ring limit

A ring that splits completely still does not give a small universal forward tree in coefficient coordinates. In fact, for two independent uniform public ring rows its normalized tree width tends to \(2/3\), the largest possible value up to rounding. A different argument gives a uniform linear lower bound for every remaining odd field size. This sharpens the [earlier two-row, fixed-field and three-row bounds](https://github.com/mxym/math/blob/36f3a8d1b5b0de4406901fc6c42329f7765186e2/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-negacyclic-tree-diameter.md) and explains why free CRT splitting is not itself a factorization of a coefficient-wise input tensor.

Only a **known forward map and its coefficient-coordinate tensor** are considered, with all local laws supplied before drawing anything. No unknown data, decoder, concrete parameter set, or cryptographic attack is involved. There is no claim about a classical or quantum search or decision algorithm for standard Ring-LWE.

## 1. Setting and theorem

Let \(F=\mathbb F_q\) be of odd characteristic, \(n\ge2\) a power of two, and \(R=F[X]/(X^n+1)\). Fix \(\ell\ge2\). Independently sample \(a_1,\ldots,a_\ell\) uniformly in \(R\). As in the public design of the abstract ring experiment over a prime field, form the noiseless linear subspace in coefficient coordinates
\[
 C=\{(a_1x,\ldots,a_\ell x):x\in R\}\ \le F^{\ell n}.
\]
For any onto linear quotient \(H\) with kernel \(C\), define
\[
 \lambda_H(A)=\operatorname{rank}(H_A)+\operatorname{rank}(H_{\bar A})
                               -\operatorname{rank}H
\]
for a subset of coefficient indices \(A\). Define \(w(H)\) to be the smallest maximum cut dimension over subcubic trees with the \(\ell n\) coefficient indices as their leaves. This measures all exact forward tensors of the form \(\mathbf 1\{H z=c\}\) in the universal tree architecture, independently of the supplied weights. The proof also applies regardless of output basis for the known quotient \(H\).

**Fully split case.** If \(q\equiv1\pmod{2n}\), then for each fixed \(\ell\) one has, with probability \(1-O_\ell(n/q^\ell+e^{-2n})\),
\[
  n\min(1,\ell/3)-2\left\lceil\frac{(\ell+3)n}{\log q}\right\rceil
        \ \le\ w(H)\ \le\ \min(n,\lceil \ell n/3\rceil),               \tag{1}
\]
and \(\dim_F C=n\). In particular along any sequence of fully split odd fields, \(w(H)/n\to2/3\) in probability for \(\ell=2\), and \(w(H)/n\to1\) for each fixed \(\ell\ge3\). This does not assert that the matroid is uniform or that it always has maximal branchwidth exactly.

**All odd field sizes.** For \(\ell=2\) there is an absolute \(c>0\) such that \(w(H)\ge cn\) and \(\dim C=n\) with probability \(1-O(n^{-1/2})\), uniformly over every odd \(q\) as \(n\to\infty\). The same holds for the two-block quotient \([I\mid M_a]\) with uniform \(a\), where \(M_a\) denotes multiplication by \(a\). In the fully split case the sharp limit \(2/3\) also holds for this quotient. No unit condition is used for the bounds on \(\ell\) actual independent uniform rows.

The distinction between coordinate systems is essential. If the supplied random variables here were independent in the split spectral coordinates themselves, the quotient law would be a product of the independent per-spectral-coordinate laws. That observation is about a different input factorization. It neither establishes such independence of a coefficient product measure after transforming, nor concerns the continuous codifferent-error law in existing reduction theorems.

## 2. Cyclic rank averaging and matroid allocation

Let \(N=\ell n\), \(E=\{0,\ldots,n-1\}\) and let \(G=[M_{a_1}^{\mathsf T}|\cdots|M_{a_\ell}^{\mathsf T}]\), with row space \(C\). For any subset \(A\) of its \(N\) columns write \(r_G(A)\) for its column rank. By the dimension of the vectors of \(C\) supported on \(A\), or directly by rank-nullity,
\[
 \operatorname{rank}(H_A)=|A|-(\dim C-r_G(\bar A)),
 \qquad
 \lambda_H(A)=r_G(A)+r_G(\bar A)-\dim C.                         \tag{2}
\]

Assume for now that all roots \(\rho_j\) of \(X^n+1\) lie in \(F\), and let \(L_{j,u}=\rho_j^u\) be the evaluation Fourier matrix. Write \(B=(L^{-1})^{\mathsf T}\). Invertible row operations on \(G\) give the matrix
\[
 [D_1B|\cdots|D_\ell B],\qquad D_i=\operatorname{diag}(a_i(\rho_j):j\in E).
\]
All entries of all these diagonals are mutually independent uniform field elements, by CRT and the independent public rows. For \(T,U\subseteq E\) we claim
\[
                  \operatorname{rank} B_{T,U}\ \ge\ |T|\,|U|/n.     \tag{3}
\]
The row space \(V_T\) of \(B_{T,E}\) is a subspace of dimension \(|T|\), invariant under the signed cyclic shift in the coefficient coordinates: the transposed rows of \(B\) are columns of \(L^{-1}\), hence are eigenvectors of multiplication by \(X\). If \(Z\) is uniform in \(V_T\), the entropy of its coordinate projection at \(U\) equals \(\operatorname{rank}B_{T,U}\log q\). This entropy is the same at each cyclic translate of \(U\), since signs are invertible. Using any total order on the coordinates, the chain rule and conditioning give \(H(Z_S)\ge\sum_{j\in S}H(Z_j\mid Z_{<j})\). Average over the translates \(S\) of \(U\), each coordinate appearing \(|U|\) times. This proves (3) without any full-minor assumption on the Fourier matrix, which would be false.

For a fixed column subset with block index sets \(U_1,\ldots,U_\ell\), put \(r=\min(n,\sum_i |U_i|)\). For each block define a linear matroid on the **same** root index set \(E\), with element \(j\) represented by the row \(B_{j,U_i}\). By the [Edmonds–Fulkerson matroid union theorem, in its rank form from Theorem 1c](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn3p147_A1b.pdf), the largest cardinality of a disjoint union of independent sets \(S_1\sqcup\cdots\sqcup S_\ell\), one in each matroid, equals
\[
 \min_{T\subseteq E}\left(n-|T|+\sum_i\operatorname{rank}B_{T,U_i}\right).
\]
Indeed, to test whether the maximum is at least \(r\), apply their partition criterion after adjoining the uniform matroid of rank \(n-r\) to absorb unassigned elements. By (3) the displayed minimum is at least \(r\), and it is at most \(r\) by cardinality and the dimensions of the coordinate blocks. Choose a witnessing family of disjoint sets \(S_i\) of total size \(r\), and \(J_i\subseteq U_i\) of size \(|S_i|\) such that \(B_{S_i,J_i}\) is invertible. These choices depend only on the index sets and the ring, never on the random field elements.

## 3. Large rank for every cut in the split case

Restrict \([D_1B|\cdots|D_\ell B]\) to the \(r\) rows of the disjoint union and the chosen columns \(J_i\) in block \(i\), with rows and columns grouped compatibly. In each block of columns right multiply by \((B_{S_i,J_i})^{-1}\). Condition on all diagonal entries except the entries \((D_i)_{j,j}\) for \(j\in S_i\). The resulting block on rows \(S_i\) and columns of block \(i\) is diagonal with those free entries, and every off-block entry is fixed because the \(S_i\)'s are disjoint. Thus the submatrix is a fixed matrix plus a diagonal of \(r\) independent uniform entries.

For a fixed \(r\times r\) matrix \(K\) and an independent uniform random diagonal, apply symmetric row-index/column-index pivot selection in fixed order (no symmetry of the matrix is required). At the current diagonal entry, if the pivot is nonzero eliminate its row and column by the Schur complement; otherwise discard its row and column. Previously exposed diagonal entries affect only the fixed part of the remaining matrix, since the pivot row and column off the pivot are fixed at the current conditional stage. Thus conditional on all history, the pivot fails with probability \(1/q\), independently of the future diagonal values. The number of failed pivots has the \(\operatorname{Bin}(r,1/q)\) law, and the matrix rank is at least the number of successes. In particular the probability that its rank is less than \(r-t\) is bounded by \(2^r q^{-t}\) for integral \(t\ge1\), interpreted as zero on the left if \(t\ge r\). The same bound holds for the full selected column set.

Union over the \(2^{\ell n}\) column sets. With \(t=\lceil(\ell+3)n/\log q\rceil\), the exceptional probability is at most \(2^{(\ell+1)n}q^{-t}\le e^{-2n}\), since \((\ell+1)\log 2-(\ell+3)\le-2\). Thus simultaneously for every \(A\),
\[
                    r_G(A)\ge\min(n,|A|)-t.                         \tag{4}
\]
Separately, \(\dim C=n\) unless there is a spectral coordinate where all the independent diagonals vanish, of probability at most \(n q^{-\ell}\).

In any subcubic tree some edge separates between \(N/3\) and \(2N/3\) leaves, by the leaf-weighted centroid argument. On this edge (2) and (4) give \(\lambda_H\ge n\min(1,\ell/3)-2t\). Conversely, (2) is always at most \(\dim C\le n\), and at most the smaller side cardinality. Form a tree with three subtrees attached to a central vertex and each assigned at most \(\lceil N/3\rceil\) leaves; all its cuts have smaller side at most \(\lceil N/3\rceil\). This proves (1) and optimality of the leading constants. The rank statement (4) is stronger than using a distance theorem for one codeword.

## 4. The nonsplit two-row case

All irreducible factors have common degree \(f=\operatorname{ord}_{2n}(q)\), a power of two, and here \(f\ge2\). Put \(m=n/f\). We first record a uniform arithmetic constraint
\[
                              2m\le q+1.                            \tag{5}
\]
Let \(v_2(2n)=L\). Write \(f=2^j\) with \(j\ge1\). If \(q\equiv1\pmod4\), then \(L>v_2(q-1)\) and \(j=L-v_2(q-1)\) by repeated squaring, hence \(2m=2^{v_2(q-1)}\le q-1\). If \(q\equiv3\pmod4\), then \(v_2(q^{2^j}-1)=v_2(q+1)+j\) for \(j\ge1\). The minimality of \(j\) gives \(j=\max(1,L-v_2(q+1))\), so \(2m=2^{L-j}\le2^{v_2(q+1)}\le q+1\). These identities hold for any odd integer \(q\), including odd prime powers.

Use the balanced-code Hamming count from the [earlier note, §5](https://github.com/mxym/math/blob/36f3a8d1b5b0de4406901fc6c42329f7765186e2/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-negacyclic-tree-diameter.md#5-three-independent-uniform-rows-and-the-universal-array), based on [Fan–Lin, Theorem 3.3 and Corollaries 3.4–3.5](https://arxiv.org/abs/1306.5377). For a nonzero ideal \(J\) of dimension \(d\), the number of pairs in \(J^2\) of total weight at most \(2n\tau\) is at most \(q^{2dH_q(\tau)}\). For each fixed \(x\) generating \(J\), the pair \((a_1x,a_2x)\) is uniform in \(J^2\); there are at most \(q^d\) such \(x\). Choose an absolute \(\tau>0\) such that \(H_q(\tau)\le1/8\) for every \(q\ge3\), possible by the binary entropy bound. The expected number of nonzero \(x\) mapping to weight at most \(2n\tau\), including zero, is at most
\[
                     (1+q^{-3f/4})^m-1.                            \tag{6}
\]
The preceding identity uses separability and the bijection between ideals and subsets of the \(m\) factors. If \(f=2\), then \(m=n/2\), and (5) gives \(m q^{-3f/4}=O(n^{-1/2})\). If \(f\ge4\) and \(m\ge\sqrt n\), (5) gives \(m q^{-3f/4}\le m^{-2}\le n^{-1}\); if \(f\ge4\) and \(m<\sqrt n\), then \(f>\sqrt n\) and \(m q^{-3f/4}\le\sqrt n\cdot3^{-3\sqrt n/4}\). In all cases (6) is \(O(n^{-1/2})\).

On the complementary event \(C\) has dimension \(n\) and minimum Hamming weight greater than \(t=\lfloor2n\tau\rfloor\). Every set of at most \(t\) columns of \(H\) is independent. As in the earlier note, recursively split any proposed tree at balanced edges until each terminal piece has at most \(t\) leaves. Every piece still has more than \(t/3\) leaves, hence there are fewer than \(6n/t\) terminal pieces. The sum of their ranks is \(2n\), whereas the whole rank before splitting was \(n\). Each split increases this sum by at most the width, by containment of intersections in the corresponding global cut. Hence \(w(H)\ge t/6\).

Finally the event that \(a_1\) is a unit has probability at least \(1-mq^{-f}\ge1/2\), using \(q^f\ge2n+1\). Given that event the ratio \(a_2/a_1\) is exactly uniform and the quotient can be represented by \([I\mid M_a]\) up to block swaps or signs. Conditioning increases exceptional probabilities by at most two. This proves all assertions.

The split argument uses rank-entropy averaging and a matroid union to produce independent random pivots; the nonsplit argument uses existing balanced-code Hamming estimates with the arithmetic constraint (5). The additional conclusions concern this particular growing negacyclic ensemble and its forward architecture, not coding-theoretic priority claims or general computational lower bounds.
