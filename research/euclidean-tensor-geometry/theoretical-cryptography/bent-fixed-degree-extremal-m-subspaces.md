# Exact fixed-degree M-subspace extremum for all Boolean bent functions

Let \(m\ge3\) and \(3\le d\le m\). Among all Boolean bent functions of algebraic degree \(d\) in \(2m\) variables, the maximum number of \(m\)-dimensional M-subspaces is
\[
\boxed{\displaystyle
 \left(\prod_{j=1}^{m-d}(2^j+1)\right)
 \bigl[1+(2^d-1)2^{m-d+1}\bigr].}
\tag{1}
\]
The extremizers, up to extended-affine equivalence, are precisely
\[
 f(x,y)=x\cdot y+g(y_1,\ldots,y_d),\qquad \deg g=d.
\tag{2}
\]
Thus the dot product plus one degree-\(d\) monomial attains the bound, but some degrees have multiple inequivalent extremizers. This answers the fixed-degree extremal question of Pasalic–Polujan–Kudin–Zhang, arXiv:2304.13432, §6 item 1, including both parts (value and extremizers); it applies to every bent function, not only to its stated Maiorana–McFarland family. It does not classify all Boolean bent functions.

The argument uses two different advantages of the leading exterior form. If it vanishes on contraction by an entire maximal M-subspace, it bounds the possible projections of the others. If not, every maximal M-subspace is charged to many high-degree derivative directions; via bent duality, each such direction gives a common fixed subspace in the dual. This second argument includes leading permutations and needs no named construction of the original bent function.

## 1. Affine directions, dual subspaces and a local extension bound

Work over \(\mathbb F_2\). A Boolean \(f\) on \(V=\mathbb F_2^{2m}\) is bent when its unnormalized Walsh coefficients on \(V^*\) have absolute value \(2^m\). A linear subspace \(U\) is an M-subspace if \(D_aD_bf\equiv0\) for all \(a,b\in U\), equivalently if the restriction to every coset of \(U\) is affine. It is enough to test the second derivatives along pairs of basis directions of \(U\), by considering the square-free polynomial on each coset. The greatest possible dimension of an M-subspace is \(m\): Walsh summation over an affine-direction space of dimension \(r\) makes every Walsh coefficient divisible by \(2^r\).

Write \(L_j=\prod_{i=1}^j(2^i+1)\) for \(j\ge0\) (empty product one). We need the following uniform local bound:
\[
 \#\{U:\ \dim U=m,\ U\text{ M},\ B\subseteq U\}\ \le L_{m-r}
 \quad (r=\dim B\le m).
\tag{3}
\]
If \(B\) is not itself M the count is zero. Otherwise for each \(r\)-dimensional M-subspace \(B\), in linear split coordinates write \(f(x,y)=x\cdot A(y)+h(y)\) with \(x\) in \(B\) and \(y\) in a complement. Summing over \(x\) shows that for each slope label \(\alpha\), the Fourier transform of the signed fiber \(\mathbf 1_{A^{-1}(\alpha)}(-1)^h\) has all absolute values \(2^{m-r}\). By Parseval all fibers have exactly \(2^{2(m-r)}\) points. A direction in the complement extends \(B\) to an M-subspace if and only if it is a period of \(A\): all mixed derivatives in that direction against \(B\) are precisely its slope differences. Since fibers are unions of cosets of the period subspace, there are at most \(2^{2(m-r)}-1\) nonzero extending directions. Iterate through dimensions \(r,r+1,\ldots,m\). Each resulting \(m\)-plane is counted \(\prod_{i=r}^{m-1}(2^{m-i}-1)\) times, the number of flags in that plane starting at \(B\). Dividing the product of extension bounds by this same product gives (3). For an \(m\)-plane itself the empty products give one.

