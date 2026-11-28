# The largest number of maximal M-subspaces for maximum-degree bent functions

For a Boolean bent function on \(2m\) variables of maximum algebraic degree \(m\), the number of \(m\)-dimensional subspaces on whose cosets the function is always affine is at most \(2^{m+1}-1\). We characterize equality and localize all multiple-subspace cases using the highest-degree exterior form of the function. This proves the maximum-degree case of the fixed-degree extremal question of Pasalic–Polujan–Kudin–Zhang, and includes *all* degree-\(m\) bent functions, not just ones already given in Maiorana–McFarland form. We also count labeled extremizers and classify their EA types in dimensions eight and ten. The other degrees and a full classification of *all* bent functions in those dimensions are not addressed.

## 1. Notation and statements

Let \(V=\mathbb F_2^{2m}\), \(m\ge3\), and let \(f:V\to\mathbb F_2\) be bent (all unnormalized Walsh coefficients have absolute value \(2^m\)). We assume its algebraic degree is \(m\). Write \(D_af(v)=f(v+a)+f(v)\). An M-subspace is a linear subspace \(U\) such that \(D_aD_b f\equiv0\) for all \(a,b\in U\). Equivalently, \(f\) is affine on each coset of \(U\). An \(m\)-dimensional M-subspace characterizes membership in the completed Maiorana–McFarland class, and has largest possible dimension: summing Walsh over an affine-direction subspace of dimension greater than \(m\) would make all coefficients divisible by a larger power of two.

The top square-free monomials of \(f\) identify with \(\Omega\in\bigwedge^m V^*\), with the same coefficients. This is an intrinsic tensor, equivariant under invertible affine changes of variables (translations have no effect). Indeed when substituting linear variables in square-free monomials, their highest square-free terms are determinants in characteristic two; any collision of indices reduces the Boolean degree. Put
\[
K=\{\lambda\in V^*:\lambda\wedge\Omega=0\},\qquad
I=\{v\in V:\iota_v\Omega=0\}.
\]
Here \(\iota_v\) is exterior contraction. The highest possible degree-\((m-2)\) part of \(D_aD_b f\) is \(\iota_b\iota_a\Omega\). One sees this by extracting the terms in which exactly two distinct factors in a square-free monomial are replaced by the two directional constants. Lower-degree terms cannot contribute. Thus every M-subspace is pairwise contraction-zero for \(\Omega\). The criterion is necessary, not in general sufficient.

**Theorem.** If \(f\) has two or more \(m\)-dimensional M-subspaces, then its top form is of one of the following types.

1. **Decomposable:** \(\Omega=\lambda_1\wedge\cdots\wedge\lambda_m\ne0\). The \(m\)-space \(I\) is intrinsic. If \(I\) is M, express \(f(i,z)=i\cdot\pi(z)+h(z)\) in complementary coordinates, where \(\pi\) is a permutation. The number of \(m\)-dimensional M-subspaces is exactly \(2^{k+1}-1\), where \(k\) is the dimension of the linear-structure space \(\{s:D_s\pi\text{ is constant}\}\). If \(I\) is not M, there are at most nine \(m\)-dimensional M-subspaces. Section 4 gives an exact criterion for listing them, including the zero and one possibilities.
2. **Rank-four core:** \(\dim K=m-2\) and \(\dim I=m-2\). All \(m\)-dimensional M-subspaces lie between \(I\) and \(K^\perp:=\{v:K(v)=0\}\), and can be found by checking the 15 Lagrangian planes in the intrinsic four-dimensional symplectic quotient \(K^\perp/I\). In a multiple-subspace case their number is exactly 5 for \(m=3\); is either 3 or 5 for \(m=4\); and is 2, 3 or 5 for every \(m\ge5\). All listed possibilities occur.

In particular at most \(2^{m+1}-1\) subspaces are possible, with equality if and only if in suitable linear coordinates \(f(i,z)=i\cdot\pi(z)+h(z)\) with \(\pi\) an affine permutation and \(\deg h=m\). For instance \(i\cdot z+z_1\cdots z_m\) attains equality. The corresponding maxima in eight and ten variables are 31 and 63. The maximizers form one EA class in eight variables and three in ten variables.

