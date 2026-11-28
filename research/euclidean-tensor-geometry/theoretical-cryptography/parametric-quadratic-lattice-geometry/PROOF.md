# Exact parametric Euclidean lattice geometry with variable quadratic metrics

## 1. A one-integer-parameter result

Let \((\Lambda_t)_{t\ge1}\) be a fixed one-parameter parametric Presburger family of subgroups of \(\mathbb Z^n\). Thus membership is given by a fixed formula with integer variables, linear equations and inequalities in those variables with polynomial coefficients in \(t\), and integer quantifiers. The ambient dimension is fixed. Let \(V_t=\operatorname{span}_{\mathbb R}\Lambda_t\). Fix a symmetric matrix \(Q(T)\) with rational polynomial entries, whose specialization is positive definite on \(V_t\) for all sufficiently large \(t\). We consider the norm \(\|x\|_t=\sqrt{x^\top Q(t)x}\) on \(V_t\). The ambient Euclidean case has \(Q=I_n\); positivity on the full ambient space is not required.

Write \(\lambda_i(t)\) for the successive minima and \(\rho(t)\) for the covering radius. The latter is the largest distance of a real target in \(V_t\) to \(\Lambda_t\); a maximizing target is a deepest hole. On a rank-zero class take radius and hole zero. A function is eventually quasipolynomial (EQP) if on each residue class of a fixed period it eventually agrees with a rational polynomial in \(t\), and eventually quasi-rational (EQR) if the pieces are rational functions.

**Theorem.** The rank is eventually periodic. On its rank-fixed classes the squared successive minima \(\lambda_i(t)^2\) are EQP. They admit EQP independent integer witnesses, whose squared norms equal the minima in order. The squared covering radius \(\rho(t)^2\) and a deepest hole in the original ambient coordinates are EQR. In fact on each of finitely many eventual classes there is an EQP integer basis of \(\Lambda_t\) and a fixed bounded integer coefficient box which contains:
1. every nearest lattice site to any point of that basis's coefficient unit cube;
2. enough vectors to span the short-vector subspace at **every** norm threshold, not only at a chosen minimum.

For an eventual rational-function matrix \(Q(T)\) instead, multiply by one eventually positive polynomial denominator. The same assertions hold except that the original squared minima are then asserted EQR rather than EQP. No dimension-uniform time bound or bound on the different residue periods is claimed.

The fixed coefficient box is the key distinction from a direct Voronoi proof with an arbitrary varying basis: in a quadratic metric the bisector normals depend on the sites, so a polynomial ambient-coordinate bound on sites would not give finitely many symbolic bisector templates. This result obtains those templates in a different way from the fixed-facet polyhedral grid.

## 2. An exact EQP integer basis

We use Bogart–Goodrick–Woods's one-parameter Presburger optimization theorem (Theorem 1.15 and Corollary 1.16, Property 3a in the cited paper). An eventual EQP choice of optimizers exists for any fixed integer linear objective on a fixed parametric Presburger family, and where its optimum exists is eventually periodic.

For coordinate \(i\), let \(\Lambda_t^{(i)}=\{x\in\Lambda_t:x_1=\cdots=x_{i-1}=0\}\). If its image under the \(i\)-th coordinate projection is nonzero, choose an element of \(\Lambda_t^{(i)}\) with the smallest positive \(i\)-th coordinate. Nonemptiness and existence of the minimum are eventually periodic and this choice is EQP by the theorem. If the image is zero, skip that index. Each nonzero projected image is a subgroup of \(\mathbb Z\), so the chosen positive value is its generator. For an arbitrary lattice vector start at the first coordinate, subtract its coordinate multiple of the chosen vector if that position has a pivot, and proceed to the next position; all these multiples are integers. At the end the residual is zero. These vectors are independent since each has a different first nonzero coordinate. Thus the chosen frame is an actual integer basis, not just a spanning sublattice. The number of pivots proves periodic rank.

Refine to one eventual residue class of positive rank \(r\). The chosen integer basis has polynomial columns \(C(T)\in\mathbb Q[T]^{n\times r}\) on this class, with integer evaluations. In its coefficient space the lattice is \(\mathbb Z^r\). The metric there is the fixed rational polynomial family \(M(T)=C(T)^\top Q(T)C(T)\). It is positive definite eventually along the class. Every nonzero rational polynomial has eventually constant sign, so its leading principal minors are all positive for sufficiently large real \(T\) as well. We next change the integer basis in this coefficient space, without replacing the metric by a merely comparable metric.