For \(r=m\) the fiber count also shows \(A=\pi\) is bijective. Define the bent dual \(f^*\) by \(W_f(\lambda)=2^m(-1)^{f^*(\lambda)}\); dualizing twice gives back \(f\) by Fourier inversion. For \(f(x,y)=x\cdot \pi(y)+h(y)\), summing over \(x\) gives
\[
 f^*(\alpha,\beta)=h(\pi^{-1}(\alpha))+\beta\cdot\pi^{-1}(\alpha).
\]
Thus \(U\mapsto U^\circ\), the annihilator in the dual space, is an involutive correspondence between the \(m\)-dimensional M-subspaces of \(f\) and \(f^*\). In particular, if \(P_a=\{b:D_bD_a f=0\}\) is the period subspace of the derivative \(D_af\), every \(m\)-dimensional M-subspace of \(f\) containing \(a\) maps to an \(m\)-dimensional M-subspace of \(f^*\) containing \(P_a^\circ\). Consequently, if \(p_a=\operatorname{codim} P_a\),
\[
 \#\{U:\ \dim U=m,\ U\text{ M},\ a\in U\}
 \le
 \begin{cases}
 L_{m-p_a},&p_a\le m,\\
 0,&p_a>m .
 \end{cases}
\tag{4}
\]
Use (3) whether or not the fixed annihilator itself is M. Nothing is assumed about the degree of \(f^*\).

## 2. Leading exterior forms and the high-direction incidence argument

The highest-degree square-free part of a Boolean function of degree \(d\) defines an alternating form \(\Omega\in\bigwedge^d V^*\): simply send each square-free monomial to the wedge of its coordinate covectors. This rule is equivariant under linear changes because the degree-\(d\) square-free coefficients of a substituted product are determinants over \(\mathbb F_2\). The degree-\((d-1)\) part of \(D_a f\) is \(\iota_a\Omega\), and similarly the degree-\((d-2)\) part of \(D_aD_b f\) is \(\iota_b\iota_a\Omega\).

Let \(R=\operatorname{rad}\Omega=\{a:\iota_a\Omega=0\}\), \(k=\dim R\), and call \(a\notin R\) high. Then \(D_a f\) has degree exactly \(d-1\). It is balanced, because the Fourier transform of the autocorrelation of \((-1)^f\) is the constant squared Walsh magnitude. It descends to the \(p_a\)-dimensional quotient by its period subspace. A balanced Boolean function on \(p_a\ge2\) variables cannot have degree \(p_a\), since the coefficient of the full monomial is the parity of its weight and a balanced weight \(2^{p_a-1}\) is even. Thus \(p_a\ge d\). If \(\iota_a\Omega\) is nondecomposable, it needs at least \(d+1\) essential coordinates: a nonzero \((d-1)\)-form is decomposable on any space of dimension \(d-1\) or \(d\), and its essential coordinate number is its radical codimension. So in that case \(p_a\ge d+1\).

