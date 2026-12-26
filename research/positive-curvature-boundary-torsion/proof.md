# A positively curved immersed punctured torus with nowhere-zero boundary torsion

**Yongxian Zhang** · AI-assisted research draft. Independent peer review and formal verification are pending. No claim of priority is made.

## 1. The question

M. Ghomi, [*Boundary torsion and convex caps of locally convex surfaces*](https://doi.org/10.4310/jdg/1488503004), J. Differential Geom. 105 (2017), 427–486, proved a four-vertex theorem for locally convex immersed disks. See [Theorem 1.1 and Corollary 1.2](https://arxiv.org/pdf/1501.07626#page=2). [Example 7.5 and its closing sentence](https://arxiv.org/pdf/1501.07626#page=50) give an annulus with two vertex-free boundary components and leave open the case of a nonsimply connected surface with **connected** boundary.

**Theorem.** There is a compact orientable surface $M$ of genus one with one boundary component and a $C^\infty$ immersion $f:M\to\mathbb R^3$ of strictly positive Gaussian curvature, including along the boundary, such that $f|_{\partial M}$ is an embedding and the torsion of this closed space curve is nowhere zero.

Section 6 extends this construction to every positive genus. The whole surface is allowed to self-intersect. The example answers the connected-boundary question in the immersion category. Ghomi's theorem for disks remains intact.

We first give explicit formulas for a locally convex immersion with $C^3$ boundary, already sufficient for the question following Example 7.5. The final sections smooth the surface, make its Gaussian curvature positive and separate the boundary curve from itself.

## 2. A cylindrical strip

Fix
$$
       N=9,\qquad T=2\pi N,\qquad a=1/\sqrt3,\qquad b=\sqrt3.
$$
In this section $0\le t\le T$, and $x=t/N$. Define
$$
 \begin{aligned}
 \rho(t)&=\frac{16}{15T}\left[\left(1-\frac25\cos x\right)(1-\cos t)^3+\frac18\right],\\
 \sigma(x)&=\frac{9\cos(x/2)-\cos(3x/2)}8,\\
 \xi(t)&=1+(1-2\cos x)\cos t,\qquad
 \eta(t)=-a\,\sigma(x)\cos t,\qquad
 \ell_\pm(t)=\xi(t)\pm\eta(t).
 \end{aligned}                                                   \tag{1}
$$
The function $\rho$ is strictly positive. The planar directrix and the two boundary heights along the rulings are given by
$$
 \begin{aligned}
 X(t)&=1+\int_0^t \rho(s)\cos s\,ds,\qquad
 Z(t)=\int_0^t \rho(s)\sin s\,ds,\\
 Y_\pm(t)&=\pm b+\int_0^t \rho(s)\ell_\pm(s)\,ds .
 \end{aligned}                                                   \tag{2}
$$

### Endpoint and width checks

Over $[0,T]$ we have
$$
 \int\rho=\frac{14}{5},\qquad \int\rho\cos t=-2,\qquad
 \int\rho\cos(t/N)\cos t=\frac25 .
$$
Indeed, the means of $(1-\cos t)^3$ and $(1-\cos t)^3\cos t$ are $5/2$ and $-15/8$. The slow frequencies $1/N,2/N$ are orthogonal over this interval to the integer frequencies in these polynomials. It follows that $\int\rho\xi=14/5-2-4/5=0$. Under $t\mapsto T-t$, the functions $\rho,\xi$ are even and $\eta,\sin t$ are odd. Thus
$$
 \begin{aligned}
 &(X,Z,Y_+,Y_-)(0)=(1,0,b,-b),\qquad
 (X,Z,Y_+,Y_-)(T)=(-1,0,b,-b),\\
 &X(T-t)=-X(t),\quad Z(T-t)=Z(t),\quad Y_\pm(T-t)=-Y_\mp(t).
 \end{aligned}                                                    \tag{3}
$$
Writing $c=\cos(x/2)$ gives $\sigma=(3c-c^3)/2$, so $|\sigma|\le1$. In particular,
$$
        Y_+(t)-Y_-(t)\ge 2b-2a\int_0^T\rho=\frac{2}{5\sqrt3}>0 .
$$

Take a positively oriented orthonormal frame $e,d,k$ with $k$ vertical. Our strip is the rectangle with curved sides
$$
      0\le t\le T,\qquad Y_-(t)\le y\le Y_+(t)
$$
mapped into space by
$$
                R(t,y)=X(t)e+y d+Z(t)k.                            \tag{4}
$$
This map is an immersion since its two coordinate velocities are $\rho E$ and $d$, where $E=\cos t\,e+\sin t\,k$. Write $n=-\sin t\,e+\cos t\,k$. Then $E\times d=n$ and the second fundamental form with respect to $n$ is $\rho\,dt^2$. Each point has a locally convex cylindrical neighborhood. Multiple turns of the directrix cause no restriction on immersion.

### The sign of torsion

For $\gamma(t)=R(t,Y_\pm(t))$, put $\ell=\ell_\pm$. Since $\gamma'=\rho(E+\ell d)$, column operations give
$$
  \det(\gamma',\gamma'',\gamma''')
     =\rho^3\det(E+\ell d,\ n+\ell'd,\ -E+\ell''d)
     =-\rho^3(\ell''+\ell).                                        \tag{5}
$$
Here primes on $\ell$ denote derivatives in $t$. From (1),
$$
 \xi''+\xi=1+\frac{2}{N^2}\cos x\cos t-\frac4N\sin x\sin t.
$$
The first two derivatives of $\sigma$ in $x$ have absolute values at most $3/4,9/8$, since $\sigma'=-(3/4)\sin^3(x/2)$. Consequently
$$
 \ell_\pm''+\ell_\pm
 \ \ge\ 1-\frac{2}{N^2}-\frac4N
       -a\left(\frac{9}{8N^2}+\frac{3}{2N}\right)>0 .               \tag{6}
$$
At either endpoint the value of $\ell_\pm''+\ell_\pm$ is $H=1+2/N^2$, and $\rho'=\ell_\pm'=0$. Also $\ell_\pm(0)=\mp a$. Both long edges have strictly negative torsion. Reversing a regular parameter preserves this sign.


## 3. Two triangles and three strips

In the horizontal plane take the three unit vectors $e_j$ with angles $2\pi j/3$, $j=0,1,2$, and $d_j=k\times e_j$. Read the subscripts modulo three. Let
$$
       A=\{p:e_j\cdot p\le1\text{ for every }j\},\qquad B=-A .
$$
The edges of $A$ are $e_j+[-b,b]d_j$. Its vertices are $P_j=e_j-bd_j$, so $P_{j+1}=e_j+bd_j$. Use abstract copies of the two triangles, even where their images overlap, and denote the corresponding vertices of $B$ by $Q_j=-P_j$.

For each $j$, use (4) with $e=e_j,d=d_j$. Attach the entire end $t=0$ to the corresponding edge of $A$ and $t=T$ to its opposite in $B$ by (3). The triangles have upward normal and the strip normals match them. The strips leave $A$ outward and enter $B$ inward. All intersections in space other than these prescribed attachments are ignored in the abstract surface.

The minus edge of strip $j$ joins $P_j$ to $Q_{j+1}$ and the plus edge joins $P_{j+1}$ to $Q_j$. Traversing a minus edge and returning on the next plus edge takes $P_j$ to $P_{j+2}$. This gives a **single** boundary cycle of all six long edges. The surface is connected and orientable, and has Euler characteristic $6-12+5=-1$, by its six vertices, twelve edges and five faces. Hence its genus is one.

### Local convexity at the seams

Near an end at $A$, write $s=X(t)-1$. The directrix is a smooth graph $Z=g(s)$ for $s\ge0$ small, with $g(0)=g'(0)=0$ and $g''(s)>0$ since $dZ/dX=\tan t$ and $dX/dt=\rho\cos t>0$ there. Extend it by $g_+(s)=0$ for $s<0$ and $g_+(s)=g(s)$ for $s\ge0$. This is convex. Near the triangle the local height function is
$$
                z=\sum_{j=0}^2 g_+(e_j\cdot p-1),                  \tag{7}
$$
where $p$ is horizontal position. The expression is used on a neighborhood where every positive argument is small.

To check (7), put $s=e_j\cdot p-1$ on strip $j$. At the two sides its other horizontal coordinate is $\pm b\mp a s+O(s^2)$, by (2). Each of the two other arguments is at most
$$
         -\frac{1+s}{2}+\frac{\sqrt3}{2}(b-a s+O(s^2))-1
            =-s+O(s^2).
$$
Thus for $s>0$ small they are both $\le-s/2$. This also shows that the three end patches and the triangle project one-to-one together, including near the corners. Their graphs fit into a convex graph over an open planar neighborhood, hence locally into the boundary of a convex body. By (3), rotation by $\pi$ about the vertical axis gives the same description near $B$. No boundary point has a neighborhood contained in a plane.

### Matching third derivatives at the six vertices

Set $r_0=\rho(0)$ and $c_0=\sqrt3/2$. In the $s$ coordinate just used, write $y=Y_\pm(t)$. At $A$,
$$
     g(s)=\frac{s^2}{2r_0}+O(s^4),\qquad
     y=\pm b\mp a s+\frac{H}{6r_0^2}s^3+O(s^4).                  \tag{8}
$$
Indeed $g'=\tan t$ and $dy/ds=\ell_\pm/\cos t$. Use $\rho'(0)=\ell_\pm'(0)=0$ and the common value $H$ in (6) at zero. These are smooth one-sided Taylor expansions.

At $P_{j+1}$ let $V$ be the unit horizontal vector tangent to its circumcircle in the counterclockwise direction, and $U=k\times V$. Relative to $(e_j,d_j)$ the components of $V$ are $(-c_0,1/2)$, and relative to $(e_{j+1},d_{j+1})$ they are $(c_0,1/2)$. Thus $V$ is the tangent to the incoming plus edge of strip $j$ and to the outgoing minus edge of strip $j+1$.

Take $r=V\cdot(p-P_{j+1})$ as a common parameter. By (8), $s=-c_0r+O(r^3)$ on the incoming side and $s=c_0r+O(r^3)$ on the outgoing side. In the $U$ component the constant and linear terms of the displacement vanish, and $U\cdot d_j=-c_0$, $U\cdot d_{j+1}=c_0$. On **both** sides,
$$
  U\cdot(p-P_{j+1})=\frac{H c_0^4}{6r_0^2}r^3+O(r^4),\qquad
  z=\frac{c_0^2}{2r_0}r^2+O(r^4).
$$
The two third jets agree. The resulting boundary is regular $C^3$, and the determinant of its first three derivatives at the junction is $-H c_0^6/r_0^3<0$. The same proof applies to $B$ by (3).

We now have a locally convex immersion with connected $C^3$ boundary, locally nonflat at every boundary point. The boundary determinant is strictly negative everywhere. In particular there are no inflections and the torsion never vanishes. This already gives the example sought at the end of Ghomi's Example 7.5.


## 4. Smoothing without losing the torsion sign

We give the details because smoothing a surface in $C^1$ alone need not preserve its boundary torsion.

First keep exactly the horizontal boundary traces in the triangle charts. Smooth the height functions in (7) as follows. Take a nonnegative even $C^\infty$ mollifier of integral one supported on $[-1,1]$ and rescale it to radius $\delta$. Denote convolution with this kernel by $J_\delta$. Replace $g_+$ by $g_\delta=J_\delta g_+$ near zero. On the negative side this already vanishes for $s\le-\delta$. On the positive side use a fixed smooth cutoff to return to $g$ on a fixed small interval away from zero. Use collars small enough for (7) and the bound $-s/2$ there, and make the cutoff finish strictly before the end of each collar.

Convolution preserves convexity. On the fixed cutoff interval $g''$ has a positive lower bound and $J_\delta g$ tends to $g$ in every smooth norm. Thus $g_\delta$ remains convex for sufficiently small $\delta$. The height changes on each collar agree exactly with the original strips before leaving the collar, because there the other arguments in (7) are below $-\delta$. We get a smooth surface in neighborhoods extending past the boundary, with the boundary still of class $C^3$. All changes are made in the abstract charts, independently on different sheets.

### The cancellation at a vertex

We prove that the boundary converges in $C^3$ to the one in Section 3. Away from the six vertices this follows from ordinary smooth convergence. Near $P_{j+1}$ set
$$
           s_1(r)=e_j\cdot p(r)-1,\qquad s_2(r)=e_{j+1}\cdot p(r)-1 .
$$
We have $s_1=-c_0r+O(r^3)$ and $s_2=c_0r+O(r^3)$, with the corresponding differentiated bounds through order three. These follow from the matching smooth one-sided expansions in (8). The third argument of (7) stays strictly negative.

By (8) we can write
$$
       g_+(s)=\frac{P(s)}{2r_0}+R(s),\qquad
       P(s)=(\max(s,0))^2,\qquad R\in C^3
$$
near zero. The $R$ term converges in $C^3$ after convolution and composition with either $s_i$. For the quadratic term, set $P_\delta=J_\delta P$. Evenness of the kernel gives
$$
         P_\delta(s)+P_\delta(-s)=s^2+m_2\delta^2,                 \tag{9}
$$
where $m_2$ is the second moment of the unit mollifier.

On $|r|\le C\delta$ for fixed large $C$, replacing $s_1,s_2$ in $P_\delta$ by their linear terms makes an error $O(\delta^{4-j})$ in the $j$th derivative, $0\le j\le3$. Indeed
$P_\delta(\delta u)=\delta^2 P_1(u)$, while $s_i(\delta u)/\delta$ differs from its linear term by $O(\delta^2)$ in $C^3$ on $|u|\le C$. The same error estimate holds for the sum of the two unregularized terms $P(s_i)$ by one-sided expansion, because exactly one is active on either side and the jets match. Equation (9) therefore gives $C^3$ convergence on this inner interval. On $C\delta\le |r|$ sufficiently near zero both arguments have absolute value at least $\delta$, by increasing $C$ if needed. The positive-side quadratic changes only by the constant $m_2\delta^2$ and the negative-side one stays zero. This proves the asserted convergence. The argument at $B$ is identical.

In particular, by compactness and the strict determinant sign in Section 3, the smoothed surface has strictly negative boundary torsion for every sufficiently small $\delta$. Fix such a $\delta$.

## 5. Strict curvature and a smooth embedded boundary curve

Let $p$ denote the horizontal projection of the current immersion. On the triangles and their smoothed collars add the vertical displacement
$$
                         \frac{\epsilon}{2}|p|^2 k
$$
for $\epsilon>0$. This adds $\epsilon I$ to the Hessian of the convex graph, so its Gaussian curvature becomes strictly positive.

On the unchanged portions of each strip use the displacement
$$
           \frac{\epsilon}{2}(X(t)^2+y^2)\nu(t).
$$
Here $\nu$ equals $k$ on a neighborhood overlapping the graph construction and transitions smoothly to $n(t)$ in the strip interior. Take a convex combination of $k$ and $n(t)$ for the transition, with the collars and transitions confined near the two ends where $\cos t>1/2$. Then $n\cdot\nu\ge1/2$ everywhere. The two formulas agree on the overlaps.

On the original cylindrical parts the perturbed unit normal is $n_\epsilon=n+O(\epsilon)$ uniformly. In coordinates $(t,y)$ the second fundamental form has entries
$$
       \mathrm{II}_{tt}=\rho+O(\epsilon),\qquad
       \mathrm{II}_{ty}=O(\epsilon),\qquad
       \mathrm{II}_{yy}=\epsilon n_\epsilon\cdot\nu .
$$
Since $\min\rho>0$, this is positive definite for sufficiently small positive $\epsilon$. The immersion condition is open in $C^1$, and the change to the boundary curve is $O(\epsilon)$ in $C^3$ in its fixed charts. Take $\epsilon$ small enough to preserve the torsion sign as well.

Only the boundary trace at the six junctions may still lack smoothness. In each horizontal chart express this trace as a $C^3$ graph in $r$ and smooth it by convolution with a cutoff supported close to the junction. This changes the trace arbitrarily little in $C^3$ on the already smooth surface. The surface charts extend slightly beyond the boundary with strictly positive curvature, by compactness and openness of positivity. These graph changes give a smooth boundary, preserve its determinant sign and leave the topology unchanged. For example, a small change of the graph extends across its collar by a transverse translation with a cutoff.

Finally let $f$ be this smooth immersion. Take a smooth $\psi:M\to\mathbb R^2$ whose restriction to the boundary parametrizes a unit circle injectively, obtained in a boundary collar with a cutoff. For a small real $3\times2$ matrix $L$ use $f_L=f+L\psi$. The parameters giving a self-intersection of the boundary form a measure-zero set. Indeed for distinct boundary points $p,q$ at least one entry of $\psi(p)-\psi(q)$ is nonzero. In $L(\psi(p)-\psi(q))=f(q)-f(p)$ we can therefore solve for one column of $L$ in terms of the other column and $p,q$. These smooth parametrizations have five variables and target dimension six, so their images have measure zero by Sard's theorem, using countably many charts. Arbitrarily small $L$ thus give an injective boundary. The immersion condition, strict positive curvature and strict boundary determinant sign persist for all sufficiently small $L$ by compactness. An injective immersion of a compact circle is an embedding. This proves the theorem. $\square$

## 6. Every positive genus

**Corollary.** The theorem holds for each prescribed genus $g\ge1$ with one boundary component.

Use two opposite regular $m$-gons of apothem one, with $m=2g+1$, and $m$ strips. In (1)–(4) and the rest of the construction use
$$
       \beta=\pi/m,\qquad b=\tan\beta,\qquad a=\cot\beta,\qquad
       N\text{ an integer with }N\ge100(1+a^2).
$$
All the Fourier integrals are unchanged, since their orthogonality holds for every integer $N\ge3$. The bound (6) stays strictly positive since $1/N\le1/100$ and $a/N\le1/200$.

Here we give the additional width estimate needed as $b$ gets small. Put
$$
            D(t)=\int_0^t\rho(s)\sigma(s/N)\cos s\,ds.
$$
By antisymmetry, $D(T-t)=D(t)$. On $0\le t\le T/2$ the function $S(s)=\sigma(s/N)$ is nonnegative and decreases from one to zero over the half period. Write $A_0(s)=1-(2/5)\cos(s/N)$ and
$$
              B_0(s)=(1-\cos s)^3\cos s+15/8.
$$
The periodic $B_0$ has mean zero and absolute value at most ten. Its primitive starting at zero therefore has absolute value at most $20\pi$. On this half interval $\|A_0S\|_\infty\le7/5$, and the total variation is at most $(7/5)\cdot1+4/5=11/5$. Dropping the nonpositive mean term and integrating by parts gives
$$
 \begin{aligned}
 D(t)
 &\le \frac{16}{15T}\left(\int_0^t A_0 S B_0\,ds
                                  +\frac18\int_0^t S(s)\cos s\,ds\right)\\
 &\le \frac{16}{15T}\left(20\pi\left(\frac75+\frac{11}5\right)+\frac14\right)
 <\frac{40}{N}.
 \end{aligned}
$$
Thus $Y_+-Y_-=2(b-aD)>0$ since $40a^2<N$.

Choose $e_j$ at angles $2\pi j/m$ and define the other data as before. At a polygon vertex the next edge constraint on a strip has constant term zero and linear coefficient
$\cos(2\beta)-a\sin(2\beta)=-1$, since $\cos(2\beta)+b\sin(2\beta)=1$. For each fixed $m$, every nonadjacent edge constraint has a strictly positive margin along the compact edge of attachment. Take the collars small enough to retain this margin. The projection argument (7) therefore works unchanged. In the jet calculation the two expressions for $V$ are now $(-\sin\beta,\cos\beta)$ and $(\sin\beta,\cos\beta)$, so $c_0=\sin\beta$ replaces $\sqrt3/2$. In particular the two first-order terms of the active constraints still cancel and neither vanishes. The smoothing and perturbation arguments apply for this fixed $m,N$.

The boundary traversal advances by two modulo the odd number $m$, so there is one boundary cycle. The Euler characteristic is $2m-4m+(m+2)=2-m=1-2g$. This proves the corollary. $\square$

## Verification and scope

The [exact checker](verify.py) verifies the Fourier integrals, endpoint data, uniform inequalities and the boundary cycle. The proof of local convexity and the smoothing argument are geometric. The construction does not assert that the surface is embedded or that its interior avoids the boundary image.
