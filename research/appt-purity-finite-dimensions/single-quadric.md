# All single quadratic tests have the same spectral threshold

**Yongxian Zhang** · AI-assisted research draft. No claim of priority or independent verification.

Work over $\mathbb C$, with local dimensions $m,n\ge2$ and $N=mn$. A product vector is precisely a vector whose coefficient matrix has rank at most one, allowing zero. Its $2\times2$ minors vanish. Write $\mathcal Q$ for all complex symmetric matrices $Q$ such that
$$
 (a\otimes b)^T Q(a\otimes b)=0
$$
for every $a,b$. The transpose here has **no** conjugation. This is the linear span of the quadratic forms given by these minors, as follows by collecting monomials.

Call a positive matrix $Y$ decomposable on a quadric $Q$ if there are unnormalized vectors $z_j$ with
$$
 Y=\sum_j z_jz_j^*,\qquad z_j^T Q z_j=0\quad\text{for every }j .
$$
The passage from separability to simultaneous zero diagonals is discussed by [Neven and Bastin](https://arxiv.org/abs/1806.11071). We study the spectral guarantee when the decomposition may depend on the chosen linear combination of minors.

**Theorem 1.** For decreasing nonnegative eigenvalues $\lambda_1,\ldots,\lambda_N$, the following are equivalent.

1. Every positive matrix with this spectrum is decomposable on each $Q\in\mathcal Q$, with a separate decomposition allowed for each $Q$.
2. The same holds for a single fixed nonzero coordinate minor in place of all $Q$.
3. The four entries at the ends satisfy
$$
 \boxed{\quad\lambda_1\le\lambda_{N-1}+2\sqrt{\lambda_N\lambda_{N-2}}.\quad} \tag{1}
$$

In particular APPT implies 1 in all dimensions. Condition (1) is the familiar qubit–qudit spectral inequality, see [Johnston](https://arxiv.org/abs/1309.2006). Its necessity for APPT also follows by pairing with the partial transpose of a rank-two pure projector. With Schmidt coefficients $x\ge y\ge0$, the least pairing over orientations is
$\lambda_N x^2+\lambda_{N-2}y^2-(\lambda_1-\lambda_{N-1})xy$. Minimizing in the ratio $y/x$ gives (1).

One consequence applies to witnesses of arbitrary inertia. If a Hermitian $W$ is nonnegative on the entire zero set of **one** nonzero $Q\in\mathcal Q$, then $\mathrm{Tr}(WY)\ge0$ for every $Y$ satisfying (1). This remains true for sums of such witnesses with different quadrics.

## 1. A lower bound on the sum of singular values

Use $\|\cdot\|_1$ for trace norm and $\|\cdot\|$ for operator norm.

**Lemma 2.** Every $Q\in\mathcal Q$ satisfies
$$
                 \|Q\|_1\ge 4\|Q\| . \tag{2}
$$

Take a unit vector $z$ with $z^T Qz=\|Q\|$, using the Takagi factorization. Choose local coordinates so $z=\sum_i x_i|ii\rangle$, with nonnegative $x_i$ and $\sum_i x_i^2=1$. The corresponding unitary congruence preserves the singular values. In the matched diagonal coordinates let $C_{ij}=Q_{ii,jj}$. The product identities give
$$
 C_{ii}=0,\qquad Q_{ij,ji}=-C_{ij},\qquad Q_{ij,ij}=0.
$$
The diagonal compression has $\|C\|_1\ge2\|Q\|$ by pairing with the unitary reflection $2xx^*-I$. Also
$$
 \|Q\|=\left|2\sum_{i<j} x_i x_j C_{ij}\right|
 \le \sum_{i<j}|C_{ij}|.
$$
Pinch onto the diagonal coordinates, the separate planes $\{|ij\rangle,|ji\rangle\}$, and the unused space. Pinching contracts the trace norm by averaging unitary sign changes. The planes contribute $2\sum_{i<j}|C_{ij}|$, proving (2).

## 2. A weighted singular-value inequality

**Lemma 3.** Let $A,B$ be positive definite matrices of order $d$ with eigenvalues in **increasing** order $a_i,b_i$. Suppose $\|C\|\le1$ and $\|C\|_1\ge k$ for an integer $1\le k\le d$. Then
$$
                  \|ACB\|_1\ge \sum_{i=1}^k a_i b_{k+1-i}. \tag{3}
$$
The bound is attained by pairing the first $k$ directions in reverse order with a partial isometry.

**Proof.** Minimize over matrices $C$ with the specified singular values of the original $C$. Write $M=ACB$. At the minimum,
$$
       [A,|M^*|]=[B,|M|]=0. \tag{4}
$$
Here is the derivative argument, including singular $M$. For a variation $M(t)=(I+tD+O(t^2))M$, the derivative of $\|M(t)\|_1$ is $\mathrm{Re}\,\mathrm{Tr}(D|M^*|)$. Indeed, differentiate the trace of the square root of $M(t)^*M(t)$ on the fixed support of $M^*M$. Equivalently the derivative there is half the trace of the derivative of the Gram matrix times its inverse square root. Right variations have the corresponding formula with $|M|$.

Vary $C$ by left multiplication with $\exp(tK)$, $K^*=-K$. The left derivative has $D=AKA^{-1}$. Its vanishing for all $K$ says $A^{-1}|M^*|A$ is Hermitian, giving the first commutation. Vary on the right to obtain the second.

For every distinct positive singular value $s$ of $M$, the matching left and right spaces reduce $A$ and $B$ respectively. On this pair of spaces $M=sU$ with $U$ unitary between them. Thus $C$ there is $sA_s^{-1}U B_s^{-1}$ and $C$ has zero block between the null spaces.

Choose eigenbases for $A,B$ adapted to these blocks. Let $V$ be the polar partial isometry of $C$, zero on its kernel. It has the same block structure. Assign mass
$$
                  m_{ij}=|C_{ij}|\,|V_{ij}|
$$
to each pair of coordinates. The row and column sums are at most one by Cauchy–Schwarz and contractivity. The total is at least $\mathrm{Tr}(V^*C)=\|C\|_1\ge k$. Inside a block of size $h$ the cost satisfies
$$
 \sum_{\text{block}} a_i b_j m_{ij}
 =s\sum_{\text{block}} |U_{ij}|\,|V_{ij}|\le sh .
$$
Thus total cost is at most $\|M\|_1$.

Trim the mass to exactly $k$, then move it into the first $k$ rows by filling their unused capacity from later rows, preserving columns. Do the same for columns. Cost cannot increase. The resulting $k\times k$ array is doubly stochastic. Its cost is at least the reverse pairing by the doubly stochastic matrix theorem and rearrangement. This proves (3). $\square$

## 3. A single quadratic equation

For any factorization $Y=SS^*$ with $S$ square, put $M=S^T Q S$. Decomposability on $Q$ is equivalent to
$$
                     2\|M\|\le\|M\|_1. \tag{5}
$$
For completeness, diagonalize $M$ by unitary congruence and denote its singular values by $\sigma_i$, in decreasing order. A decomposition of $Y$ is a choice of columns of $S R$ with $RR^*=I$ after possible zero padding. This follows from the singular value decomposition of $S$ and extension of orthonormal rows. Work in the diagonalizing coordinates. If every column satisfies $\sum_i\sigma_i R_{ij}^2=0$, take the absolute value of the first term, bound by the others and sum in $j$ to obtain (5).

Conversely, under (5) the lengths $\sigma_i$ form a closed planar polygon, allowing a degenerate polygon. Indeed the attainable lengths of the sum of segments with prescribed lengths fill the interval from the larger of zero and the excess of the longest over the rest, to the total length, by induction. Take unit phases $\eta_i$ such that $\sum_i\sigma_i\eta_i^2=0$. Use the rows of a real orthogonal sign matrix of order a power of two at least $N$, keeping just $N$ rows and multiplying row $i$ by $\eta_i$. Such matrices are tensor powers of the normalized two-by-two Hadamard matrix. This gives the required $R$.

## 4. Optimizing the orientation

We prove a statement for **any** complex symmetric $Q$ satisfying (2). If (1) holds, then (5) holds for every $S$ with the prescribed squared singular values. It suffices to treat strictly positive $\lambda_i$, since adding $\epsilon$ to every entry preserves (1) and the singular values vary continuously.

Assume a violation and fix a minimizer of $\|M\|_1-2\|M\|$ on the compact orbit of such $S$. The minimum is negative, so the top singular value is simple. By right multiplication of $S$ with a unitary, take
$$
 M=\mathrm{diag}(\sigma_1,\ldots,\sigma_N),\qquad
 D=\mathrm{diag}(-\sigma_1,\sigma_2,\ldots,\sigma_N).
$$
Vary $S$ by left multiplication with $\exp(tK)$, $K^*=-K$. Then $M$ varies by congruence with $I+tL+O(t^2)$, $L=S^{-1}KS$. The objective has derivative $2\,\mathrm{Re}\,\mathrm{Tr}(DL)$. For the trace norm use the two one-sided multiplication formulas in Lemma 3, splitting the simultaneous change into its two contributions. Equivalently, in these diagonal coordinates the fixed-rank derivative sums the real parts of the diagonal variations on the positive singular entries. To justify this at a singular matrix, write the varying matrix in range and kernel coordinates. The two off-diagonal blocks of order $t$ can be removed to order $t^2$ by left and right unitaries equal to $I+O(t)$, since the range block is invertible. The kernel-to-kernel block is already $O(t^2)$, so it does not affect the derivative. For the simple top term use its first diagonal entry.

Stationarity says $S D S^{-1}$ is Hermitian, hence $S^*S$ commutes with $D$. In particular the first column of $S$ is orthogonal to all others. With $S=U(S^*S)^{1/2}$, write
$$
 (S^*S)^{1/2}=\sqrt{\gamma}\oplus B,\qquad
 U^T Q U=c\oplus C,\qquad
 \sigma_1=\gamma c,\qquad
 \mathrm{diag}(\sigma_2,\ldots,\sigma_N)=B^T C B .
$$
Here $\gamma$ is one of the eigenvalues of $Y$, $c>0$, and $\|Q\|=\max(c,\|C\|)$. By (2),
$$
             \|C\|_1\ge4\|Q\|-c\ge3\|Q\|.
$$
Apply Lemma 3 to $B^T,B$ and $C/\|Q\|$, with $k=3$. The three smallest squared eigenvalues of $B$ are at least the three smallest eigenvalues of $Y$ in the corresponding order. Hence
$$
 \sum_{i>1}\sigma_i
 \ge \|Q\|\big(\lambda_{N-1}+2\sqrt{\lambda_N\lambda_{N-2}}\big)
 \ge \|Q\|\lambda_1\ge \gamma c=\sigma_1 .
$$
This contradiction proves the implication from 3 to 1 in Theorem 1.

For the converse, scale the fixed minor to have four nonzero singular values equal to one. By unitary congruence take it to
$1\oplus1\oplus\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\oplus 0$. Assign the squared column lengths $\lambda_1,\lambda_{N-1},\lambda_N,\lambda_{N-2}$ to those four coordinates and the remaining entries to the null block. If (1) fails, the first singular value of $M$ exceeds the sum of the remaining ones. This violates (5), completing the proof. $\square$

## 5. Why a shared decomposition matters

On $3\times3$ the spectrum $(3,3,1,1,1,1,1,1,1)$ satisfies (1). It is not APPT. Put the two high entries on two negative modes of a pure partial transpose with Schmidt coefficients $(1/\sqrt2,1/2,1/2)$. The pairing is $1-\sqrt2<0$. Therefore some orientation admits separate decompositions for **every** linear combination of the minors and admits no common product decomposition. The same example works with extra unit entries on all larger systems with both local dimensions at least three.

Theorem 1 rules out a single quadratic obstruction, including a linear combination chosen after observing the orientation. A proof of APPT implying AS would have to address compatibility among the equations. See also the [simultaneous result for row partitions](compatible-minors.md) and the [inertia and support reduction](bilinear-inertia.md).