## 2. A pair of M-subspaces forces the top form

Suppose \(U_1,U_2\) are distinct \(m\)-dimensional M-subspaces with intersection dimension \(t\). Use coordinates \((i,x,y,z)\) of dimensions \((t,m-t,m-t,t)\) so that \(U_1\) is the \(i,x\) coordinate subspace and \(U_2\) the \(i,y\) coordinate subspace. The square-free monomials can contain at most one member of either of these variable groups. So in these coordinates
\[
 f(i,x,y,z)=i\cdot a(z)+x^{\mathsf T} B(z)y+x\cdot b(z)+y\cdot c(z)+h(z).
\tag{1}
\]
Conversely this form makes the two original subspaces M. Bentness is equivalent to \(a\) being a permutation and every \(B(z)\) invertible: group the variables \((i,x)\) as affine directions. Their slope as a function of the complement \((y,z)\) is \((a(z), B(z)y+b(z))\). A Boolean function \(f(u,v)=u\cdot\pi(v)+h_0(v)\) with equal group dimensions is bent exactly when \(\pi\) is a permutation. In fact the normalized residual Walsh at fixed frequency on \(u\) has all absolute values 1; Parseval on \(v\) shows each fiber has size one. The converse is direct summation. For this slope, bijectivity implies invertibility on each fixed \(z\), then requires distinct \(a(z)\).

Degree in (1) is at most \(t+2\), so \(t\ge m-2\). For \(t=m-1\), \(B(z)=1\) since it is an invertible scalar over \(\mathbb F_2\); the components of the permutation \(a\) have degree at most \(t-1\) since \(t\ge2\) and they are balanced. At degree \(m\) only the \(x b(z), y c(z)\) terms can contribute, and \(\Omega\) is the full \(z\)-volume form wedged with a nonzero linear combination of \(x^*,y^*\). For \(t=m-2\), only the \(B\) term contributes, with matrix \(S=\sum_z B(z)\ne0\) in the top form. Thus the residual 2-form on the \((x,y)\) four-space has block matrix \(\left(\begin{smallmatrix}0&S\\S^{\mathsf T}&0\end{smallmatrix}\right)\). Rank one of the \(2\times2\) matrix \(S\) makes the top form decomposable, and rank two gives a rank-four core.

For clarity about the intrinsic description, any independent basis of \(K\) is a common wedge factor of \(\Omega\), as is seen by using this basis as initial coordinate covectors. If \(\dim K=m\), \(\Omega\) is decomposable. If \(\dim K=t=m-2\), write \(\Omega=\alpha\wedge\omega\) where \(\alpha\) is the volume on those \(t\) coordinates and \(\omega\) is a 2-form on \(V_0=K^\perp\), extended in any complementary coordinates. The radical \(I\) is exactly the radical of \(\omega\) on \(V_0\): contraction by a direction outside \(V_0\) has a nonzero part of bidegree \((t-1,2)\) in the two coordinate groups, which cannot be canceled. A rank-two \(\omega\) would be decomposable and enlarge \(K\). In the other direction, for rank at least four the only covector in \(V_0^*\) whose wedge with \(\omega\) vanishes is zero. This follows in a symplectic basis: for each coefficient of a covector, wedge with a symplectic pair disjoint from its coordinate, or any pair for a radical-coordinate coefficient. These distinct three-coordinate components recover the coefficients without cancellation. Consequently the rank-four case indeed has the indicated dimensions.

## 3. The rank-four core and the exact 5/3/2 counts