We briefly give the exterior fact needed for the count. For a nondecomposable \(\Omega\), at least \(2^{2m-2}\) vectors \(a\) have a nondecomposable contraction. First, some nondecomposable contraction must exist. Otherwise the linear image of \(a\mapsto\iota_a\Omega\) is a subspace consisting of decomposable \((d-1)\)-forms and zero. The classification of such linear subspaces places all supports either over a common \((d-2)\)-plane or inside one \(d\)-plane of covectors ([Ghorpade–Patil–Pillai, Theorem 6](https://arxiv.org/abs/0710.5161)). In the first case a fixed covector \(\lambda\) divides every contraction. Contracting with the dual basis vector to \(\lambda\) first shows \(\Omega\) has no terms using \(\lambda\), and then the other coordinate contractions force \(\Omega=0\). In the second case \(\Omega\) itself uses only that \(d\)-plane: every vector annihilating it contracts all \(\iota_a\Omega\) to zero, hence already contracts \(\Omega\) to zero. This would make \(\Omega\) decomposable. Now take a quadratic Plücker equation nonzero on one nondecomposable contraction. Pulling it back along the linear contraction map yields a nonzero Boolean polynomial of degree at most two. Its support has size at least \(2^{2m-2}\): fixing all variables outside a highest-degree monomial preserves the coefficient of that monomial, so at least one point of the remaining cube is nonzero. Wherever that equation is nonzero, the contraction is nondecomposable.

Put \(s=m-d\). Suppose **no** \(m\)-dimensional M-subspace lies in \(R\). Each such M-plane contains at least \(2^{m-1}\) high vectors. By (4), each high vector belongs to at most \(L_s\) such planes.

- If \(\Omega\) is decomposable, \(k=2m-d\). Counting incidences with high vectors gives at most \(L_s(2^{m+1}-2^{s+1})\) planes. This is (1) minus \(L_s\).
- If \(\Omega\) is nondecomposable, on at least a quarter of all vectors the stronger bound is \(L_{s-1}\) for \(s\ge1\), and zero for \(s=0\). For \(s\ge1\), \(L_{s-1}/L_s=1/(2^s+1)\le1/3\). Even dropping the contribution subtracted for low directions, incidences give at most \(\tfrac56 2^{m+1} L_s\) planes. This is strictly below (1), since \(d\ge3\) and \(2^{m+1}-2^{s+1}\ge\tfrac78 2^{m+1}\).

This proves the strict gap whenever no suitable low-degree chart exists.

## 3. When a maximal M-subspace lies in the radical

In this case use that subspace for \(x\) in \(f(x,y)=x\cdot\pi(y)+h(y)\). Since its directions annihilate the highest form, no degree-\(d\) monomial uses an \(x\) variable. Hence \(\deg\pi\le d-2\) and \(\deg h=d\).

We state and briefly prove the counting inequality that bounds all projections in this chart. For \(\omega\ne0\) of degree \(d\) on an \(n\)-space over \(\mathbb F_2\), put \(u=n-d\). The number of \(w\)-planes on which every double contraction vanishes is at most
\[
 {u\brack w}_2+\frac{2^n-2^u}{2^{w-1}}{u\brack w-1}_2.
\tag{5}
\]
Here \(1\le w\le n\); Gaussian binomials with inadmissible index are zero. A decomposable \(\omega\) attains (5) simultaneously, with equality possible for a nondecomposable form only at \(w=1\) or when the displayed bound is zero. Indeed the planes contained in the radical account for at most the first term. Every other plane can be charged to at least \(2^{w-1}\) nonradical vectors \(a\) it contains; for fixed \(a\) it lies in the radical of \(\iota_a\omega\), of dimension at most \(u+1\). If \(\omega\) is nondecomposable, the previous quarter-of-directions lemma reduces that dimension to \(u-1\) on at least a quarter of the vectors. For \(w\ge2\), \({u-2\brack w-1}_2\le\frac14{u\brack w-1}_2\) by the Gaussian product formula. The resulting loss, at least \(3/16\) of \(2^n{u\brack w-1}_2\) in the incidence numerator, exceeds \(2^u{u\brack w-1}_2\) if this coefficient is positive. This proves the strict assertion; a nondecomposable form requires \(u\ge2\). For a decomposable form the projection of the plane to the quotient by the radical has dimension at most one, and each step of the incidence count is then exact. See the [companion exterior note](fixed-degree-bent-exterior-count.md) for the analogous all-finite-field argument.

For an \(m\)-dimensional M-space \(U\), project to \(W\) in \(y\)-space and let \(H=U\cap\{y=0\}\). Writing \(w=\dim W\) gives \(\dim H=m-w\). The second derivative along lifts \((x_a,a),(x_b,b)\) of \(a,b\in W\) is
\[
 x\cdot D_aD_b\pi(y)+x_a\cdot D_b\pi(y+a)+x_b\cdot D_a\pi(y+b)+D_aD_b h(y).
\tag{6}
\]
It vanishes only if \(\pi\) is affine on every \(W\)-coset. Mixed derivatives against \(H\) show \(D_a\pi(y)\in H^\perp\); on a fixed \(W\)-coset the direction map \(A_y:a\mapsto D_a\pi(y)\) is linear and injective by bijectivity of \(\pi\). Thus \(A_0\) is an isomorphism \(W\to H^\perp\), and \(H\) is uniquely specified by \(W\). Candidate lifts form graphs of linear maps \(T:W\to X/H\). Comparing any two valid lifts at \(y=0\) shows that their difference defines a symmetric bilinear form \((a,b)\mapsto T(a)\cdot A_0(b)\). Therefore there are at most \(2^{w(w+1)/2}\) lifts for each allowed \(W\).

The two slope-derivative terms of (6) have degree at most \(d-3\) in \(y\), so \(W\) must be double-contraction-null for the degree-\(d\) top form of \(h\). Bound its number at each \(w\) by (5). For the model (2), every \(W\) projecting in the first \(d\) variables to dimension at most one attains exactly \(2^{w(w+1)/2}\) lifts, because the second derivative of \(g\) along these directions vanishes and the remaining lift equation is symmetry. Thus the bound is sharp. Equality in (5) for the lift count at every dimension first forces the top form to be decomposable (strictness at \(w=2\) if it is not). Equality at all one-dimensional \(W\) forces every \(D_a\pi\) to take values in a fixed line and to be nonzero, hence to be constant; this is exactly affine \(\pi\); then normalize to \(\pi(y)=y\). For a decomposable top form supported on the first \(d\) variables, every plane with a direction \(a\) in their common kernel is permitted by (5). Equality at all two-dimensional \(W\) forces each \(D_aD_b h\) for such \(a\) and arbitrary \(b\) to be constant, by (6) with affine slope. Therefore \(D_a h\) is affine for \(a\) in that kernel. In adapted coordinates no monomial of degree at least three uses any of the remaining \(m-d\) variables. Conversely this condition gives exact equality; quadratic terms of \(h\) only shift the affine equation prescribing the alternating part of the lift. Such quadratic terms can be absorbed into \(x\) by a linear shear and an affine output.

The exact value at the model is simple in split symplectic coordinates. Let \(R_0\) be the kernel of projection to the first \(d\) coordinates of \(y\). In the alternating form of \(x\cdot y\), \(R_0\) is coisotropic (its orthogonal lies in it), and the \(m\)-dimensional M-subspaces in (2) are exactly the Lagrangians whose image in \(V/R_0\) has dimension at most one. There are \(L_s\) Lagrangians in \(R_0\) by reduction through \(R_0^\perp\). The inverse image of each nonzero line in \(V/R_0\) is coisotropic of one larger dimension and contains \(L_{s+1}\) Lagrangians. Subtract the \(L_s\) common in \(R_0\) from each family; the remainder stays disjoint across the \(2^d-1\) lines. Thus the exact answer is \(L_s+(2^d-1)(L_{s+1}-L_s)\), proving (1). The familiar value \(L_j\) for Lagrangians in a \(2j\)-space follows by counting incidences of a nonzero vector in a Lagrangian and reducing by its line, starting with \(L_0=1\).

## 4. Equality data independent of the chosen coordinates

For any extremizer the top radical \(R\) is intrinsic, of codimension \(d\). Equivalently the function is a quadratic with nondegenerate alternating part \(B\) plus a degree-\(d\) function of the quotient \(V/R\); \(R\) is coisotropic for \(B\). In the forward direction this follows from (2) and the symplectic block description; in the reverse direction choose a symplectic basis containing a basis of \(R^\perp\). Adding a quadratic of the quotient to \(B\)'s quadratic representative preserves both nondegeneracy and coisotropy: after comparison with \(R\) any possible radical vector must be in \(R^\perp\subset R\), where the added alternating form vanishes.

The number of labeled functions attaining (1) is
\[
 \frac{|\operatorname{GL}(2m,2)|}{|\operatorname{Sp}(2m,2)|}
 \left(\prod_{i=0}^{d-1}\frac{2^{2m-i}-2^i}{2^d-2^i}\right)
 2^{\,2m+1+\sum_{j=3}^{d-1}{d\choose j}}.
\tag{7}
\]
For each \(B\), the middle factor counts possible \(R^\perp\) by building an ordered isotropic basis and dividing by the number of bases of a \(d\)-space. Fix coordinates on \(V/R\) for each \(R\), then choose the unique representative of the higher-degree term with no monomials of degree at most two. It has one fixed degree-\(d\) coefficient and freely chosen other high coefficients. For fixed \(R\) this separates the high term uniquely from the quadratic; the latter still has \(2^{2m+1}\) choices of affine part for each \(B\). Distinct \(R\) cannot give the same function, by its top radical. This gives (7) without duplicating choices of lower quotient terms.

The EA types of the extremizers depend on \(d\) alone, not on \(m\). In (2), \(g,g'\) give equivalent functions if and only if \(g'(z)=g(Cz+b)+q(z)\) on \(\mathbb F_2^d\), with \(C\) invertible and \(\deg q\le2\). Necessity follows by passing an affine equivalence to the intrinsic quotient and subtracting the two quadratic parts. Sufficiency follows by lifting the change of coordinates to the \(d\) corresponding symplectic pairs (affine output terms are available) and adding a quadratic via a shear. Thus \(d=3\) has one class. For \(d\ge4\) translate \(g\) to make its degree-\((d-1)\) coefficients match the indicator \(\delta_0\) of zero; this is uniquely possible because each of those coefficients changes by the corresponding translation bit from the unique full monomial. Subtract \(\delta_0\), fixed by linear substitutions. Between these normalized representatives no nonzero translation is allowed, since it changes a degree-\((d-1)\) coefficient. For \(d=4\) this gives one class; for \(d=5\) the remaining cubics modulo quadratics are the three orbits of \(\bigwedge^3(\mathbb F_2^5)^*\), dual to alternating bivectors of ranks \(0,2,4\). For example the eight-variable numbers for \(d=3,4\) are \(87,31\), and the ten-variable numbers for \(d=3,4,5\) are \(855,183,63\), respectively.

## 5. Relation to prior work and verification

- [Pasalic–Polujan–Kudin–Zhang, *Design and analysis of bent functions using M-subspaces*, §6 item 1](https://arxiv.org/pdf/2304.13432) ask for the number and extremizers at fixed degree \(d>2\) in their Maiorana–McFarland class, and propose the monomial addition from experiments. Equations (1)–(2) prove the conjectured optimality and give the equality set; no class-membership hypothesis is needed. Regardless of an affine-equivalence convention for the input class, the extremizers have representatives directly in it. This is not a full EA classification of bent functions.
- The quadratic maximum without a prescribed degree goes back to [Kolomeec, *On a property of quadratic Boolean functions*](https://www.mathnet.ru/eng/mvk119); see also [Polujan's dissertation, Proposition 1.38](https://opendata.uni-halle.de/bitstream/1981185920/38199/1/Polujan_Alexandr_Dissertation_2021.pdf). The unconditioned \(L_m\) bound and the standard MM dual formula are not novelty claims. Here the local bound (3) is applied through the dual annihilator of a derivative's period subspace and combined with its degree loss. This makes the fixed-degree estimate strict outside the low-slope chart.
- [Bykov–Kolomeets, *On the closest bent functions to a given Maiorana–McFarland function*, 2025, §5.2](https://math-sobolev.ru/sites/math-sobolev.ru/files/2026-02/32-3-5.pdf) study a related but different count, including the dot product plus monomial. Affineness on one affine plane and affineness on **every** translate of a direction plane differ for nonquadratic functions. Their closest-function count is not asserted here; this theorem counts the simultaneous affine directions exactly.
- The preceding [maximum-degree note](maximum-degree-bent-m-subspaces.md) already proves \(d=m\) by a different pair-of-subspaces argument and includes finer nonextremal geometry in that case. The [companion exterior note](fixed-degree-bent-exterior-count.md) establishes the restricted low-slope case and the independent finite-geometry estimate. The new ingredient here is the local dual bound and the complete case without a low-slope presentation.
- The standard-library checker tests dual and incidence bounds by direct truth-table differences, the extremal model counts, and the labeled-count combinatorics for small cases. These finite examples are independent of the general proofs and concern only abstract unkeyed Boolean functions.
