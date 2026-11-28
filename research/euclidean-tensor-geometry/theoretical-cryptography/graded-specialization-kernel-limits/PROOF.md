# Graded limits of polynomially specialized integer kernels

## 1. Specialization and the geometric limit

Let \(A(T)\) be a fixed matrix in \(\mathbb Q[T]^{m\times n}\); \(T\) is an indeterminate. As the positive integer parameter \(t\) tends to infinity, write \(V_t=\ker_{\mathbb R}A(t)\) and \(L_t=V_t\cap\mathbb Z^n\). Fix a norm on \(\mathbb R^n\) once and for all. The \(\ell\)-th successive minimum of a full lattice in its real span is the least norm radius containing \(\ell\) real-linearly independent lattice vectors. Its covering radius is the supremum, over its real span, of the distance to the lattice. When the generic kernel rank \(r\) is zero, \(V_t=L_t=0\) for all sufficiently large \(t\); we take radius zero in that case. Otherwise \(r>0\).

The polynomial module \(M=\ker_{\mathbb Q[T]}A(T)\) is a direct summand of \(\mathbb Q[T]^n\); the image is a free submodule over the PID and a basis of the image can be lifted. Choose a basis \(C_1(T),\ldots,C_r(T)\) of \(M\) with independent leading coefficient columns \(b_1,\ldots,b_r\in\mathbb Q^n\). For clarity, such a basis is obtained by elementary column operations: if the leading columns are dependent, take one column of maximal degree among the columns occurring with nonzero weights in a relation, subtract its leading term by a polynomial combination of the others, and retain coefficient 1 at the chosen column. This is a unimodular column change that lowers the sum of the degrees and cannot create a zero column. Repeating terminates. Put \(\delta_j=\deg C_j\), \(C=(C_j)\), and \(B_\infty=(b_j)\). For \(H\ge0\) the dimensions determine the degree multiset by
\[
 d(H):=\dim_{\mathbb Q}\{c\in M:\deg c\le H\}
       =\sum_{j=1}^r(H-\delta_j+1)_+,\qquad (u)_+=\max(0,u).           \tag{1}
\]
Indeed the leading terms in a nonzero polynomial combination with maximum attained degree cannot cancel. These are the usual column-reduced, or Forney, degrees. Set \(d(-1)=d(-2)=0\).

Extend \(C\) to \(U\in\operatorname{GL}_n(\mathbb Q[T])\) using the direct summand. Choose any positive integer \(q\) such that both \(qU\) and \(qU^{-1}\) have integer polynomial entries, and put \(P=q^2\). For a residue \(a\bmod P\), define
\[
 \Gamma_a=\left\{\frac{z}{q}:\ z\in\mathbb Z^r,\ (qC(a))z\equiv 0\pmod {q^2}\right\}
       \subset \mathbb R^r.                                            \tag{2}
\]
Thus \(q\mathbb Z^r\subseteq\Gamma_a\subseteq q^{-1}\mathbb Z^r\). For a degree \(h\) appearing among the \(\delta_j\), let \(E_h\) be its coordinate subspace, and \(E_{<h}\), \(E_{\le h}\) the indicated sums of coordinate subspaces. Let \(\pi_h:E_{\le h}\to E_h\) be the coordinate projection. Define
\[
 \Gamma_{a,h}=\pi_h(\Gamma_a\cap E_{\le h}),\qquad
 N_h(z)=\inf_{y\in E_{<h}}\ \|B_\infty(y+z)\|,\quad z\in E_h.           \tag{3}
\]
It is a full lattice in its fixed normed space: \(\Gamma_{a,h}\) is between \(q\mathbb Z^{\dim E_h}\) and \(q^{-1}\mathbb Z^{\dim E_h}\), and \(B_\infty\) is injective. Write \(\lambda_i(\Gamma_{a,h},N_h)\) and \(\rho(\Gamma_{a,h},N_h)\) for its successive minima and covering radius.

