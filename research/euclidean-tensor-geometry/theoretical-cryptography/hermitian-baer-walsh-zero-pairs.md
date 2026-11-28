# Baer-subgeometry obstructions for Hermitian Walsh-zero pairs

For a supplied canonical triplicate quadratic APN map, we characterize its Walsh zero spaces by scattered subspaces and an elementary kernel-pairing constraint. Complementary spaces force two disjoint Baer subgeometries, with a single semilinear pair type in the ten-bit Hermitian case. A degree obstruction, a monomial-kernel obstruction, and a Pfaffian rank obstruction narrow the remaining possibilities. These are results on abstract Boolean maps and finite geometry, not claims about any algorithm or deployment.

## 1. Setup and precise scope

Let \(X=\mathbb F_4^m\), \(m\ge2\), regarded as \(2m\)-dimensional over \(\mathbb F_2\). Conjugation is \(u\mapsto u^2\), and \(*\) denotes conjugate transpose. Let \(V\le\operatorname{Herm}_m(\mathbb F_4)\) be an \(\mathbb F_2\)-space of dimension \(2m\). Define \(F:X\to V^*\) by
\[
                 F(x)(H)=q_H(x)=x^*Hx\in\mathbb F_2.
\]
Assume \(F\) is APN: each map \(x\mapsto F(x+a)+F(x)\) for \(a\ne0\) has all nonempty fibers of size two. This is the Hermitian model used for type 64 in [the ten-bit classification, §VII, Prop. 18](https://arxiv.org/html/2611.18358v1). The known classes and the open classification of all type-64 maps are not changed by the present results.

Write \(\mathcal Z\subset X^*\oplus V\) for the zeros of the Walsh transform, with the origin adjoined. For any \(\mathbb F_4\)-line \(L\subset X\) let \(H_L\) be the unique nonzero \(H\in V\) with \(\ker H=L\); existence and uniqueness are shown below. Say that a binary space \(K\subset X\) is scattered if each \(\mathbb F_4\)-line intersects it in at most a binary line. Put
\[
           {\cal B}(K)=\{0\}\ \cup\ \{ H_{\mathbb F_4 x}: x\in K\setminus\{0\}\}.
\]

**Exact criterion.** The \(2m\)-dimensional binary subspaces of \(\mathcal Z\) are precisely the following data:
1. A scattered binary space \(K\subset X\) of some dimension \(b\le m\) such that \({\cal B}(K)\) is linear.
2. A binary bilinear pairing \(\ell:{\cal B}(K)\times K\to\mathbb F_2\) satisfying \(\ell(H,k(H))=1\) for every nonzero \(H\), where \(k(H)\) is the unique nonzero point of \(K\cap\ker H\).

The zero space is \(\{(u,H):H\in{\cal B}(K),\ u|_K=\ell(H,\cdot)\}\). The map \(H\mapsto\ell(H,\cdot)\) is necessarily invertible onto \(K^*\). In particular \(F\) is CCZ-equivalent to a permutation if and only if there are two scattered spaces \(K,K'\) of dimension \(m\) with disjoint associated projective point sets, both with linear \({\cal B}\) and both admitting the indicated pairings. A scattered \(K\) of dimension \(m\) gives a Baer subgeometry \(\operatorname{PG}(m-1,2)\subset\operatorname{PG}(m-1,4)\).

For \(m=5\) all ordered pairs of disjoint such projective subgeometries form one \(P\Gamma L(5,4)\) orbit, or two \(PGL(5,4)\) orbits. They can be represented with \(K=\mathbb F_{32}\) and \(K'=(\theta+\omega)\mathbb F_{32}\) inside \(\mathbb F_{1024}\), with \(\theta\) of degree five over \(\mathbb F_2\) and \(\omega^2+\omega+1=0\). This statement normalizes only the pair of subgeometries, not the supplied matrix space \(V\).

For any potential lift with \(b=m\), \(k:{\cal B}(K)\to K\) (adjoin \(k(0)=0\)) must have binary algebraic degree exactly \(m-1\). Moreover it cannot be linearly equivalent, under binary identifications of its domain and range with \(\mathbb F_{2^m}\), to any power permutation. For odd \(m\), there must also be at least \(2^{(m-1)/2}-1\) nonzero \(H\) in \({\cal B}(K)\) whose polar form \(q_H|_K\) has rank below \(m-1\). In particular the two restrictions each need at least three such deficient directions in the ten-bit case.

## 2. The Hermitian rank and radical identities

The polar map at nonzero \(a\) has \(H\)-coordinate \(\operatorname{Tr}_{4/2}(x^*Ha)\). The trace pairing is nondegenerate over \(\mathbb F_2\), so the APN rank \(2m-1\) is the binary rank of \(H\mapsto Ha\). Its kernel is a binary line. Hence every nonzero \(a\) lies in the radical of exactly one nonzero \(H\). Also \(F(a)\ne0\) for \(a\ne0\): otherwise the \(a\)-derivative of \(F\) is zero at \(0,a,\omega a,\omega^2 a\), since \(F\) is invariant under nonzero \(\mathbb F_4\)-scalars. The four points are distinct.

Here is a direct count that proves the rank assertion in every dimension for this model. Let \(a_k\) count nonzero \(H\in V\) of \(\mathbb F_4\)-corank \(k\). We have
\[
 \sum_k a_k=4^m-1,\qquad
 \sum_k(4^k-1)a_k=4^m-1,\qquad
 \sum_k(-2)^k a_k=0 .
\]
The first two follow from the dimension and the unique-radical property. For the last, the Walsh coefficient at zero of a rank-\(r\) Hermitian form is \(4^{m-r}(-2)^r\): diagonalize the form, and a nonzero Hermitian coordinate has sum \(1-3=-2\). Summing the coefficients over \(V\) gives \(4^m\), by orthogonality of the characters of \(V^*\) and \(F^{-1}(0)=\{0\}\); the zero form already contributes \(4^m\). Divide the remaining sum by \((-2)^m\). Combining the three identities gives
\[
                         \sum_k (4^k-2+(-2)^k)a_k=0.
\]
The coefficient vanishes at \(k=0,1\) and is strictly positive for every \(k\ge2\). Thus every nonzero singular \(H\) has rank \(m-1\), its radical is exactly one projective point, and the map from singular \(H\)'s to points is a bijection. This reproves the rank/radical property here without the Hermitian rank-code distribution; compare the canonical triplicate spectrum of [Budaghyan–Ivkovic–Kaleyski, Thm. 6](https://eprint.iacr.org/2021/1387.pdf).

## 3. Zero spaces and exact pair criterion

For nonzero \(H\) the Walsh support in \(X^*\) is exactly \((\ker H)^\perp\). The form and its polar term vanish along \(\ker H\), so the character sum cancels outside this annihilator, while the induced quadratic form on the quotient has nondegenerate polar form and hence a nowhere-zero Walsh transform. The latter follows also by squaring its Walsh sum and summing the polar character. In particular full-rank \(H\) cannot occur in a Walsh-zero projection.

Let \(U\subset\mathcal Z\) have binary dimension \(2m\), and \(B\) be its projection into \(V\) of dimension \(b\). Its kernel is \(K^\perp\subset X^*\), where \(\dim K=b\). Over each nonzero \(H\in B\) its slice is an affine \(K^\perp\)-coset disjoint from \((\ker H)^\perp\). This is equivalent to the representative functional not vanishing on \(K\cap\ker H\), since
\[
                  K^\perp+(\ker H)^\perp=(K\cap\ker H)^\perp.
\]
In particular \(K\) meets the \(2^b-1\) distinct radical lines of the nonzero \(H\)'s. It has exactly \(2^b-1\) nonzero vectors, so each intersection contributes exactly one and these exhaust \(K\setminus\{0\}\). This proves \(B={\cal B}(K)\) and the scattered property, equivalently \(K\cap\omega K=\{0\}\). The latter gives \(b\le m\). Because \(U\) is linear, its cosets give one linear map \(B\to X^*/K^\perp=K^*\); equivalently a bilinear \(\ell\). The condition is now the single linear equation \(\ell(H,k(H))=1\) per nonzero \(H\). Its kernel in \(B\) is zero, hence the map to \(K^*\) is invertible. The equations are sufficient by exactly the same annihilator relation. Over \(H=0\) all nonzero linear functionals have zero Walsh coefficient automatically.

The general criterion that a map is CCZ-equivalent to a permutation exactly when there are two complementary full-dimensional Walsh-zero spaces is due to [Canteaut–Perrin](https://doi.org/10.1016/j.ffa.2018.11.008). In brief, a projection of its graph onto \(2m\) prescribed coordinates is bijective if and only if its graph image distribution is uniform; character orthogonality means precisely that all nonzero characters in the corresponding \(2m\)-dual subspace have zero coefficient. Two complementary dual spaces are equivalent to an invertible linear coordinate change in the ambient graph space under which both projections are bijections.

If \(U,U'\) are complementary, their projections \(B,B'\) must span \(V\); the bound \(b\le m\) therefore forces \(b=b'=m\) and \(B\cap B'=\{0\}\), which gives disjoint projective radical sets. Conversely if those sets are disjoint, \(B\cap B'=\{0\}\) and \(K\cap K'=\{0\}\); since the latter spaces have dimension \(m\), \(K^\perp\cap (K')^\perp=\{0\}\). The resulting lifts are complementary for **any** allowed pair of slope choices. This proves the criterion. At rank \(m\), a binary basis of \(K\) is also an \(\mathbb F_4\)-basis because \(K\oplus\omega K=X\), so the projective set is precisely a Baer subgeometry.

The generic affine-support lift criterion in [Bellini, §6, Thm. 8](https://arxiv.org/html/2611.10269v1) already describes a bilinear condition on intersections of radicals and the input annihilator. Here the radical partition forces all those intersections to have dimension one, bounds all possible thicknesses, makes each lift invertible as a pairing, and eliminates a separate complementary-slope check. This is more restrictive than using just the count of non-bent components (see [Bénéteau et al.](https://arxiv.org/abs/2510.12008)).

## 4. The ten-bit Baer pair

For a fixed maximal \(K\) choose binary-coordinate vectors with \(X=K+\omega K\). Projective disjointness means a second maximal scattered \(K'\) avoids each of \(K,\omega K,\omega^2K\) except at zero. Being complementary to \(K\) it is a graph
\[
                    K'=\{T x+\omega x:x\in K\}.
\]
Avoiding the other two spaces is equivalent to invertibility of \(T\) and \(T+I\), respectively. For scattering, comparing this graph with its scalar multiple by \(\omega\) gives exactly the additional invertibility of \(T^2+T+I\): the multiple of \(T x+\omega x\) has coordinates \(x+\omega(T+I)x\), and membership gives \(T(T+I)x=x\). Thus the similarity class of \(T\) is constrained by having no irreducible characteristic factors of degree one or two.

The projective stabilizer of \(K\) is represented, modulo scalar, by \(GL_m(2)\); it acts on \(T\) by similarity. Indeed the images of the basis lines must be scalar multiples of a binary-coordinate basis, and preserving each basis-pair sum line forces all those scalars to agree. The same pair-sum argument shows that binary representatives of an individual Baer subgeometry differ by a single common \(\mathbb F_4^*\) scalar; see also [the Baer representative result](https://acta.hu/download.phtml?id=2727). Multiplying \(K'\) by \(\omega\) replaces \(T\) by \((T+I)^{-1}\). Field conjugation replaces it by \(T+I\).

If \(m=5\), avoidance of factors of degree one or two forces a single irreducible quintic. There are six such monic binary polynomials, each with roots a length-five Frobenius orbit in \(\mathbb F_{32}\setminus\mathbb F_2\), and its class of operators is a field multiplication operator. The two fractional transformations \(t\mapsto1/(t+1)\) and \(t\mapsto t+1\) generate \(S_3\) on the projective line. Its induced action on the six Frobenius orbits is free: if a nonidentity transformation sends a degree-five root to its \(2^j\)-power, iterate the transformation's order (two or three), which is coprime to five, to force \(j=0\). A fixed point of a nontrivial fractional transformation over \(\mathbb F_2\) has degree at most two. The order-three subgroup alone therefore has two orbits and the full group has one. This proves the stated \(PGL\) and \(P\Gamma L\) classifications. The second projective subgeometry, for fixed first one, has \(6\,|GL_5(2)|/(31\cdot 3)=645120\) possibilities: each conjugacy class has centralizer the nonzero field multiplications of order \(31\), and each projective set has three representative graphs. The two \(PGL\) orbits have equal size \(322560\). Identifying \(K\) with \(\mathbb F_{32}\) gives the stated subfield model. These are orbit restrictions on a potential permutation witness, not a conjugacy classification of \(V\).

## 5. Kernel map obstructions

**Degree.** For \(b=m\), the map \(k:B\to K\) obtained by adding \(k(0)=0\) is a permutation. If its degree is at most \(m-2\), then \(H\mapsto\ell(H,k(H))\) has degree at most \(m-1\), and cannot be the indicator of \(H\ne0\), of degree \(m\). Every coordinate of a permutation is balanced, so its degree is at most \(m-1\) for \(m\ge2\). Thus a lift requires degree exactly \(m-1\). Equivalently, \(\sum_{H\in B}H\otimes k(H)\ne0\) is necessary: applying the slope to the sum would give one. The tensor tests all degree-\((m-1)\) coefficients because \(\sum k(H)=0\).

**No monomial kernel.** Choose binary identifications \(B,K\simeq \mathbb F_{2^m}\), suppose \(k(t)=t^d\), and put \(M=2^m-1\). Any binary bilinear map into \(\mathbb F_{2^m}\) has a unique expansion \(\sum_{i,j=0}^{m-1}c_{ij}t^{2^i}x^{2^j}\) in the two linearized variables. This follows by applying the usual linearized-polynomial basis in each variable, or from polynomial uniqueness with degree less than \(2^m\) in each variable and the dimensions. Apply it to the binary-valued \(\ell\) (embedded in the larger field). On \(x=t^d\), the functions of \(t\ne0\) with distinct exponents modulo \(M\) are linearly independent by polynomial uniqueness. Achieving the constant one therefore requires one exponent \(2^i+d2^j\) to be zero modulo \(M\), so \(d=-2^h\bmod M\). Changing the binary range identification by a Frobenius power reduces to \(k(t)=t^{-1}\).

We show this inverse cannot itself arise from the Hermitian pencil with these radicals. A binary bilinear map vanishing on \((t,t^{-1})\) for all \(t\ne0\) is necessarily of the form \(L(tx)\) with \(L\) binary linear and \(L(1)=0\), coordinatewise if needed. Indeed the exponents \(2^i-2^j\bmod M\), \(i\ne j\), are distinct and nonzero: their binary strings are precisely the proper nonempty cyclic runs of ones from position \(j\) ending just before \(i\). Thus only diagonal terms in the two-variable expansion can survive. They are linearized terms in \(tx\), and the constant condition is \(L(1)=0\).

Choose the real coordinates of \(K\) in Section 4 and write \(H_t=P_t+\omega Q_t\), with \(P_t,Q_t\) binary matrices. Being Hermitian says \(Q_t^{\mathsf T}=Q_t\) and \(P_t+P_t^{\mathsf T}=Q_t\); the diagonal of \(Q_t\) is zero. Since \(H_t k(t)=0\), on \(x\in K\) the preceding argument gives \(P_t x=P(tx), Q_t x=Q(tx)\) with \(P(1)=Q(1)=0\), using the chosen field identification of \(K\). Symmetry of \(Q_t\) for the fixed real coordinate pairing implies
\[
                \langle Q(tx),1\rangle=\langle Q(t),x\rangle.
\]
Here \(1\) denotes the real vector representing the field identity; it does not require that the pairing be a field trace pairing. Taking \(t=1\) shows the functional \(y\mapsto\langle Q(y),1\rangle\) is zero, so the equality gives \(Q=0\). Now all \(P_t\) are symmetric and the same argument gives \(P=0\), a contradiction. The monomial obstruction applies to each candidate projection separately; it does not assume the entire vectorial map is a monomial.

**Odd \(m\): deficient restricted polars.** In the same real coordinates \(Q_t\) is the matrix of the polar form of \(q_{H_t}|_K\), by applying \(\operatorname{Tr}_{4/2}\) to its Hermitian pairing on binary vectors. It contains \(k(t)\) in its kernel. If a slope exists write \(\ell(H_t,x)=u_t^{\mathsf T}x\) with \(u_t\) linear in \(t\). For odd \(m\), the alternating matrix
\[
                    \widetilde Q_t=\begin{pmatrix}Q_t&u_t\\
                                                       u_t^{\mathsf T}&0\end{pmatrix}
\]
is nonsingular exactly when \(Q_t\) has rank \(m-1\), for \(t\ne0\): in the full-alternating-rank case \(u_t^{\mathsf T}k(t)=1\) pairs with the single radical; at smaller rank the border can increase rank by only two. Its Pfaffian \(p(t)\) is a binary polynomial of degree at most \((m+1)/2\), takes value zero at \(0\), and is the nonsingularity indicator (the squared Pfaffian is the determinant). Hence \(1+p(t)\) is nonzero and has at least \(2^{(m-1)/2}\) ones, by the minimum weight bound for a binary polynomial of degree \((m+1)/2\) on \(m\) variables. The bound follows by induction, splitting the last variable into two restrictions: unequal restrictions have difference of degree one less, whose support forces at least that many ones; equal restrictions each contribute their weight. Removing the zero parameter gives the claimed deficient count. The condition is intrinsic to the pair \(B,K\), not to the chosen coordinates.

## 6. Limits of the reduction

The family here is the canonical Hermitian case. The known doubly-even obstruction of [Budaghyan–Ivkovic–Kaleyski, Thm. 7](https://eprint.iacr.org/2021/1387.pdf) already excludes even \(m\) in greater generality. For odd \(m\) these new conditions reduce the exact test to two geometric projections and linear constraints, and exclude all low-degree, monomial, or insufficiently deficient candidate kernels. They do **not** establish that all remaining kernels are impossible, classify all Hermitian codes in dimension five, rule out APN permutations in ten bits in general, or construct one. The finite checker illustrates the rank, pair, exponent and Pfaffian identities; it is not a classification search.
