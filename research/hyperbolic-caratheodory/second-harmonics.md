# The sharp bound for all second harmonics

**Yongxian Zhang** · AI-assisted research draft. Independent peer review and formal verification are pending. No priority claim is made.

[Ovsienko and Tabachnikov, Sections 4–5](https://arxiv.org/pdf/math/0611630#page=17) identify the second-harmonic space in their linearized treatment of quartics. They prove partial estimates for two subspaces and give an eight-point example. Here we obtain the sharp lower bound on the full space, including singular zero sets.

**Theorem.** Let $f$ be any real trigonometric polynomial on $(\mathbb R/2\pi\mathbb Z)^2$ supported in $[-2,2]^2$. Then
$$
             F=f_{uuu}+f_u,\qquad G=f_{vvv}+f_v
$$
have at least eight **distinct** common zeros. No genericity assumption is needed.

This statement concerns the linearized system. It does not give a lower bound for arbitrary nonlinear quartic deformations. The [companion note](proof.md) exhibits a polynomial supported in $[-2,2]\times[-4,4]$ with no common zeros.

## 1. A counting principle

A continuous map $H:\mathbb R^2\to\mathbb R^2$ satisfying
$$
              H(X+Lk)=H(X)+Nk\quad(k\in\mathbb Z^2)
$$
for $L>0$ and a nonsingular integer matrix $N$ sends at least $|\det N|$ distinct classes modulo $L\mathbb Z^2$ to integer vectors.

Indeed, $P(X)=H(X)-NX/L$ is bounded and periodic. For any prescribed $m\in\mathbb Z^2$ the map $X\mapsto L N^{-1}(m-P(X))$ sends a sufficiently large closed ball into itself. Brouwer's fixed point theorem gives $H(X)=m$. Distinct classes of $m$ modulo $N\mathbb Z^2$ require distinct classes of $X$. The lattice index is $|\det N|$. This counts distinct points even when the map is singular at a preimage.

## 2. The reduction to three winding cases

Write
$$
      F=\operatorname{Re}(e^{2iu}A(v)),\qquad
      G=\operatorname{Re}(e^{2iv}B(u)),\qquad
      A(v)=\sum_{j=-2}^2 A_j e^{ijv},\quad B(u)=\sum_{j=-2}^2 B_j e^{iju}.
$$
The differential operators kill modes $0,\pm1$ in the differentiated variable. With $c_{jk}$ the Fourier coefficients of $f$, we have $A_j=-12i c_{2j}$ and $B_j=-12i c_{j2}$. Reality gives the two corner identities
$$
              A_2=B_2,\qquad B_{-2}=-\overline{A_{-2}}.             \tag{1}
$$
If either $A$ or $B$ vanishes identically, there are infinitely many common zeros. Suppose from now on both are nonzero polynomials.

Use a continuous argument $\phi_A(v)$ **modulo $\pi$**, lifted to the real line. This extends across every real zero of $A$ by removing the real power of $v-v_0$ there. Define
$$
          a=\frac{\phi_A(v+2\pi)-\phi_A(v)}{2\pi},
$$
and similarly $b$ for $B$. For the ordinary polynomial $P_A(z)=\sum_{j=-2}^2 A_jz^{j+2}$, let $I$ and $U$ be the numbers of roots inside and on the unit circle, counted with multiplicity. Then
$$
                      a=I+U/2-2.
$$
Indeed, interior roots contribute one turn and exterior roots none. A unit root contributes half a turn since $e^{iv}-e^{i\nu}=2i e^{i(v+\nu)/2}\sin((v-\nu)/2)$. Thus $2a,2b$ are integers in $[-4,4]$.

Apply Section 1 with $L=2\pi$ to
$$
      H(u,v)=\frac1\pi\big(2u+\phi_A(v)-\pi/2,\
                               2v+\phi_B(u)-\pi/2\big),\qquad
      N=\begin{pmatrix}4&2a\\2b&4\end{pmatrix}.
$$
Every integral value gives a common zero. This remains true when one of the coefficients vanishes. We are done if $16-4ab\ge8$. The only remaining possibilities, up to exchanging $u,v$ and reflecting $v\mapsto-v$, are
$$
                  (a,b)=(2,2),\quad(2,3/2),\quad(3/2,3/2).
$$
Reflection negates both winding numbers, as it replaces $A(v)$ by $A(-v)$ and $B(u)$ by $-\overline{B(u)}$.

In all three cases the ordinary polynomials have degree four, all roots in the closed disk and at most one unit root each, necessarily simple. Their leading coefficients agree by (1). Put $A_2=B_2=\rho e^{i\alpha}$ with $\rho>0$. Write
$$
 \begin{aligned}
    A(v)&=\rho e^{i\alpha} e^{2iv}\prod_{j=1}^4(1-r_j e^{-iv}),\\
    B(u)&=\rho e^{i\alpha} e^{2iu}\prod_{j=1}^4(1-s_j e^{-iu}).
 \end{aligned}
$$

## 3. Four pairs of graphs with equal integrals

Let $p(v)$ be the sum of the four principal arguments of $1-r_j e^{-iv}$, and $q(u)$ the corresponding sum for $B$. Each summand has mean zero by symmetry about $\arg r_j$ (and is zero for $r_j=0$). Its derivative away from zeros is
$$
 \frac{d}{dv}\arg(1-r e^{-iv})
      =-\frac12+\frac{1-|r|^2}{2|1-r e^{-iv}|^2}.
$$
A unit root produces a single upward jump of $\pi$ at its argument. Thus $p',q'>-2$ on their smooth intervals, with the same strict inequalities for the one-sided limits. In particular the lifted arguments of $A,B$ modulo $\pi$ have strictly positive derivative, including at a unit root.

Work in the cylinder with coordinates $v\bmod 2\pi$ and $t=u+v\in\mathbb R$. It projects onto the original torus by taking $u=t-v\bmod 2\pi$. For $k=0,1,2,3$ put
$$
               C_k=\frac{\pi}{4}-\frac{\alpha}{2}+\frac{k\pi}{2}.
$$
Consider the curves
$$
    \mathcal A_k:\ t=C_k-p(v)/2,\qquad
    \mathcal B_k:\ t=C_k-q(u)/2,\qquad u=t-v\pmod{2\pi}.
$$
For each curve fill in the jump, if any, with the entire segment between the one-sided values at fixed $v$ or fixed $u$, respectively. Each segment has length $\pi/2$ in $t$. All projected points of $\mathcal A_k$ satisfy $F=0$, since either $A(v)=0$ or $2t+\alpha+p(v)=\pi/2+k\pi$. Likewise $\mathcal B_k$ projects into $G=0$.

Change cylinder coordinates to $t$ and $w=u-v=t-2v\bmod 4\pi$. Each $\mathcal A_k$ is a continuous graph of $t$ over this $w$-circle. Indeed, increasing $v$ through one period makes $w$ decrease strictly by $4\pi$, with derivative $-2-p'/2<-1$ and a strictly decreasing passage along the inserted segment. Similarly $\mathcal B_k$ is a continuous graph since along it $w=2u-t$ increases by $4\pi$ with derivative $2+q'/2>1$ and increases on the inserted segment.

For the first graph, over its closed traversal,
$$
            \oint (t-C_k)\,dw
            =\oint (t-C_k)\,dt-2\oint(t-C_k)\,dv=0.
$$
The first term integrates an exact differential and the second vanishes by the mean of $p$. The inserted segment contributes nothing to the $dv$ term. The second graph gives zero as well using $dw=2du-dt$ and the mean of $q$. Thus the two continuous graphs over $w$ have equal means. They coincide or their difference takes both signs. Either way they meet in at least two distinct points.

Projection to the torus is injective on each $\mathcal A_k$, since its possible $t$ values at fixed $v$ lie in an interval of length at most $\pi/2$. For different labels $k$, the projected $\mathcal A_k$ are disjoint except when $A(v)=0$, where the intervals tile the $t$-circle and adjacent labels share only their common endpoint. The same holds for the $\mathcal B_k$ at fixed $u$.

Consequently our four pairs yield at least eight distinct common zeros unless **both** polynomials have a unit root and two matched pairs project to the same point there. The last case requires one more argument.

## 4. Ruling out a seven-point coincidence

Translate the two unit roots to $v=u=0$. This preserves (1) and the counting argument, with the common leading coefficient rotated by the same phase in both polynomials. In particular the matched labels at the origin are shifted by the same cyclic change. Equivalently one may make this translation before Section 3 whenever both roots exist.

Suppose there are fewer than eight distinct common zeros. Then $(a,b)=(3/2,3/2)$ and the two pairs of adjacent labels at the origin must agree as unordered sets. The lower endpoints of the two $t$ intervals through that vertex must therefore have the same label, because the two labels occur in increasing cyclic order for both families. In formulas, for some $k$,
$$
        C_k-p(0+)/2\equiv C_k-q(0+)/2\equiv0\pmod{2\pi}.
$$
Here the lower endpoint is the right limit, since each jump in $t$ is downward. It follows that $A'(0),B'(0)$ are nonzero and lie on the **same imaginary ray**. Indeed their arguments are $\alpha+p(0+)$ and $\alpha+q(0+)$.

Write $P(v)=\operatorname{Re} A(v)$ and $Q(u)=\operatorname{Re} B(u)$. Both have a double zero at zero and their second derivatives there have the same nonzero sign. To see this, if $A'(0)=i\delta$, the strictly positive right derivative $\lambda$ of its argument at zero gives
$$
              P(v)=-\delta\lambda v^2+O(v^3)\quad(v\downarrow0).
$$
The corresponding $\delta$ for $B$ has the same sign.

Now rescale to $x=2u/\pi$, $y=2v/\pi$ of period four. Set
$$
        h_A(y)=\frac{\phi_A(\pi y/2)-\phi_A(0)}{\pi},\qquad
        h_B(x)=\frac{\phi_B(\pi x/2)-\phi_B(0)}{\pi}.
$$
Both are strictly increasing, vanish at zero, and gain three in a period. Since the initial arguments are $\pi/2$ modulo $\pi$, all points where
$$
                   (m,n)=(x+h_A(y),\ y+h_B(x))
$$
is integral are common zeros. The period matrix has columns $(4,3)$ and $(3,4)$ and index seven. The seven classes are distinguished by $m+n\bmod7$, since this homomorphism annihilates both columns and is onto. Section 1 supplies a point in each class. Under the assumed bound of fewer than eight, these are **all** common zeros, exactly one per class.

On $x=0$ we have $G=0$ identically. The two numbers $y_j=h_A^{-1}(j)$, $j=1,2$, give common zeros $(0,y_j)$ because $P(\pi y_j/2)=0$. They must therefore also satisfy the integral condition, forcing $y_j$ to be integers. Likewise the two $x_j=h_B^{-1}(j)$ on $y=0$ are integers. In each case the pair is an increasing two-element subset of $\{1,2,3\}$, and the classes of the two points are the two entries plus $1,2$ respectively. The possibilities are

| coordinates | classes |
|---|---|
| $1,2$ | $2,4$ |
| $1,3$ | $2,5$ |
| $2,3$ | $3,5$ |

The four axis points are distinct and must have four distinct classes. Only the first and last rows are disjoint. After exchanging variables, we have
$$
         P(\pi/2)=P(\pi)=0,\qquad Q(\pi)=Q(3\pi/2)=0.
$$
Together with the double zeros at the origin, this forces
$$
 \begin{aligned}
 P(v)&=a_0(\cos 2v-1)+b_0(\sin 2v-2\sin v), & b_0&=-a_0,\\
 Q(u)&=a_1(\cos 2u-1)+b_1(\sin 2u-2\sin u), & b_1&= a_1.
 \end{aligned}
$$
In fact the zeros at $0,\pi$ remove the first cosine term and determine the constant term. The zero derivative at zero determines the first sine term. Substituting the remaining zeros gives the displayed signs.

But (1) implies
$$
 b_0=-\operatorname{Im}(A_2-A_{-2})
     =-\operatorname{Im}(B_2-B_{-2})=b_1.
$$
Thus $a_0=-a_1$, contradicting that $P''(0)=-4a_0$ and $Q''(0)=-4a_1$ have the same nonzero sign. This completes the proof. $\square$

## 5. Sharpness

Use [Ovsienko and Tabachnikov, Example 5.5](https://arxiv.org/pdf/math/0611630#page=21),
$$
            f=\cos(2u-v)+c\cos(2u-2v),\qquad c\ne0.
$$
The simultaneous equations reduce exactly to $\sin(2u-v)=\sin(2u-2v)=0$. They give $v=0,\pi$ and four values of $u$ for each. The minimum is eight.