**Graded specialization theorem.** For all sufficiently large \(t\equiv a\pmod P\), the exact coordinate lattice of \(L_t\) in the columns \(C(t)\) is \(\Gamma_a\). If \(r_{<h}=\dim E_{<h}\), then
\[
 \frac{\lambda_{r_{<h}+i}(L_t)}{t^h}
     =\lambda_i(\Gamma_{a,h},N_h)+O_A(t^{-1}),
           \qquad 1\le i\le\dim E_h.                                   \tag{4}
\]
For \(h_*=\max_j\delta_j\), the covering radius satisfies
\[
 \frac{\rho(L_t)}{t^{h_*}}
     =\rho(\Gamma_{a,h_*},N_{h_*})+O_A(t^{-1}).                          \tag{5}
\]
In the error constants the norm and the chosen splitting are fixed; one constant works over the finitely many residues. In the coefficient sup norm all the limit constants in (4)–(5) are positive rational numbers. The exponents do not depend on the residue; the leading constants can.

## 2. Proof of the graded specialization theorem

The rank of \(A(t)\) equals its generic rank except at finitely many \(t\): a nonzero minor witnessing that rank has only finitely many roots. Since \(U(t)\) remains invertible, \(C(t)\) spans the real kernel at these parameters. If an integer vector \(x\) lies in this kernel, applying \(qU^{-1}(t)\) gives integer coordinates, so \(x=C(t)z/q\) for an integer \(z\). Conversely this vector is integral exactly under the congruence of (2) with \(a=t\). The congruence is unchanged on a residue \(t\bmod q^2\) because \(qC\in\mathbb Z[T]^{n\times r}\). This proves the exact coordinate statement, not merely a bounded-index inclusion.

Put \(D_t=\operatorname{diag}(t^{\delta_j})\) and \(B_t=C(t)D_t^{-1}\). With any fixed coordinate maximum norm, the matrices satisfy \(B_t=B_\infty+O(t^{-1})\). Because \(B_\infty\) is injective, the norms \(N_t(v)=\|B_t v\|\) satisfy
\[
  (1-K/t)N_\infty(v)\le N_t(v)\le(1+K/t)N_\infty(v),\qquad
  N_\infty(v)=\|B_\infty v\|,                                         \tag{6}
\]
uniformly for all real \(v\), for sufficiently large \(t\). To see this, bound \(\|(B_t-B_\infty)v\|\) by a constant times \(t^{-1}\|v\|_\infty\), itself bounded by a constant times \(t^{-1}N_\infty(v)\). At scale \(t^h\) the lattice in this norm is precisely \(\operatorname{diag}(t^{\delta_j-h})\Gamma_a\). Thus the estimate already incorporates the possibly unbounded **unscaled** coefficients of a lift; (6) acts only after scaling the coordinate vector.

A bounded vector in this normalized lattice has all coordinates of degree \(>h\) zero, eventually: a nonzero unscaled coordinate has absolute value at least \(1/q\) and each factor \(t^{\delta_j-h}\) at such a degree is at least \(t\). The coordinates of degree \(h\) are then a member of \(\Gamma_{a,h}\). For any fixed admissible degree-\(h\) vector \(z\), choose a lattice lift with higher coordinates zero. Its lower coordinates can be adjusted by \(\Gamma_a\cap E_{<h}\), without changing \(z\). The normalized adjustments contain the rectangular lattice \(\operatorname{diag}(t^{\delta_j-h})q\mathbb Z^{r_{<h}}\), with maximum mesh \(O(1/t)\). Therefore they approximate any real lower-layer vector within \(O(1/t)\) in normalized maximum norm. This remains true at arbitrary target location in those coordinates. In particular they approximate a minimizing real lift for \(N_h(z)\), which exists by continuity and coercivity on the fixed finite-dimensional space. This gives a normalized lattice vector of norm \(N_h(z)+O(1/t)\) for each fixed \(z\), by (6). No high coordinate is altered.

