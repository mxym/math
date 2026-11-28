# The most affine derivatives outside completed Maiorana–McFarland

Let \(f:\mathbb F_2^{2n}\to\mathbb F_2\) be bent, meaning its Walsh transform has absolute value \(2^n\) everywhere. Define its affine-derivative space
\[
 L(f)=\{a:D_af\text{ is affine}\},\qquad
 D_af(x)=f(x+a)+f(x).
\]
This set includes zero; the number of nonzero affine derivative directions is \(2^{\dim L(f)}-1\). Extended affine (EA) equivalence allows an invertible affine change of input and addition of an affine output function. We use Dillon's criterion for the completed Maiorana–McFarland class \(\mathcal M^\#\): a bent function belongs to the class if and only if it has an \(n\)-dimensional \(\mathcal M\)-subspace, that is, a subspace \(J\) with \(D_aD_bf=0\) for all \(a,b\in J\).

**Theorem.** For \(n\ge4\), every bent \(f\notin\mathcal M^\#\) satisfies
\[
                            \dim L(f)\le 2n-6.                          \tag{1}
\]
At equality there are **exactly three EA classes in every dimension**. Each is the direct sum of a common number \(n-4\) of quadratic hyperbolic pairs and one of three quartic eight-variable cores. The three cores correspond to the three isomorphism classes of trees on five vertices. Each of the three classes is invariant under Walsh duality, up to EA equivalence.

There is a separate sharp bound at **maximum algebraic degree** \(n\): outside \(\mathcal M^\#\), \(\dim L(f)\le n-2\), with equality attainable for every \(n\ge4\). The same fixed six-dimensional quadratic space gives an exact counting formula at that boundary. In eight variables (both bounds coincide), there are \(29{,}711{,}465{,}384{,}509{,}440{,}000\) truth tables in the three extremal classes, split in the ratio \(1:12:12\). In ten variables the maximum-degree stratum with \(\dim L(f)=3\) consists of \(39{,}634{,}352{,}867{,}712{,}687{,}143{,}652{,}041{,}368{,}692{,}326{,}400\) truth tables, not a count of EA classes.

This is a classification of an extremal part, not all bent functions on eight or ten variables. The basic six-variable input is the classical classification and inclusion in \(\mathcal M^\#\) (see [Rothaus](https://doi.org/10.1016/0097-3165(76)90024-8), [Dillon](https://hdl.handle.net/1903/19629), and the explicit enumeration and \(\mathcal M\)-subspaces in [§5.5.1 of the Leuven thesis](https://cosicdatabase.esat.kuleuven.be/backend/publications/files/these/129)). The affine-derivative slope injection and its relation to the dual are also in [Carlet–Villa, §4](https://doi.org/10.1007/s10801-025-01415-5). Their bound for cubic-like functions is not a classification of the non-\(\mathcal M^\#\) extremum. For other constructions using restrictions and common \(\mathcal M\)-subspaces compare [Canteaut–Charpin](https://www.rocq.inria.fr/secret/Anne.Canteaut/Publications/Canteaut_Charpin03.pdf) and [Pasalic–Polujan–Kudin–Zhang, §5](https://arxiv.org/html/2304.13432v1). The argument below uses all affine derivative directions and reduces the equality orbit problem to alternating forms in four variables.

## 1. Split off the affine-derivative space

Write \(V=\mathbb F_2^{2n}\) and \(L=L(f)\). For \(a\in L\) write \(D_af(x)=b(a,x)+c(a)\) with \(b(a,\cdot)\) linear. The difference identity \(D_{a+a'}f(x)=D_a f(x+a')+D_{a'}f(x)\) shows that \(L\) is linear and \(b:L\to V^*\) is linear. A nonzero bent derivative is balanced; for example this follows by Fourier inversion of the squared Walsh magnitudes. Hence \(b\) is injective. On \(L\times L\) it is alternating and symmetric by \(D_aD_{a'}=D_{a'}D_a\) and \(D_aD_a=0\).

Let the alternating form on \(L\) have rank \(2s\) and radical \(R\) of dimension \(r\). Split off a nondegenerate \(2s\)-dimensional subspace \(W\le L\) and take \(V'=W^{\perp_b}\) using the functionals from \(W\). The direct sum \(V=W\oplus V'\) gives \(f(w+x)=f(x)+c(w)\) for \(x\in V'\). The quadratic refinement \(c\) on \(W\) is a nondegenerate quadratic, which after affine terms can be written as \(Q_s(w)=\sum_{i=1}^s w_{2i-1}w_{2i}\). This uses the identity
\(c(a+a')=c(a)+c(a')+b(a,a')\) on \(L\).

The map \(x\mapsto b(\cdot,x)|_R\) on \(V'\) is surjective onto \(R^*\) by the injection and choice of \(V'\), and its kernel contains \(R\). Choose complementary coordinates \(u\in R\), \(v\in R^*\), and \(z\in\mathbb F_2^{2m}\) with \(m=n-s-r\). On \(R\), \(c\) is linear and may be absorbed by an affine output term. In these coordinates the function is EA-equivalent to
\[
                  f(w,u,v,z)=Q_s(w)+u\cdot v+g_v(z).                    \tag{2}
\]
Indeed evaluating the derivative from each \(u\) directly gives this expression. Summing the Walsh transform first over \(u\) fixes \(v\) and contributes \(2^r\); the Walsh magnitude of \(Q_s\) is \(2^s\). Thus (2) is bent exactly when every \(g_v\) is bent in \(2m\) variables, including the zero-variable convention \(m=0\).

## 2. An exchange lemma for \(\mathcal M\)-subspaces

Every \(\mathcal M\)-subspace has dimension at most \(n\): the function is affine on each of its cosets, whereas Fourier expansion of the sum against the corresponding affine sign on a coset bounds its magnitude by \(2^n\). More explicitly, in a coset of dimension \(j\) Fourier orthogonality retains \(2^{2n-j}\) frequencies with weights of absolute value \(2^{j-2n}\), and each unnormalized Walsh coefficient has absolute value \(2^n\).

If \(J\) is an \(n\)-dimensional \(\mathcal M\)-subspace and \(a\in L\setminus J\), then \(b(a,\cdot)|_J\) cannot be zero, as otherwise \(J+\langle a\rangle\) would still be an \(\mathcal M\)-subspace. Replace \(J\) by \((J\cap\ker b(a,\cdot))+\langle a\rangle\), which is again such a subspace. Here the mixed second derivatives vanish by definition of the kernel, and all directions in the sum have zero second derivatives because the vanishing is stable under sums of directions by the difference identity. This exchange preserves any previously included subspace of \(L\) orthogonal to \(a\). In particular **any** isotropic subspace of \(L\) can be included in a new \(n\)-dimensional \(\mathcal M\)-subspace, whenever one existed.

Apply this to \(R\) together with a Lagrangian of \(Q_s\). A space containing these directions must have \(v=0\) in (2), and its \(w\)-projection lies in that Lagrangian, by the cross derivatives with the specified subspace. Its remaining quotient is a common \(m\)-dimensional \(\mathcal M\)-subspace of all \(g_v\) on the \(z\) coordinates. The converse follows just by joining these three parts. Thus
\[
 f\in\mathcal M^\#
   \quad\Longleftrightarrow\quad
 \text{the }g_v\text{ have a common }m\text{-dimensional }\mathcal M\text{-subspace}.       \tag{3}
\]
This also shows that appending or deleting the quadratic pairs in (2) does not change membership in the completed class.

When \(m=0\) or 1 the common subspace in (3) is automatic, since any line has zero second derivative of every Boolean function in its own direction. For \(m=2\), every \(g_v\) is quadratic by the bent degree bound, with a nonsingular alternating polar matrix. The next section shows that absence of a common plane requires at least four different polars, so \(r\ge2\). For \(m\ge3\) we have \(2m+r\ge6\), and at equality one would have \(m=3,r=0\), which gives a single six-variable bent function. This is inside \(\mathcal M^\#\) by the classical classification. Consequently outside the class,
\[
  \dim L = 2s+r=2n-2m-r\le2n-6,
\]
and equality forces \(m=2,r=2,s=n-4\).

At degree \(n\ge4\), (2) forces \(s=0\). Indeed, if \(m\ge2\), each \(g_v\) has degree in \(z\) at most \(m\) by the bent degree bound, so the combined degree is at most \(m+r=n-s\). If \(m=1\) the degree-two term on the \(z\) slice is the same for all \(v\), so the degree is at most \(\max(2,r+1)\). If \(m=0\) the corresponding bound is \(\max(2,r)\). In all three cases \(s>0\) prevents degree \(n\). Using \(m\ge2\) for the noncompleted class gives \(r=\dim L\le n-2\). We show sharpness and count equality in Section 5.

## 3. The four-dimensional polar geometry

Write \(\mathcal A\) for the six-dimensional space of alternating forms on \(\mathbb F_2^4\), with coordinates in order \(12,13,14,23,24,34\). On it the Pfaffian is the split quadratic form
\[
              q(A)=a_{12}a_{34}+a_{13}a_{24}+a_{14}a_{23}.
\]
The matrix \(A\) is nonsingular exactly when \(q(A)=1\). Write \(\beta\) for the polar form of \(q\), and let \(\star\) interchange opposite coordinate pairs, so \(\beta(A,\star B)\) is the ordinary coefficient dot product. A plane \(\langle z,z'\rangle\) is isotropic for \(A\) exactly when the dot product of \(A\) with \(z\wedge z'\) is zero. Nonzero decomposable two-vectors in four dimensions are precisely the nonzero zeros of the same Pfaffian polynomial (the rank-two alternating forms, in coordinate identification). As \(\star\) preserves \(q\), for a list of polar matrices of the \(g_v\), (3) becomes
\[
            f\notin\mathcal M^\#
              \quad\Longleftrightarrow\quad
            W_A^\perp \text{ has no nonzero }q\text{-zero},
       \qquad W_A=\operatorname{span}\{A_v\},                           \tag{4}
\]
where orthogonality uses \(\beta\). Every binary quadratic form in at least three variables has a nonzero zero: if the unit vectors in some three coordinates and all their pairwise sums have value one, their triple sum has value zero. Therefore (4) requires \(\dim W_A\ge4\), proving the assertion used in Section 2.

For \(r=2\) there are exactly four matrices. They must be independent and span a 4-space \(W_A\) whose orthogonal complement is an anisotropic plane. This is a nondegenerate complement, so \(W_A\) itself is nondegenerate of minus type: under the orthogonal splitting, the plane has three ones and one zero, while the ambient split six-space has 28 ones and 36 zeros. This gives exactly 10 ones among the 16 elements of \(W_A\), the minus type.

Model \(W_A\) by the even-weight subspace of \(\mathbb F_2^5\) with quadratic form \(x\mapsto\mathrm{wt}(x)/2\bmod2\). Its polar form is nondegenerate and it has the required 10 of norm one, the weight-two vectors. These can be viewed as edges of \(K_5\). The full orthogonal group on this minus 4-space acts exactly as \(S_5\): coordinate permutations act, and any automorphism of the norm-one vectors preserves whether the corresponding edges intersect (the polar form is their dot product). The five size-four cliques of pairwise intersecting edges are exactly the vertex stars, since a family of pairwise intersecting edges not sharing one vertex has at most the three edges of a triangle. This recovers the vertex permutation. Four weight-two vectors are independent precisely when their four edges form a tree on five vertices: a cycle gives a dependence, and a forest gives independent edge vectors by taking a leaf in each nonempty edge subset. There are three possible tree types.

We check that the use of the full orthogonal group on \(W_A\) is justified by input coordinate changes on the four \(z\)'s. The congruence action of \(\mathrm{GL}_4(2)\) on \(\mathcal A\) is faithful: on the exterior square, a kernel element fixes every two-plane, hence their line intersections and then every vector. It has order 20160 and index two in the orthogonal group of \(q\). The latter has order 40320, by counting ordered hyperbolic bases: in split dimensions six, four, two, choose the first nonzero singular vector in \(35,9,2\) ways, then its singular partner pairing to one in \(16,4,1\) ways. The latter count comes from pairing \(b\) with \(b+a\) in the affine set \(\beta(a,b)=1\), exactly one of which is singular.

For any nonsingular \(a\), the orthogonal symmetry \(s_a(x)=x+\beta(x,a)a\) is outside this index-two group. It suffices by congruence transitivity on nonsingular alternating forms to take \(a=e_{12}+e_{34}\). It sends the 3-space generated by \(e_{12},e_{13},e_{14}\) to the space generated by \(e_{34},e_{13},e_{14}\), which has no common linear factor in the exterior sense. A congruence preserves the condition of all vectors sharing one exterior factor, so this cannot be a congruence. By Witt's extension lemma for nondegenerate quadratic spaces, the full ambient orthogonal group is transitive on anisotropic planes. A symmetry along a nonsingular vector in such a plane changes the coset of \(\mathrm{GL}_4(2)\) while fixing the plane setwise and fixing its complement pointwise. Thus congruences are already transitive on the possible complementary planes and induce the whole orthogonal group on \(W_A\) (extend an isometry of \(W_A\) by identity on the plane and correct its coset if necessary).

## 4. Exact EA classes and duality at equality

In (2) with \(r=2,m=2\), write \(g_v(z)=Q_{A_v}(z)+b_v\cdot z+c_v\), taking the quadratic polynomials \(Q_{A_v}\) with no affine terms. We can eliminate all lower terms by EA changes. Translation \(z\mapsto z+t(v)\) for an affine vector function \(t(v)\) changes \(b_v\) by \(A_v t(v)\). The sum over the four \(v\)'s of these changes ranges over the whole \(z\)-dual space. Indeed its image is the sum of images of the three matrices
\[
            \sum_v A_v,\qquad A_{10}+A_{11},\qquad A_{01}+A_{11}.
\]
A vector orthogonal to every image would be in the common kernel of these symmetric matrices. This says that all four \(A_v\)'s take the same value on that vector. If it were nonzero, the independent three-dimensional space of their pairwise differences from \(A_{00}\) would consist entirely of singular matrices, since they all annihilate that vector. A nondegenerate 4-space (in particular \(W_A\)) cannot contain a totally singular 3-space: its polar orthogonal complement would have dimension one. This contradiction proves the asserted surjectivity.

Choose \(t(v)\) to make the sum of the remaining \(b_v\)'s zero. This makes \(b_v\) an affine function of \(v\) (its \(v_1v_2\) coefficient is zero), and such terms are removed by a linear change \(u\mapsto u+Bz\) and an affine output term. Similarly any array \(c_v\) has degree at most two in \(v\); the only quadratic \(v_1v_2\) is removed by an appropriate linear change of \(u\) by \(v\). So only the four polars remain.

Their equivalence under common congruence and reindexing is necessary even in the presence of the split quadratic part. To see this intrinsically, \(L(f)\), its radical \(R\), and the kernels of the derivative slopes are preserved under any EA change. Put \(K=\{x:b(a,x)=0\ \forall a\in L\}\). In the coordinates (2) we have \(K=\{w=v=0\}\), \(K\cap L=R\), \(L+K=\{v=0\}\). The polar of the restriction of \(f\) to a coset of \(K\) descends to \(K/R\), depends only on the coset modulo \(L+K\), and is \(A_v\). These assertions follow directly by restriction of (2), and affine output terms do not affect them. Thus the four polar matrices are an intrinsic family up to simultaneous congruence and affine permutation of the \(v\)'s. Every permutation of the four \(v\)'s is affine in two dimensions, and such a permutation, combined with a common \(z\) congruence, is sufficient for EA equivalence (adjust \(u\) contragrediently and normalize the slice affine terms by the preceding argument). Section 3 now shows there are exactly three classes.

For explicit representatives encode the six coefficients as a bit mask with bit 0 first in the listed order. In the order \(v=00,10,01,11\), the lists may be taken as follows:
\[
 \begin{array}{c|c}
  \text{tree}&(A_{00},A_{10},A_{01},A_{11})\\ \hline
  \text{star}&(14,18,29,60)\\
  \text{path}&(28,15,33,60)\\
  \text{one degree-three and one degree-two vertex}&(14,18,29,33).
 \end{array}
\]
The polar masks in each row have Pfaffian one and are independent, and their common orthogonal plane has nonzero masks \(12,22,26\), all of norm one. The pairwise polar-incidence graph of a row is the line graph of the stated tree. In each row the sum of the polars is nonzero, so the eight-variable core has degree four. Bentness and non-membership in \(\mathcal M^\#\) come from (2) and (4). Adding \(Q_s\) supplies occurrences at (1), since its \(2s\) directions and the two \(u\) directions are affine derivatives, and (1) forbids any more.

Under Walsh duality (2) exchanges the roles of the two \(r\)-variable coordinates and replaces each quadratic slice by its dual, and the standard \(Q_s\) is self-dual. The new polar of a quadratic slice is \(A_v^{-1}\) in dual coordinates. In dimension four the inverse of a nonsingular alternating matrix is the opposite-pair swap \(\star A_v\) (the inverse formula is the matrix of complementary pair coefficients divided by the Pfaffian). This is a \(q\)-isometry. On \(W_A\) any such isometry can be realized by a congruence: if needed compose it on the right with an orthogonal symmetry fixing \(W_A\) pointwise, as above. Hence the tree class is unchanged. Any lower affine terms in the new slices are removable by the same argument, proving EA invariance under duality.

## 5. Exact counts

For the absolute extremum put \(\ell=2n-6,\ s=n-4\). The number of choices for \(L\) is the binary Gaussian binomial \({2n\brack\ell}_2\). The number of alternating forms of rank \(2s\) on this \(L\) is
\({\ell\brack 2}_2|\mathrm{GL}(2s,2)|/|\mathrm{Sp}(2s,2)|\): choose the radical, then a nondegenerate form on the quotient. For each such form, choose the extension \(b:L\to V^*\). On the 2-dimensional radical choose an injection into the 6-dimensional annihilator of \(L\), in \(63\cdot62\) ways; on a complement there are \(2^{12s}\) choices of extension. These and only these are injective. Choose a quadratic refinement \(c\) on \(L\) in \(2^\ell\) ways, and fix a splitting as in Section 1 for each resulting datum. Distinct choices here can be recovered from a truth table, and the extremal bound ensures that no resulting noncompleted function has additional affine derivative directions. Each of the four chosen polar matrices then admits \(2^5\) independent affine terms per slice.

There are 56 anisotropic planes in the split six-space. For fixed \(a=e_{12}+e_{34}\) of norm one, a second element of norm one with \(\beta(a,b)=1\) has 12 choices: the opposite coordinates \(b_{12},b_{34}\) sum to one and contribute no product, leaving two split pairs with 6 norm-one possibilities. Congruence transitivity and the six ordered bases of each plane give \(28\cdot12/6=56\). On each complement the labeled tree counts are \(5\) stars, \(5!/2=60\) paths, and \(5\cdot4\cdot3=60\) trees with one degree-three and one degree-two vertex (choose those two vertices and the distinct additional neighbor of the degree-two vertex). Each tree gives \(4!\) ordered polar lists. Thus the full extremal count is
\[
 {2n\brack\ell}_2{\ell\brack2}_2
 \frac{|\mathrm{GL}(2s,2)|}{|\mathrm{Sp}(2s,2)|}\,(63\cdot62)\,
  2^{12s+\ell+20}\cdot168000,
\]
with the three class sizes in the ratio \(1:12:12\). The trivial groups in dimension zero have order one.

At degree \(n\) with \(\dim L=n-2=r\), the normal form has \(s=0,m=2\). Given an ordered list of \(k=2^r\) polar matrices, the coefficient of the product of all \(v\) variables in each quadratic \(z\)-coefficient is the corresponding entry of \(\sum_v A_v\). Hence one requires a nonzero sum in addition to (4). For sharpness any four independent matrices from one extremal row suffice: assign three to three distinct \(v\)'s, and the fourth to all other \(v\)'s. There are an odd number \(k-3\) of the fourth at every \(n\ge4\), so the sum is nonzero. The bound \(r\le n-2\) ensures no further affine derivative directions in these examples.

For clarity the count for general \(r\) can be expressed on just the subspaces of \(\mathcal A\). For \(U\le\mathcal A\) put \(S_U=\{a\in U:q(a)=1\}\) and
\[
 M_k(U)=|S_U|^k-\frac1{|U|}\sum_{\chi\in U^*}
                \left(\sum_{a\in S_U}(-1)^{\chi(a)}\right)^k .
\]
The subtracted term counts the zero-sum tuples by character orthogonality. Obtain \(J_k(U)\), the tuples spanning exactly \(U\), by
\(J_k(U)=M_k(U)-\sum_{T<U}J_k(T)\). Then the number of valid ordered polar lists is
\(\sum_{U:\,U^\perp\text{ is anisotropic}} J_k(U)\), including a zero-dimensional complement. Count the remaining truth table data by choosing \(L\), an injection from \(L\) into its annihilator, \(r\) bits of derivative constants, and \(5k\) bits of slice affine terms. This gives the multiplier
\[
           {2n\brack r}_2\,\prod_{j=0}^{r-1}(2^{2n-r}-2^j)\,2^{r+5k}.
\]
For \(n=5\) the valid polar list counts by span dimension four, five, six are \(4{,}812{,}192{,}000,\ 95{,}218{,}744{,}320,\ 257{,}709{,}957{,}120\); these give the ten-variable number in the statement. The companion checker enumerates the 2825 binary subspaces of dimension at most six in this fixed ambient space, and separately tests the three explicit Walsh and derivative representatives and their stabilized versions. The classification is of Boolean functions as finite mathematical objects; no application to any particular cryptographic scheme is asserted.