## 3. Flag reduction for a rational quadratic metric

We prove a useful reduction fact. For a fixed positive definite rational-function form \(M(T)\) on \(\mathbb R^r\) at large \(T\), there is, on a finite refinement of the integer parameter into residue classes, a basis of \(\mathbb Z^r\) with EQP coordinates \(b_1(t),\ldots,b_r(t)\) such that for its Gram–Schmidt vectors \(b_i^*(t)\) in the \(M(t)\)-metric,
\[
 |\mu_{ji}(t)|\le \tfrac12\ (i<j),\qquad
 \ell_j(t)\le K\,\ell_i(t)\ (j\le i),\quad \ell_i=\|b_i^*\|_{M(t)},       \tag{1}
\]
with a constant \(K\) for the fixed family. Here \(b_j=b_j^*+\sum_{i<j}\mu_{ji}b_i^*\). One does not need an eventual Lovász test or a dimension-only quality constant.

Take the rational square decomposition \(M=S^\top \operatorname{diag}(D_i)S\) given by \(LDL^\top\) elimination, with invertible rational \(S(T)\) and eventually positive rational \(D_i(T)\). Write \(D_i(t)=c_i t^{\nu_i}(1+O(t^{-1}))\) with \(c_i>0\) rational and \(\nu_i\in\mathbb Z\). For a nonzero polynomial column \(v(T)\), its metric degree \(d(v)\in\tfrac12\mathbb Z\) is
\[
 \max_{i:(Sv)_i\ne0} \left(\deg_\infty (Sv)_i+\nu_i/2\right),
\]
where the degree at infinity of a rational function is numerator degree minus denominator degree. The normalized vector \(t^{-d(v)}\operatorname{diag}(\sqrt{D_i(t)})S(t)v(t)\) tends to a nonzero leading vector. Its \(i\)-th coordinate is a rational multiple of \(\sqrt{c_i}\), and its support is in those rows whose \(\nu_i/2\) has the same fractional part as \(d(v)\). Thus the leading vectors of integral and half-integral metric degrees occupy disjoint coordinate blocks. Within either parity block, all linear dependencies among these leading vectors can be computed with rational coefficients after scaling row \(i\) by \(c_i^{-1/2}\).

Start with the standard integer basis in coefficient space. On a residue class its current columns have polynomial formulae. Suppose their leading vectors are dependent. Choose a nonzero relation within one parity block, and let \(d\) be the largest metric degree appearing in that relation. The linear combination of its degree-\(d\) columns has leading vector in the span of strictly lower-degree leading vectors (possibly leading vector zero). Clearing denominators and dividing a common gcd, the coefficients at degree \(d\) can be made a primitive integer vector in that group. Extend it to an integer unimodular change within the degree-\(d\) group. Only columns in that group are changed by this step and their metric degrees do not increase. The new designated column either has already dropped in degree or has leading vector equal to a rational combination \(\sum_i a_i L_i\) of the strictly lower \(L_i\) of the same parity.

In the second case subtract from that column the integer multiples \(\lfloor a_i t^{d-d_i}+\tfrac12\rfloor\) of the corresponding lower columns. The exponents \(d-d_i\) are positive integers by the parity restriction; the bounded rounding errors contribute lower order than \(t^d\). The designated leading term cancels and its metric degree strictly drops. Each rounded coefficient is EQP, since a rational polynomial on integer arguments has fractional parts determined by residues modulo a fixed common denominator. To continue, finitely refine the classes and treat the new columns as polynomial columns on each. All changes are integer unimodular at every parameter where applied.

This process terminates on every branch with a uniform depth bound for the fixed family. Indeed the sum of metric degrees drops by at least \(1/2\) at every nontrivial reduction. The degrees of nonzero evaluated integer vectors are bounded below uniformly: the inverse of \(\operatorname{diag}(\sqrt{D_i(t)})S(t)\) has operator norm \(O(t^A)\) for a fixed \(A\), while a nonzero integer vector has coordinate maximum at least one. Thus each metric degree of these columns is at least \(-A\). The initial sum and \(r\) give a fixed depth bound, and each branching by residues is finite. An intermediate vector cannot become the zero column because the operations stay unimodular. We finish with independent leading vectors in the metric embedding.