For (4), choose \(i\) independent vectors attaining the \(i\)-th minimum of the fixed quotient lattice; such vectors exist because norm balls contain finitely many lattice points. Lift them as above, and include a basis of independent lower-layer vectors of normalized norm \(O(1/t)\), using for instance the appropriate axes of \(q\mathbb Z^r\). They are independent: the upper \(i\) remain independent after projection, while the lower vectors span the projection kernel. This proves the upper side. Conversely any \(r_{<h}+i\) independent short vectors of bounded normalized norm have no higher coordinates for large \(t\), and their projections have span dimension at least \(i\). Their norm by (6) bounds their projected \(N_h\)-norm below by factor \(1-O(1/t)\). This proves the lower side.

At scale \(t^{h_*}\) there is no higher subspace. Quotient projection gives the covering-radius lower bound, by (6) and by taking a target of worst quotient distance. For the upper bound take any real target, choose a closest lattice vector in the quotient, then choose its lift; approximate the optimal lower-coordinate offset of the target difference using the lower lattice of mesh \(O(1/t)\). The normalized norm is bounded above by the quotient distance plus \(O(1/t)\), before the relative change of (6). The error is uniform in the original target, because the lower mesh bound is uniform and the quotient distances are bounded by one fixed covering radius. This proves (5), even over targets whose unscaled lower coefficients are arbitrarily large.

For the rationality assertion, the unit ball of \(N_h\) in the sup norm is the projection of a rational polytope: in \(E_{\le h}\) impose the rational inequalities \(\pm B_\infty v\le\mathbf1\), then project to \(E_h\). This full-dimensional compact polytope defines a rational polyhedral norm, and \(\Gamma_{a,h}\) is rational. The successive minima are rational by discreteness and rationality of the norm on rational vectors. For the covering radius take a rational fundamental parallelepiped; only finitely many lattice vectors can be nearest there (use the distance to zero as a uniform upper bound). The pointwise distance to the lattice is the minimum of finitely many rational piecewise-linear distance functions on that parallelepiped. A rational polyhedral subdivision, obtained by comparing their finitely many defining affine forms, makes the distance affine on every cell. Its maximum is thus attained with a rational value. This is an existence and finite-computability claim, not a polynomial-time bound for every radius or simultaneous enumeration of all residues.

Two examples separate the effects in the theorem. For \(A(T)=(2,T)\), take \(C(T)=(-T/2,1)^\top\). At even \(t\), \(\Gamma=\mathbb Z\); at odd \(t\), \(\Gamma=2\mathbb Z\). The quotient norm is \(|z|/2\), so \(\rho(L_t)/t\) tends to \(1/4\) along even parameters and \(1/2\) along odd ones. For \(A(T)=(1,-1,-T)\), take columns \((1,1,0)^\top,(T,0,1)^\top\) of degrees 0 and 1. The quotient by the lower leading column has norm \(\inf_u\max(|u+z|,|u|)=|z|/2\), not the norm \(|z|\) of the bare higher leading column. Thus \(\lambda_2(L_t)/t\to1/2\) and \(\rho(L_t)/t\to1/4\), with no congruence choice needed in this second example.

## 3. Taylor packets at several polynomially separated starts

Fix \(e\ge1\), \(s\ge2\), and distinct polynomials \(u_1(T),\dots,u_s(T)\in\mathbb Q[T]\). Denote by \(E(T)\) the matrix of
\[
   (v_1,\dots,v_s)\mapsto
       \sum_{\ell=1}^s \exp(u_\ell(T)\tau)v_\ell
       \pmod{\tau^e},
       \qquad v_\ell\in \mathbb Q[T][\tau]/(\tau^e).                   \tag{7}
\]
All exponential series truncate. Let \(\delta_1,\ldots,\delta_{e(s-1)}\) be its kernel degrees. This is an instance of the geometric limit theorem, and the index profile is exactly and finitely computable by (1) with rational linear equations: for input coefficient vectors of degree at most \(H\), impose each coefficient of \(E(T)v(T)=0\). Using any one block as an invertible polynomial multiplier gives an explicit kernel basis, by choosing all other packet coordinates freely and solving that block. Its degrees are at most \((e-1)\max_{i\ne j}\deg(u_i-u_j)\). The elementary reduction in §1 cannot increase the maximum, so only \(H\) up to this bound is needed. This computes the degree multiset in bit time polynomial in \(e,s\) and the **dense** rational coefficient encoding of the start polynomials: every matrix degree is at most a fixed polynomial in those bounds, powers up to \(e-1\) and factorials have polynomial bit size, and the coefficient equations are solved by exact rational linear algebra. This computational comment concerns the degree multiset, not uniform norm constants in varying dimension.