Use the preceding coordinates \(V_0\), with \(\omega\) of rank \(2r\ge4\). For a pairwise contraction-zero \(m\)-plane \(U\), its projection to \(V/V_0\) has rank at most one. Otherwise the double contraction through two independent projected directions has a nonzero component of bidegree \((t-2,2)\); if \(t=1\) the rank upper bound is automatic. If this projection has rank one, pair a direction with nonzero projection with any \(v\in U\cap V_0\). Its double contraction in bidegree \((t-1,1)\) forces \(\iota_v\omega=0\). But \(\dim(U\cap V_0)=m-1\) exceeds \(\dim I=m+2-2r\). Hence \(U\subset V_0\). The quotient \(V_0/I\) is symplectic of dimension \(2r\), so
\[
m=\dim U\le \dim I+r=m+2-r.
\]
In particular rank at least six rules out every \(m\)-dimensional M-subspace when \(\dim K=m-2\). At rank four, equality forces \(I\subset U\) and \(U/I\) a Lagrangian plane. In dimension four over \(\mathbb F_2\), there are 15 such planes: each of 15 nonzero vectors is in 3 planes (use its perpendicular 3-space modulo the line), and each plane contains 3 such vectors.

Now assume a pair exists and use (1) with \(t=m-2\); the \(i\)-space is exactly \(I\). On \(V_0\) (directions with \(z=0\)) the full second derivatives are the alternating forms on the \(x,y\) quotient
\[
\omega_z((x,y),(x',y'))=x^{\mathsf T}B(z)y'+(x')^{\mathsf T}B(z)y .
\tag{2}
\]
Thus the tests reduce exactly to common Lagrangian planes for the support of the matrix family \(B(z)\). The group of six invertible \(2\times2\) binary matrices has two parity classes from its faithful action on three nonzero vectors. The sum of the three matrices in either class is zero: the even ones are \(I,R,R^2\) with \(R\) of order three and minimal polynomial \(X^2+X+1\); the odd ones form a coset. Our support contains two distinct members of the same parity, since otherwise the sum over the even number \(2^t\) of positions is either zero or a sum of two matrices of opposite parity, which is singular (their quotient is an involution fixing a nonzero vector). Normalize the same-parity pair to \(I,R\) via invertible changes of coordinates on \(X,Y\), with
\[
 R=\begin{pmatrix}0&1\\1&1\end{pmatrix}.
\]
Indeed first left-multiply by the first inverse, then conjugate the order-three quotient to this matrix; both have the same irreducible characteristic polynomial. The original same parity class then maps to the even class.

There are just five planes common to \(\omega_I,\omega_R\). Besides the coordinate \(X,Y\), they must be graphs of invertible maps \(y=Fx\). To see this, if a plane meets \(X\) in a nonzero vector \(x\) but is not \(X\), an independent member with \(y\ne0\) would force \(x\) orthogonal to the independent pair \(y,Ry\). For a plane meeting \(Y\) use \(R^{\mathsf T}\) in the same argument. A graph is common exactly when \(F\) and \(RF\) are symmetric. The six matrices give the following exhaustive rule (check the two off-diagonal entries):
\[
\begin{array}{c|c}
\text{further matrix }B & \text{admissible graphs, among }I,R,R^2\\\hline
 I,R,R^2 & I,R,R^2\\
\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)&I\\
\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)&R\\
\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)&R^2
\end{array}
\]
For \(B=I,R\) themselves their common set of graphs is exactly the three displayed even matrices: the three odd candidate graphs fail symmetry of \(F\) or \(RF\). Therefore zero, one, or at least two distinct opposite-class matrices in the support give totals 5, 3, or 2, respectively. When \(t=1\) there are two sites, so invertibility of the sum requires the same-class pair and the count is 5. When \(t=2\), two opposite-class matrices would require support size four and one copy of each matrix, two from each parity. Their sum is the sum of the two missing matrices of opposite parity, singular, so 2 is impossible.

Conversely take the same-class pair \(I,R\) with positive odd multiplicities, and take \(j\in\{0,1,2\}\) distinct opposite-class matrices with multiplicity two each, allocating all remaining sites to \(I\). This has total \(2^t\) when \(2^t\ge2+2j\) and has invertible sum \(I+R\). Take \(a(z)=z\), \(b=c=h=0\) in (1). These are bent and realize all stated counts.

## 4. The decomposable sector and equality

Let \(\Omega\) be decomposable, so \(I\) is an \(m\)-space and the induced form on \(V/I\) is a volume form. Two projected independent vectors contract this volume nontrivially. Every \(m\)-dimensional M-subspace is consequently \(I\) itself or meets \(I\) in a hyperplane, projecting to a line in \(V/I\).

