# The sharp eventual primitive rank of a cubic lattice

Let \(I_N\) be \(\mathbb Z^N\) with its usual dot product. A Gram matrix in this note is symmetric and integral, including its off-diagonal entries. An embedding is **primitive** if its image is saturated, equivalently the quotient of free abelian groups has no torsion. Here the metric of the target is prescribed and is not allowed to depend on the source.

## 1. Result

For each \(d\ge 1\), put
\[
    n_0(d)=d+4\lceil d/4\rceil,\qquad
    n_*(d)=n_0(d)+\mathbf 1_{\{d=4\}}.
\]
For a positive definite integral symmetric \(d\times d\) matrix \(G\), write
\(m(G)=\min_{0\ne x\in\mathbb Z^d}x^TGx\). The following properties of \(N\) are equivalent:

1. \(N\ge n_*(d)\).
2. There is a constant \(C_N\) such that every such \(G\) with \(m(G)\ge C_N\) is the Gram matrix of a primitive sublattice of \(I_N\).
3. For every such \(G\), all sufficiently large **integers** \(a\) have a primitive Gram representation \(aG=X^TX\) with \(X\in\mathbb Z^{N\times d}\).

In (3) it suffices to take \(a m(G)\ge C_N\), uniformly in \(G\). On the other hand, for \(N<n_0(d)\) the *single* matrix \(G=I_d\) fails for every sufficiently large dyadic power \(a=2^j\). In the exceptional case \(d=4,N=8\), one matrix \(G=A\perp 2A\), where \(A=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)\), fails for every odd \(a\). For \(d=1,\ldots,12\), the thresholds are \(5,6,7,9,13,14,15,16,21,22,23,24\).

At \(d=4,N=8\) there is also an exact eventual criterion for individual Gram matrices of minimum at least \(C_8\): they embed primitively if and only if some primitive source vector has **odd norm or norm divisible by eight**. In particular, every rank-four \(G\) has a primitive representation of \(aG\) in \(I_8\) for every sufficiently large even \(a\). The threshold nine is forced by requiring all large integer dilations, not merely the even ones.

