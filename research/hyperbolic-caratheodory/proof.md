# A two-frequency counterexample to the hyperbolic Carathéodory conjecture

**Yongxian Zhang** · AI-assisted research draft. Independent peer review and formal verification are pending. No claim of priority is made.

## 1. Two old questions

Ovsienko and Tabachnikov conjectured that the two functions
$$
            F=f_{uuu}+f_u,\qquad G=f_{vvv}+f_v                       \tag{1}
$$
have at least eight common zeros for a smooth real function $f$ on the $2\pi$-periodic two-torus. They also conjectured a lower bound of eight quadratic points on closed hyperbolic surfaces in real projective three-space. See [their 2006 preprint, equation (1.2) and page 4](https://arxiv.org/pdf/math/0611630#page=4) and [their 2007 paper, page 180](https://ovsienko.perso.math.cnrs.fr/Publis/Hyperbolic.pdf#page=3).

Freitas and Garcia [*Inflection points on hyperbolic tori of* $S^3$, 2018](https://doi.org/10.1093/qmath/hax058), Theorem 2, already constructed an embedded torus **in the sphere** with no double inflections. Their Section 6 asks whether $h_{xxx}+4h_x$ and $h_{yyy}+4h_y$ can have disjoint zero sets on the $2\pi$-periodic torus, and whether generically they must intersect at least four times. The projective embedding below is checked directly. An embedded surface in $S^3$ need not have embedded image under the antipodal quotient.

**Result.** Both systems can have no common zero, stably under perturbation. There exist closed real analytic embedded hyperbolic tori in $\mathbb{RP}^3$, arbitrarily close to the standard hyperboloid, with **zero** quadratic points. They can be taken generic in the sense of [Ovsienko and Tabachnikov, Definition 2.3](https://arxiv.org/pdf/math/0611630#page=6). This concerns projective quadratic points. The classical umbilic problem for convex surfaces is separate.

## 2. The two frequencies

Put
$$
       \theta=u-2v,\qquad f(u,v)=\sin(2\theta)+\cos\theta.
$$
The first harmonic of $\theta$ is killed by the $u$ operator alone. Direct differentiation gives
$$
       F=-6\cos(2\theta),\qquad G=60\cos(2\theta)-6\sin\theta.        \tag{2}
$$
At every zero of $F$ one has $|\sin\theta|=1/\sqrt2$, so $G\ne0$. Quantitatively,
$$
                         \max(|F|,|G|)\ge 3/11 .                    \tag{3}
$$
Indeed if $|\cos(2\theta)|\ge1/2$ then $|F|\ge3$. Otherwise $|\sin\theta|>1/2$ and $|G+10F|>3$.

For Freitas and Garcia's question use $h(x,y)=f(2x,2y)$. Their two expressions are $8F(2x,2y)$ and $8G(2x,2y)$. Thus both systems remain free of common zeros under all sufficiently small $C^3$ perturbations. In particular neither positive lower bound holds generically. Our $f$ has bidegree $(2,4)$, outside the bidegree $(2,2)$ quartic calculations of Ovsienko and Tabachnikov. For the full bidegree $(2,2)$ space the answer changes. The [companion note](second-harmonics.md) proves that eight distinct common zeros are necessary and sufficient for the minimum in that space.

## 3. An explicit embedded torus

We give an independent geometric verification, including a concrete parameter range. For $t\in\mathbb R$ put
$$
 a(t)=(\cos(t/2),\sin(t/2))^T,\qquad
 a^\perp(t)=(-\sin(t/2),\cos(t/2))^T.
$$
View $\mathbb{RP}^3$ as lines in the space of real $2\times2$ matrices. For each
$0<|\epsilon|\le 10^{-10}$ use the projective class of
$$
 Y_\epsilon(u,v)=a(u)a(v)^T+
      \frac{\epsilon f(u,v)}4\,a^\perp(u)a^\perp(v)^T.              \tag{4}
$$
This is the normal perturbation in [Ovsienko and Tabachnikov, equation (3.3)](https://arxiv.org/pdf/math/0611630#page=14). Shifting either argument by $2\pi$ changes the sign of the whole matrix, giving a well-defined analytic map on the torus. Its top left and right singular lines are precisely the lines of $a(u),a(v)$ since $|\epsilon f/4|<1$. These two lines recover the torus coordinates smoothly, because their singular value is simple. They give a smooth left inverse in a neighborhood of the image, proving that (4) is an embedding. At $\epsilon=0$ it is the rank-one quadric.

### Uniform local coordinates

At any base point $(u_0,v_0)$ rotate the two orthonormal bases to $a(u_0),a^\perp(u_0)$ and $a(v_0),a^\perp(v_0)$. Put
$$
 x=\tan((u-u_0)/2),\quad y=\tan((v-v_0)/2),\quad
 h=\frac{\epsilon}{4} f(u_0+2\arctan x,v_0+2\arctan y).
$$
Dividing the lift by the two local half-angle cosine factors, and listing matrix entries by columns, gives
$$
     Y=(Y_0,Y_1,Y_2,Y_3)=(1+hxy,\ x-hy,\ y-hx,\ xy+h).             \tag{5}
$$
All subsequent jets are taken at $x=y=0$. For any scalar jet use the sum of absolute coefficients through total degree three, denoted $\|\cdot\|_J$. This is submultiplicative for truncated multiplication. The increment of $\theta$ has norm at most $2+4+2/3+4/3=8$. Taylor expansion at $\theta_0=u_0-2v_0$ gives
$$
 \|h\|_J\le\frac{|\epsilon|}{4}
             \sum_{j=0}^3\frac{16^j+8^j}{j!}
           <250|\epsilon|=:\eta .
$$
Each coordinate of $Y$ differs from its undeformed monomial by at most $\eta$ in this norm.

### Hyperbolicity

Let $Y_{[2]}$ be the homogeneous degree-two part of the tuple (5). The quadratic form
$$
        \det\big(Y(0),Y_x(0),Y_y(0),Y_{[2]}(x,y)\big)
$$
represents the second fundamental form up to a nonzero factor. Indeed the first three vectors span the projective tangent plane, and the determinant measures the degree-two displacement normal to that plane. At $\epsilon=0$ the form is $xy$. Each of the four columns, evaluated at $(x,y)=(1,\pm1)$ for the last column, changes in vector $\ell^1$ norm by at most $4\eta$. By multilinearity and the determinant bound by the product of column norms, the values at these two directions change by at most $(1+4\eta)^4-1<1/2$. Thus the form takes both signs at every point. The torus is everywhere nondegenerate and hyperbolic.

## 4. No projective quadratic points

At a quadratic point the third-order surface jet agrees with a quadric smooth at that point. In particular the defining homogeneous quadratic polynomial must vanish through degree three on (5). There are ten quadratic monomials in the four lift coordinates and ten jet coefficients of degrees zero to three in two variables. The square of the tangent-plane equation always lies in the kernel of this evaluation map, since the tangent plane has contact of order at least two. A quadric smooth at the point would give a second, independent kernel element. It will suffice to show rank at least nine.

Consider the nine columns given by the jets of
$$
 Y_0^2,\ Y_0Y_1,\ Y_0Y_2,\ Y_1Y_2,\ Y_1^2,\ Y_2^2,\
 Y_1Y_3,\ Y_2Y_3,\ Y_0Y_3-Y_1Y_2 .
$$
Take the rows of their coefficients on
$$
                 1,\ x,\ y,\ xy,\ x^2,\ y^2,\ x^2y,\ xy^2
$$
and add one further row, either $x^3$ or $y^3$. Write the two resulting determinants as $D_x,D_y$. At $\epsilon=0$ the first eight columns are the first eight coordinate vectors. Exactly, by (5),
$$
                 Y_0Y_3-Y_1Y_2=h(1+x^2)(1+y^2).
$$
The last column has $x^3$ and $y^3$ coefficients $\epsilon F/3$ and $\epsilon G/3$ at the base point. For example the coefficient of $x^3$ in
$(1+x^2) f(u_0+2\arctan x,v_0)$ is
$(-2/3+2)f_u+(8/6)f_{uuu}=4F/3$.

Each of the first eight columns differs from its undeformed value by at most $2\eta+\eta^2\le3\eta$ in $\ell^1$ norm. The last column has norm at most $4\eta$. In either determinant, collect the multilinear terms in which at least one of the first eight columns is changed. Thus
$$
 \max\left(\left|D_x-\frac{\epsilon F}3\right|,
           \left|D_y-\frac{\epsilon G}3\right|\right)
 \le 4\eta\big((1+3\eta)^8-1\big)\le192\eta^2<|\epsilon|/11 .       \tag{6}
$$
The penultimate bound follows from $(1+3\eta)^7<2$ and the mean value theorem. The last follows from $192\cdot250^2\cdot10^{-10}<1/11$. By (3) at least one determinant is nonzero at every base point. The only vanishing quadratic jet comes from a multiple of the square of the tangent plane. This excludes quadratic points on the whole embedded torus. $\square$

## 5. The generic conditions

We also verify the regularity of the two separate zero sets in the definition of general position. In the affine chart of (5) put $\xi=Y_1/Y_0$, $\zeta=Y_2/Y_0$, $z=Y_3/Y_0$. Then
$$
      z-\xi\zeta=\frac{h(1+x^2)(1+y^2)}{(1+hxy)^2}.
$$
The map $(x,y)\mapsto(\xi,\zeta)$ fixes the origin and at $\epsilon=0$ is the identity. Inverting near the origin gives the graph
$$
 z=\xi\zeta+\frac{\epsilon}{4}(1+\xi^2)(1+\zeta^2)
 f(u_0+2\arctan\xi,v_0+2\arctan\zeta)+O(\epsilon^2).
$$
This expansion holds for its third jet with one derivative in the base point, uniformly by smooth parameter dependence and compactness. Subtracting the affine tangent term leaves its second and third derivatives unchanged. The two null directions of the second derivative can be chosen smoothly as $(1,O(\epsilon))$ and $(O(\epsilon),1)$, uniformly with their first base derivatives, since the undeformed form is $xy$. The pure third derivatives on these directions are $2\epsilon F+O(\epsilon^2)$ and $2\epsilon G+O(\epsilon^2)$ in $C^1$ of the base. The undeformed graph has zero third derivative, so the changes of directions affect only the remainders. These are the two cubic coefficients in asymptotic coordinates up to nonvanishing factors, by taking those null vectors as the two linear coordinate directions and normalizing the mixed quadratic coefficient.

Each of $F,G$ has regular zeros. For $F$ this follows at once from (2). For $G$ the derivative in $\theta$ is $-6\cos\theta(40\sin\theta+1)$, and neither factor vanishes at a zero of $G$. Regular zeros persist under small $C^1$ perturbations on a compact manifold. It follows that for all sufficiently small nonzero $\epsilon$ each of the two cubic coefficients has a smooth embedded zero set. They do not meet by (6), so the conditions at intersections are vacuous. The explicit range in Sections 3–4 is for embedding, hyperbolicity and absence of quadratic points. This last regularity argument needs only sufficiently small nonzero parameters.

## Scope and reproducibility

The [exact checker](verify.py) differentiates the two Fourier modes, verifies the linear terms of the two minors on a full basis of third jets and checks the rational constants in the estimates. It does not substitute for the projective-geometric argument.

The previous spherical counterexamples in [Freitas and Garcia](https://doi.org/10.1093/qmath/hax058) are important prior work. The conclusions here specifically include their separate analytic question in Section 6 and an embedding in projective space verified using the two leading singular lines. The distinction between examples in the sphere and the projective formulation also appears in [Craizer and Garcia, introduction](https://arxiv.org/pdf/1711.10743#page=1). A limited December 2026 literature and citation search did not identify an earlier resolution of both the periodic system and the embedded projective case. No priority conclusion follows from a negative search.
