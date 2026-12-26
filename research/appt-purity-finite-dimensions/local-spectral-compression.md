# Local compression preserving all spectral comparisons by convexity

**Yongxian Zhang** · AI-assisted research draft. These statements concern complex bipartite spaces. No claim of priority or independent verification is made.

For a Hermitian matrix $W$ write $w(W)$ for the decreasing list of its eigenvalues. Pad reduced matrices with zeros up to the original dimension **before** sorting. Consider nonzero block-positive matrices, meaning nonnegative expectation on every product vector. Their trace is positive by the [block norm inequality](en/triangular.md#1-local-marginals).

**Theorem 1.** Let $W$ be block positive of trace one with $p$ positive and $q$ negative eigenvalues. Then $w(W)$ belongs to the convex hull of permutations of spectra of trace-one block-positive matrices with at most $p$ positive and at most $q$ negative eigenvalues and with both local dimensions at most
$$
                            \left\lfloor\sqrt{2pq+1}\right\rfloor . \tag{1}
$$
Each spectral comparison with an ordered list of real weights is preserved as an upper bound. If $W$ detects an APPT operator by negative trace pairing, at least one reduced matrix detects an APPT operator, allowing a change of orientation.

**Proof.** Work on the two local supports, the smallest local spaces whose tensor product contains the range. Suppose the first dimension $a$ has $a^2>2pq+1$. Write $W=UU^*-VV^*$ with $p,q$ columns respectively, using orthogonal eigenvectors scaled by square roots of the eigenvalue magnitudes. Solve on Hermitian $a$-by-$a$ matrices $D$ the real homogeneous equations
$$
       U^*(D\otimes I)V=0,\qquad
       \mathrm{Tr}\big(W(D\otimes I)\big)=0 . \tag{2}
$$
There is a nonzero solution by dimension count. It is indefinite, since the marginal of $W$ on its local support is positive definite. Indeed a zero marginal row makes the diagonal block and then every incident block zero by the block norm bound.

Use the two endpoints of $I+tD\succeq0$. At either endpoint put $L_t=\sqrt{I+tD}\otimes I$ and $W_t=L_t W L_t$. This is block positive of trace one and lives on a strictly smaller first factor. The two column spaces $L_t U,L_t V$ are still mutually orthogonal by (2). Hence $W_t$ has the spectrum of the block matrix
$$
    U^*(I+tD\otimes I)U \ \oplus\
   -V^*(I+tD\otimes I)V \ \oplus\ 0_{N-p-q}, \tag{3}
$$
where $I+tD\otimes I$ denotes $I_N+t(D\otimes I)$. Its diagonal at $t=0$ lists the original eigenvalues up to permutation. The matrix in (3) is affine in $t$. Each endpoint diagonal is a doubly stochastic average of the eigenvalue list at that endpoint by taking squared moduli of diagonalizing unitary entries. Averaging the two endpoint diagonals at mean parameter zero therefore gives the desired convex combination. Iterate on either side, updating the inertia if desired. Both local dimensions are nonincreasing, with their sum strictly decreasing at each step.

For detection take the weights to be the negatives of the eigenvalues of the APPT operator in increasing order. By rearrangement some endpoint has a strictly positive maximum pairing with those weights. Embed it on a smaller product support, orient the original APPT eigenvalues for this pairing and compress to that support. APPT passes to this compression since any unitary on the smaller space extends by the identity, and PPT is preserved by local compression. $\square$

For comparison, the [inertia bound](bilinear-inertia.md) controls the number of negative directions using only $p$. Here the local dimension bound grows only as $\sqrt p$ for bounded $q$. For example, a counterexample with $q=1$ and $p\le7$ would give one on at most $3\times3$.

## 2. Fewer constraints for one spectrum

Fix real decreasing weights $x_i$. Select a scalar $c$ between $x_p$ and $x_{N-q+1}$ if both signs occur. Write $h$ for the number of positive eigenvalue slots with $x_i>c$ and $k$ for the number of negative slots with $x_i<c$. Let $U_1,V_1$ denote the corresponding columns of $U,V$. To preserve the maximum of this particular weighted sum as an upper bound one can replace the first constraints in (2) by
$$
     U_1^*(D\otimes I)V=0,\qquad U^*(D\otimes I)V_1=0. \tag{4}
$$
There are at most $2(hq+kp-hk)$ real constraints before the trace condition. Thus a reduction is possible if a local dimension squared exceeds $1+2(hq+kp-hk)$. The condition can be reevaluated at each step. A branch with no negative eigenvalues already has nonnegative pairing with any positive operator.

To verify the claim subtract $c$ from all weights, adding back the same trace term at the end. The top $h$ eigenvalues of $W_t$ dominate those of the positive Gram block for $L_t U_1$, in decreasing order. Indeed on the orthogonal complement of $\mathrm{ran}(L_tV)$ the compression is positive and dominates $(L_tU_1)(L_tU_1)^*$. This complement has dimension at least $N-q\ge h$ in the padded space. Use the same argument for $-W_t$ and $V_1$. The intervening eigenvalues in slots $p+1,\ldots,N-q$ stay zero since neither sign count can increase. For each selected Gram block the nonnegative decreasing weights paired with its eigenvalues dominate their pairing with its diagonal. Both diagonals are affine in $t$ and coincide with the required magnitudes at zero. The endpoint average therefore dominates the original weighted sum. This argument requires no simplicity assumption on any eigenvalue.