This is a fixed-standard-metric specialization of the local theory of [Oh–Yoon](https://doi.org/10.1007/s11139-026-01449-8) and the effective local-to-global theorem of [Einsiedler–Lindenstrauss–Mohammadi–Wieser](https://arxiv.org/abs/2503.21068). In particular, Oh–Yoon Corollary 2.4 gives the deep-scale local Witt-index criterion and their Theorems 6.6 and 6.9 give the rank-four exception and the local universality of the odd split type in larger ranks. We give explicit cubic calculations and the rank-four congruence criterion. The positive definite obstruction below is the type in Oh–Yoon Theorem 6.6, case (A) with \(t=0\); we give a finite-field proof for the cubic target and all odd dilations. The global local-to-global theorem is an external input, not proved here.

## 2. Witt threshold and the deep-scale obstruction

Over \(\mathbb Q_2\), \(I_4\) is anisotropic. For an isotropic vector, first clear denominators and divide by the largest common power of \(2\). The number of odd entries of the resulting primitive vector would have to be four by reduction modulo \(4\), giving square sum \(4\bmod 8\), a contradiction.

The form \(I_8\) is split. Indeed \(-7\) is a square in \(\mathbb Z_2^\times\), since it is \(1\bmod 8\), and the quaternion \(u=(1,1,2,\sqrt{-7})\) has norm \(-1\). Left multiplication by \(u\) has a \(4\times4\) integral matrix \(M\) with \(M^TM=-I_4\), by the multiplicativity of the quaternion norm. Its graph in \(I_8\) is totally isotropic of dimension four, and is saturated over \(\mathbb Z_2\).

For \(N=8b+r\), \(0\le r<8\), the Witt index of \(I_N\) over \(\mathbb Q_2\) is therefore
\[
 w_2(N)=4b+\max(0,r-4).
\]
For \(r\le 4\), the remaining \(I_r\) is anisotropic. For \(r>4\), its Witt class is that of \(-I_{8-r}\) by the splitting of \(I_8\), and the latter is anisotropic. The first \(N\) with \(w_2(N)\ge d\) is \(n_0(d)\).

If infinitely many \(2^j I_d\) embedded primitively in \(I_N\), the integral embedding matrices would have a convergent subsequence in \(\mathbb Z_2^{N\times d}\). At each stage the reduction of the matrix modulo \(2\) has full column rank, and the same holds in the limit. Its columns would give a totally isotropic \(d\)-plane, since the limiting Gram matrix is zero. This proves eventual failure at these dilations whenever \(N<n_0(d)\).

## 3. Primitive realization over the local rings

Here \(H\) denotes the lattice with Gram matrix \(\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\).

**Odd primes.** At \(N=n_*(d)>2d\), the reduction of \(I_N\) modulo an odd prime \(p\) has Witt index at least \(d\): a nondegenerate finite-field form has anisotropic dimension at most two, and \(N=2d+1\) is odd. At \(N=2d\), we have \(d\equiv 0\bmod 4\) and \(d\ge8\); the determinant of \(I_N\) is \(1=(-1)^d\), so its reduction modulo \(p\) is split. The usual lifting of hyperbolic pairs in a unimodular lattice over \(\mathbb Z_p\), by Hensel lifting an isotropic vector with a unit gradient coordinate and then splitting off its pair, gives a summand \(H^d\). Any integral symmetric \(G\) is realized there by columns with first coordinates \(I_d\) and second coordinates \(G/2\). The first coordinates certify primitivity.

**The prime \(2\), beyond dimension \(2d\).** Take a totally isotropic \(\mathbb Q_2\)-space of dimension \(d\), and intersect with \(\mathbb Z_2^N\) to obtain a saturated sublattice \(U\) on a basis \(e_1,\ldots,e_d\). Choose \(f_i\) with \(\langle e_j,f_i\rangle=\delta_{ji}\), using the unimodularity of \(I_N\) and the saturatedness of \(U\). The mod-\(2\) characteristic vector \(w=(1,\ldots,1)\) represents norm parity by the dot product. For the minimal host ranks \(N=n_*(d)>2d\), either \(N\) is odd or \(N\equiv6\bmod 8\). In the first case \(w\notin\bar U\) since its self-pairing is 1. In the second, a lift of \(w\) in \(U\) would have all entries odd, and its norm would be \(6\bmod8\), impossible. Thus \(\bar U^\perp\) contains a vector pairing nontrivially with \(w\). Lift this vector and subtract even multiples of \(f_i\) to get a vector \(t\in U^\perp\) of odd norm. By adding \(t\) where necessary, make the norms of all \(f_i\) even. A further modification of the \(f_i\) by combinations of the \(e_j\) cancels their entire Gram matrix: it adds \(M+M^T\), which can be prescribed to be any integral symmetric matrix with even diagonal. The resulting \(H^d\) is unimodular and splits. Project \(t\) to its orthogonal complement; the projection still has odd norm because \(H^d\) is even. Its span gives an orthogonal rank-one summand \(\langle u\rangle\) with \(u\) odd.

Now \(H^d\perp\langle u\rangle\) realizes every \(G\). If \(z_i\equiv G_{ii}\bmod2\), the symmetric matrix \(G-u zz^T\) has even diagonal, so is \(M+M^T\). The embedding columns have coordinates \(I_d,M,z^T\); again their first coordinates certify primitivity.

**The prime \(2\), dimension \(2d\).** Now \(\bar U=\bar U^\perp\) and \(w\in\bar U\), since \(\bar U\) is totally isotropic under the dot product. Choose \(e_d\bmod2=w\). For the dual partners \(f_i\) as above, norm parity is \(0\) for \(i<d\) and \(1\) for \(i=d\), by the characteristic property. The modifications by \(e_i\) give \(H^{d-1}\) and an orthogonal odd plane with Gram \(\left(\begin{smallmatrix}0&1\\1&u\end{smallmatrix}\right)\), \(u\) odd. Shift the second vector by \((1-u)/2\) times the first to make its norm one; subtract the first vector from that new second vector to get its orthogonal partner of norm \(-1\). Thus the integral type is \(H^{d-1}\perp\langle1,-1\rangle\).

Oh–Yoon Theorem 6.9 gives primitive universality of this type for \(d\ge5\). For clarity there is also a direct argument for the needed fact. The odd plane realizes every odd norm \(m\) primitively, by \(((m+1)/2,(m-1)/2)\), and every \(m=8c\) by \((1+2c,1-2c)\). If \(G\) has any odd norm, choose a primitive vector with such a norm. Otherwise put \(q(x)=x^TGx/2\), an integral quadratic polynomial, and seek a primitive vector with \(q(x)=0\bmod4\). Write \(\bar q\) for its reduction modulo \(2\), with alternating polar form \(B\).

* If \(B\) has rank at least four, take two orthogonal nondegenerate planes. Each contains a vector with \(\bar q=1\); their sum has \(\bar q=0\) and nonzero polar functional.
* If \(B\) has rank two, the same type of vector exists unless the nondegenerate plane is anisotropic and \(\bar q\) vanishes on the radical. In fact if \(\bar q\) is nonzero on the radical, a radical vector of value \(1\) changes the value of a nonradical vector without changing its polar functional.
* For a vector with \(\bar q=0\) and nonzero polar functional, lifting \(x\) and adding \(2y\) changes \(q(x)\bmod4\) by \(2B(\bar x,\bar y)\). Hence a suitable lift has \(q=0\bmod4\).
* In the remaining rank-two case restrict to a lifted basis of the radical, of dimension at least three. In rank zero restrict to a lifted basis of \(\ker\bar q\), of dimension at least \(d-1\). On that basis polynomial all coefficients of \(q\) are even, so divide by two and reduce modulo two. Every quadratic form in at least three binary variables has a nonzero zero: if the unit vectors and their pairwise sums all have value one, the sum of three unit vectors has value zero. Its lift is primitive and gives \(q=0\bmod4\).

Complete the vector found to a basis, as its last member. Place the last column's odd-plane component at a primitive vector of its prescribed norm. Put the identity in the \(e\)-coordinates of the first \(d-1\) columns and zero in those of the last column. Give the first \(d-1\) columns odd-plane components with the right norm parities, which the odd plane permits. Their \(f\)-coordinates then fit every remaining entry of their \((d-1)\times(d-1)\) Gram block via \(M+M^T\). Finally choose the last column's \(f\)-coordinates to fit its cross terms with the first \(d-1\) columns, without changing its own norm. The identity block and the primitive last odd-plane component make the whole embedding primitive.

The local real realization is automatic for a positive definite source of rank at most \(N\).

## 4. Exact rank-four criterion in the cubic rank eight

The cubic \(I_8\) over \(\mathbb Z_2\) is \(H^3\perp\langle1,-1\rangle\) by the same characteristic-vector calculation as in Section 3. Therefore the odd-norm or norm-divisible-by-eight condition is sufficient for any rank-four \(G\) by the last-column construction there (which only needs a primitive last vector of such a norm, not \(d\ge5\)).

To see necessity, suppose that the condition fails. The lattice is even. For \(q(x)=x^TGx/2\), there is no primitive \(x\) with \(q(x)=0\bmod4\). Apply the binary-polar analysis of Section 3: rank at least four gives a nonradical zero lifting to \(q=0\bmod4\); rank zero gives one using the lifted kernel of dimension at least three. In rank two, a nondegenerate split plane or a radical with nonzero \(\bar q\) again gives a nonradical zero. Thus only rank two remains, with \(\bar q\) the anisotropic binary plane plus a two-dimensional totally singular radical.

Suppose a primitive embedding in \(\mathbb Z_2^8\) nonetheless exists. Its reduction \(U_0\) has dimension four and lies in the even-weight hyperplane \(E\subset\mathbb F_2^8\). On \(E\) the quadratic form \(q_E(x)=\operatorname{wt}(x)/2\bmod2\) has polar form the dot product, and its value equals the norm divided by two modulo two for every integral lift. The polar radical is \(\langle w\rangle\), where \(w=(1,\ldots,1)\), and \(q_E(w)=0\). The quotient \(E/\langle w\rangle\) is a split nondegenerate six-dimensional quadratic space. For example, the binary span of
\[
 11111111,\quad 11110000,\quad 11001100,\quad 10101010
\]
has dimension four and weights divisible by four, so supplies a totally singular three-plane in the quotient.

If \(w\notin U_0\), its projection \(U'_0\) to the split quotient is an isometric copy of \(U_0\). Its two-dimensional radical \(R\) lies in \(U'_0\) and is totally singular. Dimension gives \(U'_0=R^\perp\), but \(R^\perp/R\) is a split binary plane by hyperbolic splitting along \(R\). This contradicts the anisotropic quotient of \(U_0\). Therefore \(w\in U_0\). A primitive source vector mapping to that residue has all eight ambient coordinates odd, hence norm \(0\bmod8\), a contradiction. All the primitive-vector conditions are tests on the source vector modulo \(4\): changing a representative by \(4y\) does not change its norm modulo eight. Thus the local criterion is also the stated test on primitive integer vectors. If a chosen residue lift is not yet primitive over \(\mathbb Z\), its common coordinate divisor is odd and dividing by it preserves both norm conditions.

For the obstruction \(G=A\perp2A\), the norm divided by two is
\[
    f(x_1,x_2)+2f(x_3,x_4),\qquad f(s,t)=s^2+st+t^2.
\]
If the first pair is nonzero modulo \(2\), this is odd. Otherwise it is \(2\bmod4\) for a primitive vector, since then the second pair is nonzero modulo \(2\). Thus no odd dilation has a primitive vector of norm divisible by eight, and every such dilation fails locally.

In contrast, for **every** rank-four \(G\), the reduction of its norm modulo \(2\) is linear and its kernel has dimension at least three. Take lifts of a binary basis of this kernel. On their span, the norm polynomial has all coefficients even. Divide it by two, reduce modulo two, and use a nonzero zero of that quadratic form as in Section 3. Its lift is primitive over \(\mathbb Z_2\) and has norm divisible by four in \(G\), hence by eight at every even dilation.

## 5. Global conclusion and the canonical trace specialization

[Einsiedler–Lindenstrauss–Mohammadi–Wieser, Theorem 1.3](https://arxiv.org/pdf/2503.21068) proves primitive local-to-global representation of positive definite lattices in codimension at least three when the source minimum surpasses a threshold depending only on the host dimension and discriminant. For the cubic host the discriminant is fixed, and every \(n_*(d)\) here has codimension at least four. Section 3 supplies all the local representations at \(N=n_*(d)\), proving (2), and (2) implies (3). The obstructions of Sections 2 and 4 show that (3) implies (1). Larger dimensions follow by appending zero coordinates, preserving primitivity. For the additional \(d=4,N=8\) criterion, the odd primes and the real place are again automatic by Section 3, so the same theorem applies as soon as \(m(G)\ge C_8\); Section 4 gives the exact remaining condition and the assertion at all sufficiently large even dilations.

For a dyadic cyclotomic field \(K=\mathbb Q(\zeta_{2D})\) of degree \(D=2^k\), the integral powers \(1,\zeta,\ldots,\zeta^{D-1}\) are orthonormal for the **normalized** canonical trace pair \(\operatorname{Tr}_{K/\mathbb Q}(x\bar y)/D\): the trace of a nontrivial power \(\zeta^j\), \(0<|j|<D\), vanishes by summing over the odd powers of \(\zeta\). Accordingly, among the fixed canonical hosts \(\mathcal O_K^r\), the least **module rank of the host** for primitive isometric representation of all sufficiently dilated classical integral \(\mathbb Z\)-lattices of rank \(d\) is
\[
                    \left\lceil \frac{n_*(d)}{D}\right\rceil.
\]
Primitivity and the map in this conclusion are over \(\mathbb Z\), not \(\mathcal O_K\). No universal assertion about undilated lattices, variable host metrics, \(\mathcal O_K\)-linear isometries, or algorithmic complexity is made. In particular this is an embedding result, not a statement about a learning or cryptographic problem.

The companion standard-library checker verifies the finite rank arithmetic, quaternion identities at finite dyadic levels, the rank-four finite-field and modulo-eight obstructions, and Gram graph constructions. It does not replace the local-to-global theorem.