If \(I\) is M, express \(f(i,z)=i\cdot\pi(z)+h(z)\); the permutation condition is from §2. A further M-space is generated by a hyperplane \(H\subset I\) and a lift \(v=(a,s)\) with \(s\ne0\). The mixed derivatives along \((u,0)\), \(u\in H\), and \(v\) vanish precisely when \(D_s\pi\) takes values in the line annihilating \(H\). Since \(\pi\) is injective, \(D_s\pi\) never vanishes. Over \(\mathbb F_2\) the derivative is thus a nonzero constant and \(H\) is its unique annihilator. Both lifts modulo \(H\) work and give distinct subspaces. This criterion suffices, since it tests all basis-coordinate pairs: on each coset absence of all pair-coordinate second derivatives means no degree-two or higher monomial. The directions of constant derivatives form a linear subspace under addition (use \(D_{s+s'}\pi(v)=D_s\pi(v)+D_{s'}\pi(v+s)\)); hence the count is \(1+2(2^k-1)\). It reaches \(2^{m+1}-1\) exactly if \(k=m\), equivalently \(\pi\) is affine.

If \(I\) is not M, first look for hyperplanes \(H\subset I\) which are M for \(f\). If any exists, the restriction on each \(I\)-coset has degree at most two in \(I\)-coordinates: it is affine in the \(H\)-coordinates at each of the two values of the remaining coordinate. So if one of these restrictions has higher degree, there are no hyperplane candidates. Otherwise form their alternating polar forms, at least one of which is nonzero. A hyperplane isotropic for such a form requires that form have rank at most two: a rank-\(2r\) alternating form in dimension \(m\) has maximal isotropic dimension \(m-r\). At rank two the hyperplane contains the radical and is the inverse image of one of the three lines of the nondegenerate quotient. Thus choose one nonzero polar form: it gives at most three candidates \(H\); retain those isotropic for every polar form. This procedure identifies *all* \(H\) which are M.

For such \(H\), use a linear complement \(J\) to \(H\) in \(V\), and write \(f(u,w)=u\cdot A(w)+b(w)\) for \(u\in H\), \(w\in J\). The \(m\)-dimensional M-spaces containing \(H\) are precisely the \(H+\langle w\rangle\) for nonzero periods \(w\) of \(A\). Indeed the mixed derivatives read \(u'\cdot D_w A\) for all \(u'\in H\). The single nonzero member of \(I\cap J\) is not a period, since otherwise \(I\) itself is M. By summing Walsh over \(H\), the Fourier transform of \(\mathbf1_{A^{-1}(a)}(-1)^b\), on \(J\), has absolute value two at every frequency for every \(a\). Parseval gives exactly four points in each fiber. Since fibers are unions of cosets of the period space, it has dimension at most two, hence at most three nonzero periods. This proves the bound nine and the exact listing procedure (no duplicate across distinct \(H\) since \(U\cap I=H\)). This uses only the size part of the known almost Maiorana–McFarland fiber characterization.

For \(m\ge3\), the bound \(2^{m+1}-1\) is strictly greater than one, five, or nine. The pair localization and counts above therefore force an extremizer to be in the decomposable case with \(I\) itself M and \(\pi\) affine. The given degree then means \(\deg h=m\). Conversely this form always has a decomposable top form and attains the claimed count. The argument handles arbitrary bent input, without assuming an M-subspace exists in advance.

## 5. Exact labeled count and EA types of maximizers

For each \(m\)-plane \(I\subset V\), fix a basis and complement once, and independently choose an affine permutation \(\pi\) of the complement and a degree-\(m\) \(h\). There are \(2^m|\operatorname{GL}(m,2)|\) choices of permutation and \(2^{2^m-1}\) choices of \(h\) (one fixed top coefficient). These choices give distinct functions for a fixed \(I\); different \(I\)'s also give distinct functions, because each \(I\) is the intrinsic radical of the top form. Thus the labeled number is
\[
 {2m\brack m}_2\,2^m|\operatorname{GL}(m,2)|\,2^{2^m-1},
\]
where the Gaussian binomial counts the \(m\)-planes.

