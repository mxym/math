# Singular primitive-lattice quadrature and projective fibre entropy

A shrinking lattice can have a small mesh but a very long hierarchy of anisotropic scales. Ordinary bounded tests do not see the exceptional subspaces spanned by its shortest vectors. Singular tests can see them. We give an exact separation: outside an adapted rank-\(k\) flat, the primitive point measure integrates every test with a pole of order below \(k+1\), with no aspect-ratio restriction. The removed part is retained exactly, not bounded away. For the direction of a uniformly sampled lattice point, a single shortest line is the only possible source of nonuniversal Shannon entropy. Higher fibre moments admit a sharp hierarchy of exceptional ranks.

## 1. A uniform singular quadrature theorem

Fix \(d\ge2\) and an origin-symmetric convex body \(K\subset\mathbb R^d\) with nonempty interior. Write \(\|x\|_K=\inf\{t\ge0:x\in tK\}\). This is a norm, comparable to the Euclidean norm with \(K\) fixed. Let \(\Lambda_n\) be any full-rank lattices with covolumes \(\Delta_n\). Write \(\lambda_{n,1}\le\cdots\le\lambda_{n,d}\) for their successive minima with respect to \(K\), and assume only \(\lambda_{n,d}\to0\). A nonzero lattice vector is primitive when it is not a positive integer multiple, with multiplier greater than one, of another lattice vector. Write \(\Lambda_n^{\rm prim}\) for both signs of all primitive vectors.

Choose linearly independent \(b_{n,i}\in\Lambda_n\) with \(\|b_{n,i}\|_K\le\lambda_{n,i}\), and put \(W_{n,k}=\operatorname{span}_{\mathbb R}(b_{n,1},\ldots,b_{n,k})\) for \(1\le k\le d-1\). Such an adapted choice exists: order the finitely many distinct minimum radii and extend a basis of the short-vector span at each one. Choices within ties are allowed. In particular \(W_{n,1}\) is the line of any shortest nonzero vector.

Let \(T:\mathbb R^d\setminus\{0\}\to\mathbb R\) be bounded and Riemann integrable on each closed annulus, and suppose for some \(C,c>0\) and \(0\le\beta<k+1\) that
\[
 |T(x)|\le C\|x\|_K^{-\beta}\quad(0<\|x\|_K\le1),\qquad
 |T(x)|\le C e^{-c\|x\|_K}\quad(\|x\|_K>1).
\]
Compactly supported tests are allowed. Then
\[
 \Delta_n\sum_{u\in\Lambda_n^{\rm prim}\setminus W_{n,k}}T(u)
                 \ \longrightarrow\ \frac{1}{\zeta(d)}
                      \int_{\mathbb R^d}T(x)\,dx.                  \tag{1}
\]
The convergence is uniform over the possible lattices and adapted choices as their last minimum tends to zero, for fixed \(d,K,T\). In other words, for the full sum, the entire possible departure from this ordinary integral is its exact contribution on the exceptional flat. The conclusion includes singular profiles whose Lebesgue integral is finite, even when rescaled lattice mass in the exceptional flat is not uniformly integrable against that profile.

### 1.1. Rank cut and counting

