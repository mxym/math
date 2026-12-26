# The exact minimum for parallel principal normals and Darboux vertices

**Yongxian Zhang** · AI-assisted research draft. Independent peer review and formal verification are pending. No claim of priority is made.

## 1. The sharpness question

M. Ghomi, [*Tangent lines, inflections, and vertices of closed curves*](https://doi.org/10.1215/00127094-2381038), Duke Math. J. 162 (2013), 2691–2730, asks in [Note 8.3, equation (11)](https://arxiv.org/pdf/1201.1515#page=30) whether $2P_N+V_d\ge6$ is sharp.

Here $\gamma$ is a $C^4$ regular closed space curve with curvature $\kappa>0$. The count $P_N$ is the number of unordered pairs of distinct parameters at which the unit principal normals are equal or opposite. The count $V_d$ is the number of critical points of $\tau/\kappa$, where $\tau$ is torsion. These are the Darboux vertices. We count parameter values as in that note.

**Theorem.** The sharp inequality is
$$
                            \boxed{2P_N+V_d\ge 8.}
$$
Both $(P_N,V_d)=(2,4)$ and $(3,2)$ occur on explicit real analytic embedded closed curves. These are the only finite count pairs attaining the minimum. The lower bound needs no genericity.

We use the distance function on a spherical curve, a method of J. H. White discussed and extended in [S. Tabachnikov, Sections 1–2](https://arxiv.org/pdf/math/0302263#page=2). The issue for this application is to count distinct pairs through degeneracies, including possible tangencies to the antipodal curve. We include the argument.

## 2. A spherical lemma

Let $C:S^1\to S^2$ be a $C^3$ regular closed spherical curve, viewed in $\mathbb R^3$. Let $P$ count unordered pairs of distinct parameters with parallel tangent lines, allowing either orientation. Let $r$ count pairs with $C(s)=C(t)$.

**Lemma.** If $P$ is finite then $r$ is finite and
$$
                              P\ge r+2.                              \tag{1}
$$

### 2.1. Critical pairs and finiteness

On the ordered parameter torus consider
$$
            D(s,t)=|C(s)-C(t)|^2=2-2C(s)\cdot C(t).
$$
At a critical pair with $0<D<4$, both $C'(s),C'(t)$ are perpendicular to the same two independent vectors $C(s),C(t)$. Thus they are parallel. The pairs with $D=0$ or $D=4$ are all critical. They give coincident and antipodal points, respectively.

Remove a small open band about the diagonal. The remainder is a closed annulus. No off-diagonal critical pair is removed, since in coordinates $(s,h)$ with $t=s+h$ we have
$$
              \partial_h D(s,s+h)=2|C'(s)|^2 h+O(h^2)
$$
uniformly. The negative gradient in the flat $(s,h)$ coordinates points outward on both boundary circles. All pairs considered from now on are off the diagonal.

Suppose $P<\infty$. We claim there are only finitely many critical points on the annulus. Only the levels $0,4$ could have infinitely many. At an accumulation point of such a level, the Hessian has a nonzero second derivative in the $s$ direction, equal to $2|C'(s)|^2$ at coincidence and $-2|C'(s)|^2$ at antipodality, in the original $(s,t)$ coordinates. By the implicit function theorem all nearby points with $D_s=0$ lie on a graph $s=s(t)$. Restrict $D$ to this graph. Its critical points are critical points of $D$.

If this level contains a graph interval then $C(s(t))=\pm C(t)$ there, giving infinitely many parallel tangent pairs by differentiation. Otherwise take consecutive terms of a strictly monotone sequence of parameter values at this level, converging to the accumulation point. On each intervening interval the restriction has an interior extremum off the level, since the level contains no interval and is a global extremal value. Choose the neighborhood small enough to exclude the opposite level. This produces infinitely many critical pairs with $0<D<4$, again impossible. This proves finiteness.

### 2.2. Indices without a Morse assumption

At every critical point the Hessian has rank at least one. This was just seen for levels $0,4$. At all other critical points the parallel tangents give $D_{st}=-2C'(s)\cdot C'(t)\ne0$.

For clarity, at an isolated critical point of a function of two variables with Hessian rank at least one, the gradient index is at least $-1$. At an extremum it is $+1$. To see this, choose local linear coordinates $(u,v)$ with $D_{uu}\ne0$ and write $D_u=0$ as $u=b(v)$. Put $d(v)=D(b(v),v)$. Then
$$
        (D_u,D_v)=\big(A(u,v)(u-b(v)),\
                   d'(v)+B(u,v)(u-b(v))\big)
$$
with $A$ continuous of constant nonzero sign and $B$ continuous, by the integral form of the mean value formula. Removing the second summand involving $B$ by homotopy creates no new zeros. The change of source coordinates $(u,v)\mapsto(u-b(v),v)$ preserves orientation. The index is therefore the sign of $A$ times the one-dimensional local degree of $d'$, which belongs to $\{-1,0,1\}$. At an isolated extremum the two signs agree, giving $+1$. Linear coordinate changes give the same gradient index since the derivative in the target is transformed by the transpose of the change in the source. Negating the gradient in two dimensions leaves the index unchanged.

Let $q$ count unordered antipodal pairs. Let $p$ count unordered critical pairs with $0<D<4$, of which $m$ are extrema. The index sum is zero by Poincaré–Hopf on the annulus. Divide by two for interchange of the parameters. We obtain
$$
                0\ \ge\ r+q+2m-p,\qquad
                p\ge r+q+2m.                                      \tag{2}
$$
Every pair counted by $p$ contributes to $P$. If $q=0$ then $D$ has a positive global maximum below four, so $m\ge1$. If $q\ge2$, (2) again proves (1).

### 2.3. A unique antipodal pair

We show that if $q=1$ then its two tangents are parallel. This supplies the additional pair in $P$ beyond the at least $r+1$ pairs in (2).

Rotate the unique pair to the north and south poles. The two arcs $\alpha,\beta$ of the parameter circle between these points are both traversed from north to south. Neither arc meets a pole in its interior, by uniqueness of the parameter pair. Lift the longitude of each arc continuously to the real line, retaining the height coordinate. The endpoint longitudes are the arguments of the horizontal departure and reversed arrival vectors, and exist by regularity.

Write the endpoint longitudes of $\alpha$ as $a,b$. Those of $\beta$ can be written $a+\pi,b+\pi+2\pi k$ for an integer $k$, because the two departures at each pole have opposite directions. Suppose that the two pole tangents are not parallel, so $a-b\notin\pi\mathbb Z$.

Use the elementary crossing fact that two paths from the upper edge of a horizontal strip to the lower edge, with interiors in the open strip, must intersect if their endpoint orders are reversed. For example, the map on the parameter square given by the difference of the two paths has no zero on its boundary. Straightening the paths by linear interpolation to segments with fixed endpoints preserves that property. The two segments have a single transverse crossing, so the original difference map also has a zero by degree.

The reversed antipodal arc of $\alpha$ lifts from longitude $b+\pi$ to $a+\pi$. By uniqueness its interior must avoid the lift of $\alpha$. Comparing endpoint orders gives $|a-b|<\pi$. The same comparison for $\beta$ gives $|a-b-2\pi k|<\pi$, forcing $k=0$. But now the reversed antipodal arc of $\beta$ has a lift from $b$ to $a$. This reverses the endpoint order of $\alpha$ and forces an interior crossing, a contradiction. The pole tangents must be parallel, proving (1). $\square$


## 3. The lower bound

Use the unit tangent $C=T$ of $\gamma$ as the spherical curve. It is a regular $C^3$ curve because $\kappa>0$. Its unit tangent is the principal normal $N$ of $\gamma$. Its signed geodesic curvature is $\tau/\kappa$, since in spherical arclength $s_T$ the Frenet identities give
$$
                       \frac{dN}{ds_T}=-T+\frac{\tau}{\kappa}(T\times N).
$$
Hence $P=P_N$ and $V_d$ counts the critical points of the geodesic curvature of $C$.

If either count is infinite there is nothing to prove. Otherwise $V_d\ge2$ by maximum and minimum on the circle. If $C$ is not injective, then $r\ge1$ and (1) gives $P_N\ge3$. If $C$ is injective, (1) gives $P_N\ge2$ and the classical spherical four-vertex theorem gives $V_d\ge4$. The latter follows from Kneser's theorem via stereographic projection from a point off the curve, which preserves vertices. See [Ghomi, Lemma 2.2](https://arxiv.org/pdf/1006.4182#page=3).

In either case $2P_N+V_d\ge8$, and the only possible finite equality pairs are the two stated in Section 1.

## 4. Explicit equality curves

Set $\epsilon=1/8$. For $(n,m)=(1,2)$ or $(2,1)$ let
$$
           \gamma_0(t)=(\cos nt,\ \sin nt,\ \epsilon\sin mt),
                      \qquad 0\le t\le2\pi .                         \tag{3}
$$
The first curve is embedded. The second will be modified by a positive speed factor without changing its tangent indicatrix.

Write $c=\cos mt$, $s=\sin mt$, $e_r=(\cos nt,\sin nt,0)$, $e_\theta=(-\sin nt,\cos nt,0)$, $e_z=(0,0,1)$, $v=\gamma_0'$ and $w=v'$. Direct calculation gives
$$
 \begin{aligned}
 V&=|v|^2=n^2+\epsilon^2m^2c^2,\\
 D_0&=|v\times w|^2=n^4V+n^2\epsilon^2 m^4s^2,\\
 \det(v,w,w')&=\epsilon n^3m(n^2-m^2)c .
 \end{aligned}
$$
In particular the curvature is positive, and
$$
             \frac{\tau}{\kappa}
        =\epsilon n^3m(n^2-m^2)c\left(\frac{V}{D_0}\right)^{3/2}.
$$
As a function of $c^2$, $V/D_0$ is positive and increasing, by dividing the formula for $D_0$ by $V$. Thus the derivative of $c(V/D_0)^{3/2}$ with respect to $c$ is strictly positive. There are exactly $2m$ Darboux vertices.

The principal normal has the direction of
$$
        U=Vw-(v\cdot w)v
          =-n^2V e_r+n\epsilon^2 m^3 cs\, e_\theta
                   -n^2\epsilon m^2 s\,e_z .
$$
Its horizontal projection never vanishes and has lifted angle
$$
             \Phi(t)=nt+\pi-\arctan
                    \left(\frac{\epsilon^2m^3cs}{nV}\right).         \tag{4}
$$
In both cases $\Phi$ is strictly increasing. In fact $V\ge n^2$, $|(cs)'|\le m$ and $|V'|\le\epsilon^2m^3$, so the absolute derivative of the arctangent term is at most
$$
               \frac{\epsilon^2m^4}{n^3}
                    +\frac{\epsilon^4m^6}{2n^5}<n .
$$

### 4.1. Two parallel pairs and four Darboux vertices

For $(n,m)=(1,2)$ the angle increases by $2\pi$ in a period and $\Phi(t+\pi)=\Phi(t)+\pi$. No distinct normals point in the same direction. Opposite horizontal directions occur only at $t,t+\pi$. Their vertical components are equal, so antipodality requires and suffices that $\sin2t=0$. There are two unordered pairs and four Darboux vertices.

### 4.2. Three parallel pairs and two Darboux vertices

For $(n,m)=(2,1)$ the vertical component divided by the horizontal norm is
$$
                 -\frac{\epsilon s}
                        {\sqrt{V^2+\epsilon^4 c^2 s^2/4}}.
$$
This is a strictly decreasing odd function of $s=\sin t$. Indeed the squared denominator has derivative $-2\epsilon^2 V+\epsilon^4(1-2s^2)/4<0$ with respect to $s^2$.

For a distinct pair with the same normal the only possibility is $t,\pi-t$ modulo $2\pi$. Since $\Phi(\pi-t)=4\pi-\Phi(t)$ this requires $\Phi(t)\in\pi\mathbb Z$. Formula (4) and strict monotonicity give precisely the multiples of $\pi/2$, of which $\pi/2,3\pi/2$ yield the same parameter as their partners. This gives one unordered pair, $0,\pi$.

For opposite normals the possibilities are $t,t+\pi$ and $t,-t$. The first gives the same horizontal direction and is impossible. In the second case $\Phi(-t)=2\pi-\Phi(t)$, so the required and sufficient condition is $\Phi(t)\in\pi/2+\pi\mathbb Z$. The increase of $\Phi$ is $4\pi$, giving four parameter values, none fixed by negation. They give two unordered pairs. Altogether $P_N=3$ and $V_d=2$.

### 4.3. An embedded version of the second curve

Keep $(n,m)=(2,1)$, set $b=1/100$, and put
$$
 \gamma_b(t)=\left(
    \cos 2t+b\left(\frac{\cos 5t}{5}-\cos t\right),\
    \sin 2t+b\left(\frac{\sin 5t}{5}+\sin t\right),\
    \epsilon\left(\sin t+b\left(\frac{\sin 4t}{8}+\frac{\sin 2t}{4}\right)\right)
                 \right).
$$
Then $\gamma_b'=(1+b\cos 3t)\gamma_0'$, so the spherical tangent curve and both counts are unchanged.

To see injectivity, suppose distinct parameters $t,u$ have equal images, and let $\alpha\in(0,\pi]$ be their shorter angular separation. If $\alpha\le\pi/2$, project the horizontal velocity on its direction at the midpoint of that shorter arc. This projection is strictly positive in the interior since the horizontal direction rotates at speed two. Thus the horizontal endpoints cannot coincide.

For $\alpha>\pi/2$, the horizontal perturbation has norm at most $6b/5$. Equality of the two images gives
$$
         |\sin(t-u)|\le6b/5,\qquad |\sin t-\sin u|\le3b/4 .
$$
The first inequality follows from the horizontal chord length $2|\sin(t-u)|$ in (3), the second from the vertical coordinate. Also
$$
     |\sin t+\sin u|\le 2|\cos((t-u)/2)|
          \le\sqrt2\,|\sin(t-u)|<2b.
$$
Thus $|\sin t|,|\sin u|<2b$. The cosines have opposite signs because $\cos(t-u)<0$ and their absolute values exceed $\sqrt{1-4b^2}$. Equality of the first coordinates now implies
$$
       8b^2\ \ge\ |\cos 2t-\cos 2u|
            \ \ge\ b\left(2\sqrt{1-4b^2}-\frac25\right),
$$
which is impossible for $b=1/100$. This proves the second embedding and completes the sharpness proof. $\square$

## Reproducibility

The [exact checker](verify.py) verifies the Fourier identities and rational inequalities for the two examples. The spherical index argument and the global pair counts are proved in the text.