Sort the columns by nondecreasing metric degree \(d_i\). Independence shows \(\ell_i(t)\asymp t^{d_i}\) for their Gram–Schmidt lengths. For example the Gram determinant of the first \(i\) columns, divided by \(t^{2\sum_{j\le i}d_j}\), tends to the strictly positive Gram determinant of their leading vectors. Successive Gram determinant quotients give the estimate. Hence the ordered length ratios in (1) are bounded.

Now size-reduce, subtracting from each column integer multiples of earlier columns in descending order of their indices so as to put the corresponding Gram–Schmidt coefficients in \([-1/2,1/2]\). The squared metric and the unnormalized orthogonalization are rational over \(\mathbb Q(T)\), so each such coefficient on a class is a rational function. Its nearest-integer rounding is EQP eventually: split it into a rational polynomial and a rational residual tending to zero; the polynomial's fractional part has a fixed period and when it lands on an integer the eventual sign of the residual resolves the floor after shifting by \(1/2\). This is the only extra refinement needed. Integer size reduction does not change any Gram–Schmidt lengths in the fixed column order. The bounded ratios therefore survive. This proves (1). In the ambient lattice, multiply this returned coefficient basis by \(C(t)\); it is an exact EQP integer basis of \(\Lambda_t\).

This proof uses weighted leading coordinates and actual unimodular transformations. It does not infer an eventual reduced integer basis by replacing a rational-function positive definite form with an independent Euclidean approximation.

## 4. Uniform coefficient neighborhoods

We give two elementary geometric bounds using only (1), for any given lattice basis obeying those inequalities. The constants depend on \(r,K\), not on targets or on the scales of the individual lengths. Interpret the basis vectors now in the actual normed real span.

For a target with coefficients \(x_i\in\mathbb R\), the squared error to lattice coefficients \(z_i\in\mathbb Z\) is
\[
 \sum_{i=1}^r \ell_i^2 R_i^2,\qquad
 R_i=x_i-z_i+\sum_{j>i}\mu_{ji}(x_j-z_j).                               \tag{2}
\]
If \(z\) is any minimizer, fix its coordinates \(z_{i+1},\ldots,z_r\). They determine the terms indexed above \(i\), independent of lower choices. For the remaining coordinates, descending nearest-integer rounding in (2) can make all \(|R_j|\le1/2\) for \(j\le i\). By conditional optimality, the actual minimizer's sum for these coordinates is at most \(\frac14\sum_{j\le i}\ell_j^2\), so in particular
\[
 |R_i|\le \tfrac12\sqrt r\,K.
\]
Since \(|\mu_{ji}|\le1/2\), backward substitution bounds all \(|x_i-z_i|\) by a constant depending only on \(r,K\). For \(0\le x_i\le1\), this bounds the integer coefficients themselves. The argument applies to every minimizer, including ties, and also to optimizing in a lower prefix of the basis after arbitrarily fixing the higher coefficients (the residual bound for that prefix does not depend on its target).

Next fix any threshold \(L\ge0\) and let \(m\) be the length of the initial prefix consisting of axes \(\|b_i\|\le L\). If \(m=r\), these vectors already span the whole rank. Otherwise
\[
 \|b_{m+1}\|>L,\qquad
 \|b_{m+1}\|\le (1+rK^2/4)^{1/2}\ell_{m+1}.
\]
This upper bound follows directly from the Gram–Schmidt expansion and (1). It also follows from (1) that every \(\ell_j\) for \(j>m\) is at least \(\ell_{m+1}/K\). Thus for any vector of norm at most \(L\), its higher residuals in (2) with target zero are uniformly bounded; backward substitution bounds all its higher integer coefficients. For \(L=0\) the sole short vector is zero, so it can be treated separately.

For such a short vector keep its higher coefficients, and choose its lower coefficients to minimize norm over that fixed coset. This replacement cannot increase the norm. Its lower residuals are uniformly bounded by the just-proved conditional argument for the lower prefix. Backward substitution, using also the bounded higher coefficients, bounds every lower coefficient of the replacement. The difference between the original short vector and this replacement lies in the span of \(b_1,\ldots,b_m\), which are short and have unit coordinate vectors. Hence the **entire real span of all short lattice vectors** is spanned by short representatives in one bounded coefficient box. Its rank at every threshold \(L\) is therefore unchanged if restricted to that box. This exact rank statement is stronger than approximating the minima by basis lengths.

## 5. Termination to exact eventual values