For EA equivalence (invertible affine input transformation and addition of an affine output function), normalize \(\pi(z)=z\) by a change of \(i\) coordinates and an affine output correction. An input map between two such normalized maximizers must preserve the intrinsic \(i\)-space. Its general form is
\[
 (i,z)\longmapsto (A i+Tz+a,Cz+b),\qquad A,C\ \text{invertible}.
\]
Comparing coefficients of \(i\cdot z\) gives \(A^{\mathsf T}C=I\). The remainder created by the \(i\cdot z\) term at \(i=0\) is of degree at most two. Conversely every quadratic addition in \(z\) is permitted: choose \(T^{\mathsf T}C\) to realize its degree-two coefficients, and absorb affine coefficients in an output correction, including the linear term in \(i\) from \(b\). Thus \(f_h\) and \(f_{h'}\) are EA-equivalent if and only if
\[
 h'(z)= h(Cz+b)+q(z)\quad\text{for some }C\in\operatorname{GL}(m,2),\ b\in\mathbb F_2^m,\ \deg q\le2 .
\tag{3}
\]

For \(m\ge4\), let \(\delta_0(z)=\prod_{j=1}^m(1+z_j)\), the indicator of zero. By a unique translation of \(h\) its degree-\((m-1)\) coefficients can be made to agree with those of \(\delta_0\): the coefficient with variable \(j\) missing changes by exactly the \(j\)th translation coordinate, from the unique degree-\(m\) monomial. In these normalized representatives \(h=\delta_0+g\), \(\deg g\le m-2\). The \(\delta_0\) term is invariant under linear substitutions. A nonzero translation in (3) would create a nonzero degree-\((m-1)\) difference, and neither \(g\) nor \(q\) can cancel this. So the remaining action is linear substitution on \(g\) modulo degree at most two.

For \(m=4\) this leaves one class, represented by \(i\cdot z+\delta_0(z)\). For \(m=5\) it leaves the orbits of \(\bigwedge^3(\mathbb F_2^5)^*\) under \(\operatorname{GL}(5,2)\). Duality via the volume form (every nonzero determinant over \(\mathbb F_2\) is one) identifies these with alternating bivectors in \(\bigwedge^2\mathbb F_2^5\), whose orbits are precisely by rank, \(0,2,4\), by the usual alternating-form basis reduction. Representatives are \(i\cdot z+\delta_0(z)+g(z)\) with \(g=0,\ z_1z_2z_3,\ z_1(z_2z_3+z_4z_5)\), respectively. This is an EA classification of the maximizers only.

## 6. Scope and prior work

[Pasalic, Polujan, Kudin and Zhang, *Design and analysis of bent functions using M-subspaces*, arXiv:2304.13432, §6 item 1](https://arxiv.org/pdf/2304.13432) ask for the maximum and extremizers within their Maiorana–McFarland class at a prescribed degree \(d>2\), and mention the candidate \(x\cdot y\) plus a degree-\(d\) monomial. The theorem settles \(d=m\) for all \(m\ge3\); it gives no conclusion for \(2<d<m\). Their Proposition 2.1 gives a sufficient linear-structure construction for an additional M-subspace; here the exterior obstruction proves exhaustion in the decomposable sector when its intrinsic radical is M, with both lifts counted. [Kudin, Pasalic, Polujan, Zhang and Zhao, *Almost Maiorana–McFarland bent functions*, arXiv:2508.14265](https://arxiv.org/abs/2508.14265) already characterize the four-point fibers in the representation used near the end; our use is only a short period-count consequence after top-form localization. [Langevin and Polujan, *Some classification results on Maiorana–McFarland bent functions*](https://langevin.univ-tln.fr/recherche/slides/Maiorana-bfa2024.pdf) give an earlier computational classification of the eight-variable completed class. The dimension-eight extremizer is not claimed as a new EA class; the point here is the uniform extremal proof and its equality criterion. The new structural and counting statements concern these abstract unkeyed Boolean functions, not ciphers or security of an implementation.

See the standard-library verifier for exact finite checks, including by direct truth-table derivatives, independent of the top-form criterion itself.