Temporarily discard the index \(n\). If \(t<\lambda_{k+1}\), there are no lattice vectors in \(tK\) outside \(W_k\). To see this also at tied minima, take \(j_0=\#\{i:\lambda_i<\lambda_{k+1}\}\le k\). The span of all lattice points of norm strictly less than \(\lambda_{k+1}\) has dimension \(j_0\), by the definitions and discreteness. The first \(j_0\) chosen vectors span it and belong to \(W_k\).

For any \(t>0\), let \(j=\dim\operatorname{span}(\Lambda\cap tK)\). If \(j\ge1\), its span \(U\) is rational for \(\Lambda\) and \(\Gamma=\Lambda\cap U\) is a full lattice in \(U\). For \(i\le j\), the \(i\)-th minimum of \(K\cap U\) in \(\Gamma\) is exactly \(\lambda_i\): test vectors at the global \(\lambda_i\le t\) all lie in \(U\), whereas restriction cannot reduce a minimum. The section \(K\cap U\) contains a fixed Euclidean ball in \(U\), so Minkowski's second theorem gives \(\operatorname{covol}_U(\Gamma)\ge c_{d,K}\prod_{i\le j}\lambda_i\), uniformly in \(U\). The sublattice spanned by \(j\) independent vectors of \(\Lambda\cap tK\) has a fundamental parallelepiped of diameter \(O_{d,K}(t)\). Its covering radius bounds that of \(\Gamma\) from above. The Euclidean Voronoi cells of \(\Gamma\) have that radius bound and tile \(U\) up to boundaries, with cell volume \(\operatorname{covol}_U(\Gamma)\). Cells around lattice points in \(tK\cap U\) therefore fit in a ball of radius \(O_{d,K}(t)\) in \(U\). It follows that
\[
            \#(\Lambda\cap tK)\le C_{d,K}\,\frac{t^j}{\prod_{i\le j}\lambda_i}
                                                         \quad(j\ge1).
\]
The upper bound \(\Delta\le C_{d,K}\prod_{i=1}^d\lambda_i\) follows from Minkowski's second theorem, or from the sublattice on an adapted independent family. If there is any point of \(tK\) outside \(W_k\), then \(t\ge\lambda_{k+1}\) and \(j\ge k+1\). Assuming \(\lambda_d\le1\), these facts give
\[
 \Delta\,\#\big((\Lambda\cap tK)\setminus W_k\big)
    \ \le\ C_{d,K}
       \begin{cases}
            t^{k+1},& 0<t\le1,\\
            t^d,& t\ge1 .
       \end{cases}                                                \tag{2}
\]
For the first range, \(\Delta\#\le C t^j\prod_{i>j}\lambda_i\le C t^{k+1}\). In the second, \(j=d\). No ratio of the \(\lambda_i\) enters. This uses an ordinary successive-minima lattice count; the new use is to remove the short flat before testing against an unbounded profile.

### 1.2. Bounded tests and the Möbius tail

When \(\lambda_d\to0\), the full Voronoi cells of \(\Lambda_n\) have diameters \(O_{d,K}(\lambda_{n,d})\) by the same sublattice-covering argument. Thus \(\Delta_n\)-normalized lattice sums of a bounded, compactly supported Riemann-integrable function converge to its integral, independently of the aspect ratios. This also holds for each fixed dilated lattice \(a\Lambda_n\), \(a\) a positive integer, with its own covolume \(a^d\Delta_n\). The part on \(W_{n,k}\) of either bounded sum tends to zero: within a fixed support ball the cells around points of \(a\Lambda_n\cap W_{n,k}\) stay in a tube of thickness \(O_{a,d,K}(\lambda_{n,d})\) around that flat, uniformly in its orientation. Its ambient volume tends to zero since \(k<d\).

Let \(T\) be bounded and supported in \(RK\). Each nonzero lattice point has a unique decomposition \(a u\), \(a\) a positive integer and \(u\) primitive. The usual Möbius inversion for primitivity gives for every panel
\[
 \Delta_n\sum_{\Lambda_n^{\rm prim}\setminus W_{n,k}} T(u)
  =\sum_{a\ge1}\mu(a)
          \Delta_n\sum_{(a\Lambda_n)\setminus W_{n,k}} T(x).       \tag{3}
\]
There are only finitely many nonzero terms in each panel for this support. The absolute term for \(a\ge R\) is bounded by \(C\|T\|_\infty (R/a)^{k+1}\) by applying (2) to radius \(R/a\) in the original lattice. This is summable because \(k\ge1\). At each fixed \(a\), the inner sum tends to \(a^{-d}\int T\) by the preceding Riemann and tube argument. Termwise convergence with the uniform tail gives (1) for bounded tests, since \(\sum_a\mu(a)/a^d=1/\zeta(d)\). Taking the test \(1_E\) for bounded Jordan-measurable \(E\), the same asymptotic holds without discarding \(W_{n,k}\): even the ordinary lattice count on this flat is negligible. In particular the visible point constant here is the classical one.

### 1.3. Singular and infinite tails

For \(0<r\le1\), use the annuli \(2^{-j-1}r<\|x\|_K\le2^{-j}r\), \(j\ge0\), and (2). The absolute singular part omitted inside \(rK\), even if counted on all lattice points outside \(W_{n,k}\), has normalized sum at most
\[
      C'\sum_{j\ge0}(2^{-j}r)^{k+1}(2^{-j-1}r)^{-\beta}
                   \ \le\ C'' r^{k+1-\beta}.
\]
The same integral tail vanishes because \(\beta<k+1\le d\). For \(\|x\|_K>R\ge1\), the count from (2) in successive integer-radius shells is bounded after normalization by a fixed power of the radius, and multiplication by the assumed exponential envelope makes the tail go to zero uniformly. The fixed middle annulus is covered by (3). This proves (1); on both sides all sums or integrals asserted to converge absolutely have now been bounded.

## 2. The universal multiplicity law and exact Shannon anomaly

Now select \(X_n\) uniformly from \((\Lambda_n\cap K)\setminus\{0\}\), of size \(N_n\). Observe its oriented ray \(R_n=\mathbb R_{>0}X_n\), equivalently its primitive representative \(u_n\). In particular this is an exact discrete observation, not a direction rounded to prescribed angular accuracy. A primitive vector \(u\in K\) has exactly
\[
                             M(u)=\lfloor1/\|u\|_K\rfloor
\]
points on its oriented ray inside \(K\), namely \(u,\ldots,M(u)u\). Put \(L_n=M(u_n)\), and write \(J_n\) for the positive multiplier of \(X_n\) on that ray. The conditional law of \(J_n\) given the ray is uniform on \(\{1,\ldots,L_n\}\).

For fixed \(m\ge1\), the primitive vectors with \(M(u)=m\) lie in the annulus \(1/(m+1)<\|u\|_K\le1/m\), with no ambiguity at equality. The visible point count from Section 1.2 and \(\Delta_n N_n\to\operatorname{vol}(K)\) give the limiting joint law
\[
 \Pr(L_n=m,J_n=j)\ \longrightarrow\
      \frac{\mathbf 1_{\{1\le j\le m\}}}{\zeta(d)}
                 \big(m^{-d}-(m+1)^{-d}\big).                      \tag{4}
\]
The right side sums to one: summing over \(j\) and then telescoping over \(m\) gives \(\zeta(d)/\zeta(d)\). Consequently the convergence in (4) is in total variation on the countable state space, by first summing over a finite high-mass set of the limiting law. In particular the limiting multiplier has the usual zeta distribution \(j^{-d}/\zeta(d)\), while the length \(L_n\) of the conditional fibre has a size-biased shell law. Its distribution tends to the same one for all aspect ratios.

The entropy can be different. Let \(M_n=\lfloor1/\lambda_{n,1}\rfloor\) and use natural logarithms. The Shannon information loss satisfies
\[
 \boxed{\quad H(X_n\mid R_n)=c_d+\frac{2M_n}{N_n}\log M_n+o(1),\qquad
 c_d=\frac{1}{\zeta(d)}\sum_{m\ge1}m\log m\,
                                   \big(m^{-d}-(m+1)^{-d}\big).\quad} \tag{5}
\]
In fact \(H(X_n\mid R_n)=N_n^{-1}\sum_{u\in\Lambda_n^{\rm prim}\cap K}M(u)\log M(u)\). Apply (1) with \(k=1\) to the test \(M(u)\log M(u)\) on \(K\setminus\{0\}\), extended by zero; its growth is \(O(\|u\|_K^{-3/2})\) near zero. The integral splits into the radial shells of (4), giving the constant in (5) after division by \(\Delta_n N_n\). A shortest nonzero vector is primitive, and its real line has exactly two primitive vectors, its two orientations. Each contributes \(M_n\log M_n\), proving the exact correction term. There is no relative approximation of this term; the \(o(1)\) is from the bulk alone. In the usual unoriented projective space, the fibre is the disjoint union of the two equal ray fibres and the entropy in (5) has an extra \(\log 2\) exactly.

In particular the convergence to \(c_d\) holds if and only if
\[
              \frac{\Delta_n}{\lambda_{n,1}}\log(1/\lambda_{n,1})
                                \ \longrightarrow\ 0.             \tag{6}
\]
The equivalence follows from \(\Delta_n N_n\to\operatorname{vol}(K)>0\) and \(M_n\sim1/\lambda_{n,1}\), not from an additive replacement of a possibly unbounded correction. To see its range, use \(K=[-1,1]^d\) and the lattice with spacings \(1/B,1/A,\ldots,1/A\) for integers \(B\ge A\to\infty\). Here \(M_n=B\) and \(N_n=(2B+1)(2A+1)^{d-1}-1\). The correction is asymptotic to \(\log B/(2^{d-1}A^{d-1})\), for nonvanishing correction or in the sense of the ratio when both sides are positive. For every prescribed \(c\in(0,\infty)\), choose integers with \(\log B\sim 2^{d-1}c A^{d-1}\); for zero take \(B=A\), and for infinity take \(\log B\sim A^d\). Thus all offsets in \([0,\infty]\) can occur despite the universal total-variation limit in (4).

## 3. Higher moments and the sharp exceptional dimension

The same mechanism gives a hierarchy, rather than just a Shannon counterexample. For fixed \(0<q<d-1\), set \(k=\lfloor q\rfloor+1\) (the smallest positive integer strictly greater than \(q\)). Then
\[
 \mathbb E L_n^q
   =c_{d,q}+
       \frac{1}{N_n}\sum_{u\in\Lambda_n^{\rm prim}\cap K\cap W_{n,k}}
                                     M(u)^{q+1}+o(1),               \tag{7}
\]
where
\[
     c_{d,q}=\frac1{\zeta(d)}
              \sum_{m\ge1}m^{q+1}\big(m^{-d}-(m+1)^{-d}\big).
\]
Indeed the test \(M(u)^{q+1}\) has pole order at most \(q+1<k+1\); the claimed limit is exactly (1) evaluated on shells, then normalized by \(N_n\). These are moments of the actual conditional fibre size, averaged over the planted point, not moments of the multiplier \(J_n\). For \(q=0\) the moment is identically one; the Shannon case (5) is its logarithmic analogue.

The rank \(k\) in (7) is necessary for a uniform theorem: for each such \(q\) there are lattices with \(\lambda_d\to0\) for which even removing an arbitrary subspace of dimension at most \(k-1\), chosen separately in each panel, leaves the right-hand bulk moment divergent. Take the cube and the lattice with \(k\) spacings \(1/B\) and \(d-k\) spacings \(1/A\), \(B\ge A\to\infty\). The population size is of order \(B^k A^{d-k}\), uniformly in \(B\ge A\). If \(q>k-1\), at least one fast coordinate axis lies outside a proposed \((k-1)\)-subspace. Its primitive direction contributes
\[
                          \gg B^{q+1-k}/A^{d-k}
\]
to the moment after deletion. Take \(B\) sufficiently large relative to \(A\). This includes the case \(k=1\).

At the positive integer boundary \(q=k-1\), we have \(k\ge2\). Within the fast \(k\)-plane, identify primitive points with primitive integer vectors \(z\in\mathbb Z^k\). For all sufficiently large dyadic \(R\), the annulus \(R/2<\|z\|_\infty\le R\) has at least \(c_k R^k\) primitive vectors by the usual primitive count (Section 1.2 applied in dimension \(k\) to \(R^{-1}\mathbb Z^k\)). Any real subspace of dimension \(\le k-1\) contains only \(O_k((2R+1)^{k-1})\) integer vectors of this box, uniformly in orientation: a suitable coordinate projection of target dimension equal to the subspace dimension is injective on it. Thus a fixed fraction of each such annulus remains outside an arbitrary deleted subspace. For \(R\le B/2\), each surviving direction has \(M(u)\ge B/(2R)\). Consequently each dyadic annulus contributes at least \(c'_d/A^{d-k}\) to the normalized moment in (7), since \(q+1=k\). Summing over \(\asymp\log B\) disjoint annuli forces divergence if \(\log B/A^{d-k}\to\infty\). The argument proves necessity even if the lower-dimensional exceptional subspace is allowed to depend arbitrarily on the panel. This borderline case cannot be inferred from a single fast axis.

## 4. Weighted Shannon profiles on the whole lattice

There is also a weighted version, illustrating that the mechanism is not an artefact of the sharp boundary of a box. Let \(f:\mathbb R^d\to[0,\infty)\) be a nonzero continuous function with \(f(x)\le C e^{-c\|x\|_K}\) for some \(c,C>0\). On \(\Lambda_n\setminus\{0\}\) give \(x\) weight \(f(x)/Z_n\), where \(Z_n=\sum_{x\in\Lambda_n\setminus\{0\}}f(x)\). The sum converges, and \(Z_n>0\) for all sufficiently fine lattices. For a nonzero vector \(u\) define
\[
 W_f(u)=\sum_{j\ge1} f(ju),\qquad
 I_f(u)=W_f(u)\log W_f(u)-\sum_{j\ge1} f(ju)\log f(ju).
\]
Use \(0\log0=0\); if \(W_f(u)=0\), set the contribution to zero. The nonnegative \(I_f(u)\) is exactly the unnormalized ray weight times the Shannon entropy of its normalized conditional probabilities. If \(v_n\) is any shortest vector with respect to \(K\), then for the weighted point \(X_n^{(f)}\) and its oriented ray \(R_n^{(f)}\),
\[
 H(X_n^{(f)}\mid R_n^{(f)})
  = \frac{\int_{\mathbb R^d} I_f(u)\,du}{\zeta(d)\int_{\mathbb R^d} f(x)\,dx}
      +\frac{I_f(v_n)+I_f(-v_n)}{Z_n}+o(1).                       \tag{8}
\]
In particular no symmetry assumption on \(f\) is needed. As in (5), the denominator of the anomaly remains exact.

For details, on any closed annulus both defining series converge uniformly: \(|a\log a|\le C_1\sqrt a\) on \(0\le a\le\sup f\), and \(f(ju)\) has uniform geometric decay in \(j\) there. Thus \(I_f\) is continuous on annuli. If \(r=\|u\|_K\le1\), then \(W_f(u)\le C_2/r\) and the sum of the absolute values of \(f(ju)\log f(ju)\) is at most \(C_3/r\) by the same bounds. Hence \(0\le I_f(u)\le C_4 r^{-1}\log(2/r)\), suitable for (1) with \(k=1\). At large \(r\), \(W_f\le1\) so its \(W_f\log W_f\) term is nonpositive, and the remaining absolute sum is \(O(e^{-c'r})\). Similarly \(\Delta_n Z_n\to\int f>0\): use the ordinary Riemann sum for the compact part and the count in Section 1.1 at \(t\ge1\) for the exponential tail. Now sum the exact ray contributions and apply (1), leaving only the two primitive vectors on the shortest line. This proves (8), including finiteness of the conditional entropy for every fine lattice.

For the centered discrete Gaussian, take \(K\) to be the Euclidean unit ball and \(f(x)=e^{-|x|^2/2}\). At \(r=|v_n|\to0\), one-dimensional Riemann sums give \(W_f(v_n)\sim \sqrt{\pi/2}/r\) and the exact conditional entropy on this ray is
\[
     \log W_f(v_n) + \frac{\sum_{j\ge1}(jr)^2e^{-(jr)^2/2}}
                           {2\sum_{j\ge1}e^{-(jr)^2/2}}
             =\log(1/r)+\tfrac12\log(\pi/2)+\tfrac12+o(1).
\]
Therefore the anomaly in (8) is asymptotic in ratio to
\(\big(2\sqrt{\pi/2}/(2\pi)^{d/2}\big)(\Delta_n/\lambda_{n,1})
\log(1/\lambda_{n,1})\), with the same vanishing criterion as (6). The fixed-profile Gaussian includes all centered ellipsoidal samples on \(\mathbb Z^d\) after any invertible linear change to the lattices \(\Lambda_n\); orientation of rays and primitive divisibility are preserved by such a map. A randomly quantized, translated-window, or growing-dimensional direction problem is not asserted here.