**Total-index formula.** Regardless of differing growth rates and cancellations among the starts,
\[
 \sum_k\delta_k
    =\max_{\substack{m_i\ge0\\\sum_i m_i=e}}
           \sum_{i<j}m_i m_j\,\deg(u_i-u_j).                          \tag{8}
\]
For proof, take a polynomial matrix \(U=[C,D]\) as above with \(E(T)U(T)=[0,I_e]\). It exists because the multiplier in any one block of (7) has polynomial inverse \(\exp(-u_i(T)\tau)\). The complementary minors identity for the inverse matrix says the maximal minors of \(C\) are, up to signs and the nonzero constant \(\det U\), the complementary full-row minors of \(E\). Equivalently this follows from the exterior product of the kernel basis and the \(e\) chosen preimages of the standard basis under \(E\). The largest degree of a maximal minor of \(C\) is \(\sum_k\delta_k\), because its leading columns are independent. It remains to identify the largest degree of a full row minor of \(E\).

A selected column of (7) at site \(i\), with \(\tau\)-degree \(k\), has row \(\ell\) equal to \(u_i^{\ell-k}/(\ell-k)!\) for \(\ell\ge k\) and zero otherwise. It is the \(k\)-th derivative of the divided monomial column \((Z^\ell/\ell!)_{0\le\ell<e}\), at \(Z=u_i\). Before assigning the site values, the determinant of the separate-variable monomial columns is a nonzero constant times the Vandermonde product of all column-variable differences. To form the selected minor take the specified independent derivatives in the individual column variables and then identify variables at each site. The product rule leaves only terms in which all within-site difference factors have been removed. Any remaining factor is an original cross-site difference, and can occur no more times than its original multiplicity \(m_i m_j\), where \(m_i\) is the number of chosen columns at site \(i\). Each term's degree in \(T\) is therefore at most the expression in (8) for these \(m_i\), since every difference is a nonzero polynomial of nonnegative degree. Multiplying by constants and adding terms cannot increase it.

For every choice of \(m_i\) summing to \(e\), select the first \(m_i\) derivative orders \(0,\dots,m_i-1\) at site \(i\). The corresponding confluent Vandermonde determinant is a nonzero constant times \(\prod_{i<j}(u_j-u_i)^{m_i m_j}\). In detail, put the independent variables at site \(i\) equal to \(u_i+z_{i,k}\), and seek the coefficient of \(\prod_{i,k}z_{i,k}^k\). Its degree in the \(z\)'s is exactly the sum of the degrees of the within-site Vandermonde factors, so only the constant terms of the cross-site factors can contribute. The indicated coefficient of each within-site Vandermonde is \(\pm1\), by its permutation determinant expansion. Taking derivatives multiplies by nonzero factorials. This yields equality for this collection of columns and proves (8).

The total does not determine the distribution, and even all pairwise gap degrees can fail to do so. For \(e=2,s=3\), the profiles \((0,T^4,T^5)\) and \((0,T^4,T^5+T^3)\) have identical pairwise difference degrees. Both have two zero indices and sum of positive indices 5 by (8). Let \(f=T^4\) and \(g\) be the last start. After eliminating the sum of the constant packet coordinates there are two free linear packet coordinates; these give the two degree-zero directions. The other two coordinates are polynomials \(a,b\) subject to the degree bound \(\deg a,\deg b,\deg(fa+gb)\le H\) for some kernel vector of degree \(\le H\). Neither profile permits a nonzero \((a,b)\) for \(H=0\). For \(g=T^5\), \((a,b)=(-T,1)\) attains \(H=1\), giving degrees \((0,0,1,4)\). For \(g=T^5+T^3\) and \(H=1\), a linear \(b\) of degree one yields an uncancellable term of degree six, while a nonzero constant \(b\) leaves a term of degree three even if degree five is cancelled by \(a\). Thus \(a=b=0\) in that range. At \(H=2\), \((a,b)=(-T^2-1,T)\) works, giving degrees \((0,0,2,3)\). The reductions in (4)–(5) then witness genuinely different largest rounding exponents.