Take a common finite integer coefficient box for the assertions of §4 on each eventual parameter class. The Gram matrix \(G(T)\) of the returned ambient basis is polynomial on that class when \(Q(T)\) is polynomial, and positive definite eventually. The squared norms of the finitely many candidate short vectors are the polynomials \(z^\top G(T)z\). Their eventual order (with ties) is constant on the class, because the difference of two such polynomials is identically zero or has eventually fixed sign. Linear independence of actual lattice vectors is the same as linear independence of their fixed integer coefficient tuples, since the basis is invertible on its span. Consequently the rank-threshold characterization in §4 gives exact EQP squared successive minima. Moreover one can choose an independent sequence of these candidate tuples in increasing norm order with greedy rank increments. Multiplying these fixed tuples by the EQP basis gives the independent witnesses stated in §1.

For the squared covering radius work on the coefficient unit cube of this basis. It covers the real span modulo the whole lattice. By §4 the closest site has its coefficient tuple in the same fixed finite box. At each parameter, two site tuples \(z,z'\) give the following bisector in coordinate \(y\):
\[
 2(z'-z)^\top G(t)y = z'^\top G(t)z'-z^\top G(t)z.
\]
There are now finitely many symbolic bisectors, independent of \(t\) apart from their rational polynomial coefficients. Subdivide the cube with them. On each closed cell the nearest squared distance agrees with one positive definite quadratic in \(y\), and is therefore convex on that cell. Its maximum over the cell occurs at a vertex: any point is a convex combination of vertices, and its value is at most the maximum of their values. Thus some arrangement vertex attains the global maximum.

All candidate vertices can be listed by solving systems of \(r\) independent active equations among this fixed finite list and the cube faces. Nonzero determinant templates remain nonzero eventually, and Cramer's rule gives rational-function candidate coordinates. Whether such a point lies in the cube is eventually constant by signs of rational functions. It is harmless to include all candidate intersections lying in the cube: each is still an actual target, and the list contains the maximizing vertex. At each candidate point its nearest squared distance is the minimum of finitely many rational functions of \(t\); eventually one function wins, with arbitrary fixed choice across identically tied functions. The maximum over candidate points likewise eventually picks a rational function and a specified rational-coordinate point. Multiplying by the EQP ambient basis gives an EQR deepest hole. This proves the theorem.

## 6. Sharp distinctions in the ordinary Euclidean norm

The squares cannot generally be dropped while retaining rational pieces. The saturated one-dimensional lattice \(\mathbb Z(t,1)\) has \(\lambda_1(t)=\sqrt{t^2+1}\) and \(\rho(t)=\sqrt{t^2+1}/2\). Neither is eventually quasi-rational: equality to a rational function on infinitely many integer parameters would give an identity after squaring, while \(t^2+1\) has simple complex zeros and cannot be a square of a rational function.

Even \(\rho(t)^2\) can require a genuine variable denominator. Consider the saturated integer graph with basis
\[
 u=(t,0,1,0),\qquad v=(t,1,0,1)
\]
in the ordinary ambient Euclidean norm. Saturation follows because the last two coordinates recover the integer coefficient vector. Put \(U=\|u\|^2\), \(V=\|v\|^2\), \(W=\langle u,v\rangle\). Here \(0\le W\le\min(U,V)\). Let \(c\) be the circumcenter of the triangle \(0,u,v\) in its plane, so \(2\langle c,u\rangle=U,\ 2\langle c,v\rangle=V\). For all integers \(m,n\),
\[
 \|mu+nv-c\|^2-\|c\|^2
  =(U-W)m(m-1)+(V-W)n(n-1)+W(m+n)(m+n-1)\ \ge0.
\]
Thus \(c\) witnesses its circumradius as a lower bound. The two congruent triangles \(0,u,v\) and \(u,v,u+v\) tile a fundamental parallelogram. At any point in either triangle the barycentric weighted average of squared distances to its vertices is the squared circumradius minus the squared distance to the circumcenter; hence one vertex is always within that radius. This gives the upper bound without any assumption about the position of the circumcenter. The standard three-side circumradius identity (or solving the two displayed equations) now gives
\[
 \rho(t)^2=\frac{U V (U+V-2W)}{4(UV-W^2)}
           =\frac{3(t^2+1)(t^2+2)}{4(3t^2+2)} .
\]
Its poles are not removable, so it cannot agree with a polynomial even on a single infinite arithmetic progression. This explains why the exact rational rather than polynomial claim in §1 is needed.

The scope remains a fixed one-parameter lattice family and an eventual positive quadratic metric of fixed dimension. The exact symbolic site bound and the resulting EQR statement do not assert a dimension-uniform exact closest-vector or covering algorithm.
