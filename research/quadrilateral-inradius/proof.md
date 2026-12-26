# Convexity of inradius constraints for a moving quadrilateral vertex

**Yongxian Zhang** · AI-assisted research draft · Independent review and formal verification are pending.

## 1. Question and result

Nina Amenta, Marshall Bern and David Eppstein posed a conjecture on the inradius in [*Optimal Point Placement for Mesh Smoothing*, immediately before Theorem 2](https://web.cs.ucdavis.edu/~amenta/pubs/smooth.pdf#page=13), *Journal of Algorithms* **30** (1999), 302–322. The same question appears on [page 8 of their September 1998 preprint](https://arxiv.org/pdf/cs/9809081#page=8). For a convex polygon its inradius here is the radius of the largest Euclidean disk contained in the polygon. The disk need not touch all sides.

**Theorem.** Fix three noncollinear points $C,B,A$ in counterclockwise order. Let $\mathcal D$ consist of all $X$ for which $C,B,A,X$ in that order is a strictly convex quadrilateral. For every $r\ge0$, the set
$$
 \mathcal F_r=\{X\in\mathcal D:\ \operatorname{inrad}(CBAX)\ge r\}
$$
is convex.

Thus the feasible positions for a moving mesh vertex subject to any collection of adjacent convex quadrilaterals with prescribed lower bounds on their inradii form a convex set, by intersection. The theorem addresses the convex feasible region in the conjecture. It makes no running-time claim about optimization algorithms.

The key local calculation only concerns three sides at a time. The fourth side selects the branch on which the boundary bends in the required direction. The proof then uses dilation from $B$ to pass from local to global convexity.

## 2. Geometry and closedness

Write $X=B+\alpha(C-B)+\beta(A-B)$. Taking signed areas at the four vertices gives
$$
             \mathcal D=\{\alpha>0,\ \beta>0,\ \alpha+\beta>1\}.
$$
This proves the result for $r=0$. For $r>0$ rescale all coordinates to set $r=1$, and write $\mathcal F=\mathcal F_1$. The set $\mathcal F$ is relatively closed in $\mathcal D$. For a converging sequence in $\mathcal F$ whose limit belongs to $\mathcal D$, the disk centers stay bounded. Any limit of a convergent subsequence satisfies the four closed distance constraints for the limiting sides.

An oriented side gives a half-plane for the disk center by shifting its supporting line inward by one. The center must lie in the intersection of all four such half-planes. By the planar Helly theorem, this is equivalent to the four conditions that each triple intersects. We prove local convexity at each point of $\mathcal F$ by checking the triples there.

Choose coordinates
$$
 C=(0,0),\qquad B=(s,0),\qquad A=(a,b),\qquad X=(x,y),
 \qquad s,b,y>0 .
$$
Define
$$
 t=\frac{a-s}{b},\qquad p=\frac{x}{y},\qquad
 L(z)=\sqrt{1+z^2},\quad f(z)=z+L(z),\quad g(z)=a+(1-b)z-L(z).
$$
For a disk center $(u,w)$ the sides $CB,BA,XC$ impose, respectively,
$$
        w\ge1,\qquad u\le s+tw-L(t),\qquad u\ge pw+L(p).              \tag{1}
$$
When $y>b$, put $q=(x-a)/(y-b)$. Then the side $AX$ imposes
$$
                    u\le a+(w-b)q-L(q).                            \tag{2}
$$
Indeed its inward determinant inequality is
$(x-a)(w-b)-(y-b)(u-a)\ge\sqrt{(x-a)^2+(y-b)^2}$.
In this case $p>q$ by $ay-bx>0$ at $X$, and $q<t$ by $x<s+ty$ at $A$.

## 3. The local tests

**Two fixed sides.** For (1) alone, if $p<t$ we can take $w$ sufficiently large. Otherwise $w=1$ is the best choice, and feasibility is equivalent to $f(p)\le g(t)$. Thus the set of admissible $p$ is a lower interval because $f$ is strictly increasing. Its preimage under $p=x/y$ on $y>0$ is convex. The other triple with two fixed sides follows by interchanging $A,C$ and reflecting the coordinates to restore orientation.

**Two moving sides.** Take the triple $CB,XC,AX$. For $y<b$, the inequality from $AX$ is another lower bound on $u$, so the triple is always feasible. For $y>b$, comparison of the two bounds on $u$ in (1) and (2) that come from $XC$ and $AX$ shows that $w=1$ is the best choice, since $p>q$. The test is exactly
$$
                  H(x,y):=f(p)-g(q)\le0.                            \tag{3}
$$
For $y=b$ we have $x<a$ by strict convexity. The moving side $AX$ then requires $w\le b-1$. Hence the triple at such a point is feasible precisely when $b\ge2$.

If $y=b$ at a point of $\mathcal F$, the triple is feasible throughout a neighborhood of that point. In fact $q\to-\infty$ as we approach from $y>b$. If $b>2$ then $g(q)\to+\infty$. If $b=2$, the actual feasible disk center has $w=1$, so $f(p)\le g(t)=a-t-L(t)<a$ at the point, while $g(q)\to a$.

It remains to handle points of $\mathcal F$ with $y>b$ and $H=0$. Here (3) forces the center height to be exactly one, as increasing $w$ worsens the comparison by $(p-q)(w-1)$. Thus the fourth side $BA$ gives
$$
                g(t)\ge f(p)=g(q).
$$
Since $t>q$ and $g$ is strictly concave, we obtain
$$
                         g'(q)>0 .                                  \tag{4}
$$
The next section proves that (3) is locally a convex constraint on this branch. The triple $BA,XC,AX$ then follows by interchanging $A,C$ and reflecting as before.

## 4. Curvature on the active branch

Assume $y>b$, $H=0$ and (4). Set
$$
             U=f(p),\qquad V=L(q)-q .
$$
Both are positive. We have
$$
 p=\frac{U^2-1}{2U},\qquad q=\frac{1-V^2}{2V},\qquad
 p-q=\frac{(U+V)(UV-1)}{2UV}>0 .
$$
The equality $f(p)=g(q)$ gives $a=U+V+bq$. On substituting $x=py=a+q(y-b)$ this yields
$$
                       y=\frac{2UV}{UV-1}.                          \tag{5}
$$
For brevity put
$$
 P=f'(p)=\frac{2U^2}{1+U^2},\qquad
 Q_0=1-\frac q{L(q)}=\frac{2V^2}{1+V^2},\qquad
 Q=g'(q)=Q_0-b,\qquad d=Q/Q_0 .
$$
By (4), $0<d<1$. The differentials of $p,q$ are independent since $p\ne q$. In particular $\nabla H\ne0$. Choose a tangent direction and scale it so that
$$
           \dot p=1/P,\qquad \dot q=1/Q,\qquad
           \dot y=\frac{(y-b)/Q-y/P}{p-q}.
$$
The formula for $\dot y$ follows by differentiating $py=a+q(y-b)$. Along the straight line in this direction,
$\ddot p=-2\dot p\dot y/y$ and $\ddot q=-2\dot q\dot y/(y-b)$. Consequently
$$
 \begin{aligned}
 \ddot H
 &=\frac{f''(p)}{P^2}-\frac{g''(q)}{Q^2}
   -\frac{2b}{p-q}\left(\frac{1}{P(y-b)}-\frac1{Qy}\right)\\
 &=\frac{2}{U(1+U^2)}+\frac{2}{V(1+V^2)d^2}
   -\frac{2b}{p-q}\left(\frac{1}{P(y-b)}-\frac1{Qy}\right).
 \end{aligned}                                                        \tag{6}
$$
Substituting (5) and $b=Q_0(1-d)$ and clearing the fractions gives
$$
 \ddot H=
 \frac{2(U+V)\,N}
 {d^2 V(1+U^2)(1+V^2)\big(U+V+d V(UV-1)\big)},                        \tag{7}
$$
where
$$
 N=(1+U^2)(1+dV^2)+d^3 V^2(1+V^2)-d^2UV(1+V^2).
$$
The denominator is positive since $UV>1$. The two positive terms $U^2(1+dV^2)$ and $d^3 V^2(1+V^2)$ together exceed the absolute value of the negative term by the arithmetic-geometric mean inequality, since
$$
                4(1+dV^2)-d(1+V^2)=4-d+3dV^2>0.
$$
This proves $\ddot H>0$. The [integer polynomial check](verify.py) verifies the simplification from (6) to (7) independently of the geometric argument.

For clarity, near such an active point choose orthonormal coordinates in which the last coordinate derivative of $H$ is positive. By the implicit function theorem $H\le0$ then describes the region below a graph. The second derivative of the graph is the negative tangent Hessian divided by that last derivative, so is strictly negative at the point and remains negative nearby. The region is locally convex. Together with Section 3, taking a common small ball for all four triple tests proves local convexity of $\mathcal F$ at every one of its points.

## 5. From local to global convexity

We give the argument because local convexity alone would allow disjoint components.

For $X\in\mathcal F$ and $\lambda>1$, let $X_\lambda=B+\lambda(X-B)$. This belongs to $\mathcal D$ and $CBAX_\lambda$ contains the old quadrilateral. Each new moving support line intersects the old quadrilateral only at its one fixed endpoint. In fact $X$ lies strictly between $B$ and $X_\lambda$, and the new quadrilateral is strictly convex. A positive-radius disk contained in the old quadrilateral cannot pass through a corner, because there would be two distinct supporting lines of the disk at that point. Thus the old disk has strict clearance from both new moving lines. Moving its center slightly into the wedge of the two fixed sides makes all four constraints strict. This proves
$$
               X_\lambda\in\operatorname{int}\mathcal F
                  \quad(\lambda>1,\ X\in\mathcal F).                  \tag{8}
$$

Now fix $X_0,X_1\in\mathcal F$ and let $Z$ range over their segment. The direction $u=(Z-B)/|Z-B|$ runs over an arc of angle less than $\pi$ inside the open angle $CBA$. The strip parallel to $u$ between the lines through $C,A$ has width
$$
                         w(u)=|\det(C-A,u)|.
$$
At either endpoint this strip contains the quadrilateral. Its width must be **strictly** greater than two. Equality would force the unit disk to touch both lines, each of which meets that quadrilateral only at a corner. On the arc the determinant has constant nonzero sign, so the width as a function of direction angle has second derivative $-w$ and takes its minimum at an endpoint. Hence the widths exceed two uniformly on the segment.

For large $\lambda$, the triangle with vertices $C,A,Z_\lambda$ has inradius tending uniformly to $w(u)/2$. Indeed, its doubled area divided by $\lambda |Z-B|$ tends uniformly to $w(u)$, and its perimeter divided by the same quantity tends uniformly to two. Here $|Z-B|$ is bounded away from zero by compactness and $Z\in\mathcal D$. The triangle lies in $CBAZ_\lambda$. It follows that the whole dilated segment lies in $\mathcal F$ for sufficiently large $\lambda$.

Let $\lambda_*\ge1$ be the least dilation factor at least one putting the entire segment in $\mathcal F$. The minimum exists by relative closedness and the domain inequalities. If $\lambda_*>1$, its endpoints are interior by (8). Every point on that segment must then be interior. Indeed, the interior points form a relatively open subset of the segment, and also a relatively closed one. At an interior parameter in its closure, take a small convex neighborhood for the feasible set. Write the limit point as a strict convex combination of a nearby interior point of the segment and a feasible point slightly beyond the limit in the same neighborhood. The combination is interior, proving relative closedness. Both endpoints were already interior. Compactness now permits a slightly smaller dilation, a contradiction. Therefore $\lambda_*=1$ and the theorem follows. $\square$

## 6. Fixed-order boundary cases

The theorem extends to $\overline{\mathcal D}$, with weak inequalities in the three conditions on $\alpha,\beta$ and with the radius taken in the convex hull. Indeed, the inradius is continuous as $X$ varies. The support functions of the hulls change by at most the displacement of $X$ on unit directions. By the supporting half-plane characterization of a convex set, shrinking a contained disk by this displacement, when its radius permits, keeps it inside the other hull. This proves the claimed continuity in both directions.

Given two weakly admissible points with inradii at least $r>0$, approximate them by points of $\mathcal D$. For any $0<r'<r$, both approximants have inradii at least $r'$ once sufficiently close. Apply the strict-domain theorem to their segment, pass to the limit and let $r'$ increase to $r$. If distinct vertices are required, omitting $X=C$ and $X=A$ preserves convexity because those points are extreme points of $\overline{\mathcal D}$.

If instead the three distinct fixed vertices are collinear with $B$ between $C$ and $A$, weak convexity with the specified orientation gives a triangle on the base $CA$. On the admissible half-plane the doubled area is affine in $X$ and the perimeter is convex. The doubled area minus $r$ times the perimeter is therefore concave, so its nonnegative set is convex. With three fixed distinct collinear vertices in any other order no positive-area convex quadrilateral with that boundary order is possible.

## Literature check and scope

The original question is in Section 4 of [the authors' journal paper](https://doi.org/10.1006/jagm.1998.0984). A December 2026 search for a resolution under quadrilateral inradius, convex feasible regions, moving-vertex quasiconcavity and mesh smoothing, including citation-title searches for that paper, did not identify one. This is a limited search. The proof makes no priority claim.