## 4. The full spectrum for a fixed linear shape

For \(u_i(T)=a_i T\) with fixed distinct rational \(a_i\) (a common polynomial offset may always be dropped from (7)), one can compute the entire index multiset in a form independent of the shape coefficients. The dimension function in (1) is
\[
 d(H)=
 \sum_{m=1}^{e}\bigl(s\min(m,H+1)-m\bigr)_+
 +\sum_{a=1}^{H}\bigl(s\min(e,a)-e\bigr)_+.                             \tag{9}
\]
In particular the largest degree is \(\lceil(e-1)/s\rceil\). 

To prove the formula, index the \(\tau\)-coordinates of a vector by \(k\in[0,e-1]\). A coefficient of \(T^u\tau^k\) in block \(i\) contributes to row \(\ell\ge k\) at power \(u+\ell-k\) of \(T\). Thus the constraints split by \(w=u-k\). In a fixed component \(w\), the allowed \(\tau\)-coordinate indices range contiguously from \(k_0=\max(0,-w)\) to \(k_1=\min(e-1,H-w)\). Set \(n_w=k_1-k_0+1\), omitting empty ranges, and \(m_w=e-k_0\). The resulting constant matrix has \(m_w\) rows and \(s n_w\) columns and is the transpose of the first \(n_w\) derivatives at each of \(a_1,\dots,a_s\) on polynomials of degree \(<m_w\) in a divided monomial basis. This follows by shifting \(\ell,k\) by \(k_0\) in \(a_i^{\ell-k}/(\ell-k)!\). It has rank \(\min(m_w,sn_w)\): if the domain has no more dimensions than conditions it is injective, since a kernel polynomial has zeros of multiplicity at least \(n_w\) at the distinct sites; in the other case restrict to degree \(<sn_w\) to obtain a bijective square Hermite map. The nullity contribution is \((s n_w-m_w)_+\).

For \(w\le0\), the values of \(m_w\) run through \(1,\dots,e\), and \(n_w=\min(m_w,H+1)\). For \(w>0\), the permissible values are \(1,\dots,H\), giving \(m_w=e\) and \(n_w=\min(e,H-w+1)\). This proves (9). To verify the largest degree without implicit regularity assumptions, let \(A(H)=d(H)-d(H-1)\), the number of indices of degree at most \(H\); its full size is \((s-1)e\). If \(H\ge e\) this number is already full. For \(0\le H\le e-1\), differencing (9) gives the sum, over \(m=H+1,\ldots,e\), of \((s(H+1)-m)_+-(sH-m)_+\), plus \((sH-e)_+\). If \(sH\ge e\) all those differences are \(s\) and the total is full. Otherwise put \(r=e-sH>0\). The deficit from full size is
\[
  (s-1)e - A(H)= \sum_{v=1}^{r}\bigl(\min(s,v)-1\bigr).
\]
Indeed relative to \(s(e-H)\) the loss in the sum is \(\sum_{v=1}^r\min(s,v)\), with \(m=sH+v\) and \(sH\ge H\). The deficit is zero iff \(r\le1\). Thus all indices have appeared at the first \(H\) with \(sH\ge e-1\). The entire distribution is given by the second difference in (9).

## 5. Combining polynomial and arithmetic scales of full Laurent observations

Here is the application to full power-basis blocks. Fix a nonconstant \(F\in\mathbb Q[X]\) with \(F(0)\ne0\), \(D=\deg F\), and let its primitive irreducible factors be \(p_j^{e_j}\) with \(d_j=\deg p_j\). Fix starts \(u_i(T)\in\mathbb Q[T]\) that are integer-valued at positive integers and whose successive gaps \(g_i(t)=u_{i+1}(t)-u_i(t)\) are eventually at least \(D\). On the \(s\) resulting full blocks of coefficients observe evaluation at \(x\) in \(\mathbb Q[X,X^{-1}]/(F)\). Suppose every \(p_j\) either has no unit-circle roots or is cyclotomic. Then the successive minima of the integer observation kernel are, up to fixed constants, the sorted union of:

* for each factor with no unit-circle root and each adjacent gap \(g_i(t)\), \(\mathcal M(p_j)^{g_i(t)/d_j}\), repeated \(d_j e_j\) times;
* for each cyclotomic factor, \(t^{\delta_k}\) with \(\delta_k\) given by (1) and (7) for its multiplicity \(e_j\) and the given starts, each repeated \(d_j\) times.

The covering radius is comparable to the largest entry. Constancy of the comparison is for fixed \(F\) and fixed start profiles; the first family alone in fact allows arbitrary numbers of full blocks and arbitrary gap lists, as in the preceding maximum-gap theorem.

Here are the details of the combination. Split the fixed algebra and compare each block lattice to the product of \(\mathcal O_K[\epsilon]/\epsilon^e\) as in the two earlier gap papers; the constant changes in lattice and norm transfer to minima as well as radius. For a cyclotomic component \(x=\alpha(1+\epsilon)\), \(\alpha\) is a unit in \(\mathcal O_K\), with modulus one at all embeddings. Multiply block \(i\) by \(\alpha^{u_i(t)}\), preserving its ideal lattice and coefficient norms at every embedding. Then let \(\tau=\log(1+\epsilon)\) as a fixed rational coordinate change, so the independent factors in the observation are \(\exp(u_i(t)\tau)\). A fixed rational power basis of \(K\) identifies its integer coefficient lattice up to fixed scaling with \(d_j\) copies of the underlying rational kernel; the coefficients of (7) are rational. This gives the stated powers of \(t\).

When all the factors are cyclotomic, the geometric limit statement itself also applies in the **original** coefficient norm, after splitting the integer parameter into finitely many phase classes. Choose a common multiple \(Q\) of the cyclotomic orders and \(b>0\) such that \(b u_i(T)\) has integer coefficients for every \(i\). For integer \(t\), \(u_i(t)\bmod Q\) is constant on each residue class of \(t\) modulo \(bQ\): the difference of evaluations of \(b u_i\) at arguments congruent modulo \(bQ\) is divisible by \(bQ\). On a fixed phase class \(\alpha_j^{u_i(t)}\) is constant, and the finite nilpotent part \(\exp(u_i(t)\tau)\) is polynomial in \(t\). By the fixed rational algebra isomorphism, the original observation matrix in the power basis is therefore a polynomial matrix on that class. Apply §§1–2 and refine the phase class by the resulting denominator period. This gives the exact rational leading constants on the refined classes, with the exponents already obtained above.

For an off-circle component, in the reference ideal lattices the adjacent transfer domain is the product of \(I_{g_i}^{e_j}\) for \(I_g=\mathcal O_K\cap\alpha^{-g}\mathcal O_K\). The two-way uniform comparison to the product maximum of the two-end transfer norms is the prefix/suffix hyperbolic estimate of the maximum-gap theorem. The local integral unipotent shear and log-unit balancing there give each \(I_g^{e_j}\) the scale \(\mathcal M(p_j)^{g/d_j}\). This holds for all \(d_j e_j\) minima, not just the radius, because after removing that scale the norm is uniformly comparable to the norm on a product of fixed ideal-class representatives. Finally the rank of the span of short vectors in a product with maximum norm is the sum of those ranks in the individual lattices; the covering radius is the maximum. Thus the lists merge.

This last assertion does not include an irreducible factor having both neutral and hyperbolic conjugates, or a nonmonic factor having only neutral conjugates. The general two-block jet law already treats both of those situations. Mixing arbitrary exponential ideal growth with neutral polynomial specialization **within a single irreducible** at more than two blocks is not inferred here. Nor is this a uniform geometric claim for a varying number of neutral packets: the one-wide-gap double-root example exhibits distinct large-\(s\) behavior.
