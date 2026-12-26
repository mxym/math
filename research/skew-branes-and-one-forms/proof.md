# Skew sections over every noncentrally symmetric strictly convex hypersurface of odd dimension

**Yongxian Zhang** · AI-assisted research draft. Independent peer review and formal verification are pending. No priority claim is made.

## 1. Statement and background

**Theorem.** Let $M=\partial K\subset\mathbb R^{2n}$ be a smooth closed strictly convex hypersurface, $n\ge1$. There exists a smooth function $F:M\to\mathbb R$ whose graph in $\mathbb R^{2n+1}$ has no pair of parallel tangent spaces at distinct points **if and only if** $K$ is not centrally symmetric.

Here $K$ is a convex body and strict convexity means that its boundary contains no nontrivial line segment. The proof allows vanishing principal curvatures. Graph heights can be scaled by any nonzero constant.

S. Tabachnikov asked for the positive implication in [Problem 5 of the 2003 paper](https://arxiv.org/pdf/math/0302263#page=12) and stated it as [Conjecture 3.1 of the 2005 preprint](https://arxiv.org/pdf/math/0504484#page=12) of [*Existence and nonexistence of skew branes*, 2010](https://doi.org/10.1007/s11784-010-0015-y). We use the numbering of the preprint. The case of curves with positive curvature is the cylinder lemma of [Ghomi and Solomon](https://arxiv.org/abs/math/0205222). Tabachnikov already derived the even–odd reduction and used a function with critical Hopf circles to construct particular skew spheres. See [Section 3.1](https://arxiv.org/pdf/math/0504484#page=9).

The key here is to move the critical circles so that a prescribed one-form has nonzero integral on each of them. This proves the projective-space case of Tabachnikov's [Conjecture 3.2](https://arxiv.org/pdf/math/0504484#page=13), which suffices for Conjecture 3.1 when the second fundamental form is positive definite. To include strictly convex boundaries whose Gauss maps can have singularities, we also give a correction to the graph height and treat two possible degeneracies of the antipodal shape operators. The [second note](one-forms.md) proves Conjecture 3.2 for general connected closed manifolds by a flow argument, including a discussion of the disconnected convention.

## 2. Avoiding zeros by moving critical circles

Write $X=\mathbb{RP}^{2n-1}$. Give $X$ the round quotient metric. Its covering sphere is $S^{2n-1}\subset\mathbb C^n$.

**Lemma 1.** Suppose a smooth function $H$ on a closed manifold has critical set a finite disjoint union of embedded circles and has nondegenerate Hessian normal to each circle. Let $\alpha$ be a bounded covector field continuous on a neighborhood of these circles, with nonzero integral on each of them. There is a smooth function $g$ such that
$$
                    W^\flat=d(g+\lambda H)+\alpha
$$
has norm uniformly bounded away from zero for all sufficiently large $\lambda$. For such a fixed $\lambda$ there is also a smooth vector field $Y$ with $W^\flat(Y)$ uniformly positive. Here $W^\flat$ denotes the covector dual to $W$ for any fixed smooth metric.

**Proof.** On each critical circle choose a periodic coordinate of period one, and write the restriction of $\alpha$ as $a(t)\,dt$. Choose a smooth approximation $\widetilde a$ close enough in uniform norm. Prescribe
$$
                 g'(t)=\int_0^1\widetilde a(s)\,ds-\widetilde a(t).
$$
This has zero integral, and $a+g'$ is uniformly close to the nonzero mean of $a$. Extend the resulting functions smoothly to the manifold using disjoint tubular neighborhoods and cutoffs.

Near every point of a critical circle the Morse–Bott lemma gives coordinates with $H$ a constant plus a nondegenerate quadratic form in the normal variables alone. The coordinate vector in the circle direction therefore annihilates $dH$. After possibly changing its sign, it pairs strictly positively with $dg+\alpha$ on a neighborhood, by continuity. Use finitely many such neighborhoods, with positive lower bounds, to cover the critical set. On the compact complement $|dH|$ has a positive lower bound. There $Y=\nabla H$ pairs uniformly positively with $d(g+\lambda H)+\alpha$ for large $\lambda$, since $\alpha$ is bounded. The complement can be enlarged slightly while retaining a positive lower bound for $|dH|$. A smooth partition of unity combines these local vector fields. This gives the stated uniform positivity and, since the fields are bounded, the norm bound. $\square$

**Lemma 2.** If a smooth one-form $\alpha$ on $X$ satisfies $d\alpha\ne0$ somewhere, then there is a smooth $G$ on $X$ for which $dG+\alpha$ never vanishes.

**Proof.** In this case $n\ge2$. For distinct real numbers $a_j$ start with
$$
                        H_0([z])=\sum_{j=1}^n a_j|z_j|^2
                        \qquad (|z|=1).
$$
The critical circles are the coordinate complex lines intersected with the unit sphere and taken modulo sign. Near circle $j$, using its phase and the other complex coordinates, $H_0=a_j+\sum_{k\ne j}(a_k-a_j)|z_k|^2$. In particular these circles have the required normal Hessians.

We recall the elementary freedom to move a finite set of distinct marked points to any prescribed distinct targets on a connected smooth manifold of dimension at least two by a diffeomorphism isotopic to the identity. One may first move to intermediate points disjoint from both lists, then move points one at a time along paths avoiding the remaining marked points. Flows supported in small coordinate balls along these paths perform the moves. The tangent line at a moved point can also be prescribed by a local rotation with cutoff.

Choose one marked point on each circle, move them to distinct points where $d\alpha\ne0$ and arrange that the tangent to the moved circle is not in the kernel of $d\alpha$ there. If an integral is zero, take a vector field $Z$ supported close to the marked point, disjoint from the other circles, such that $d\alpha(Z,\dot C)$ has one sign and is nonzero on part of the arc. Its flow $\Phi_s$ satisfies
$$
             \left.\frac{d}{ds}\right|_{s=0}\int_{\Phi_s(C)}\alpha
                         =\int_C \iota_Z d\alpha\ne0,
$$
by the Lie derivative formula and integration around the closed curve. A small displacement now makes the integral nonzero. Doing this independently for every circle produces a diffeomorphism $\Phi$. Apply Lemma 1 to $H=H_0\circ\Phi^{-1}$ and take $G=g+\lambda H$. $\square$

Both lemmas apply without any invariance under the original Hopf flow. For later use, each moved critical circle in $X$ still lifts to **one connected circle** on the sphere. This is true before moving and is preserved by lifting the isotopy.


## 3. Shape operators and a correction at flat directions

Let $\nu$ be the outward unit normal of $M$. It is a smooth bijection onto $S^{2n-1}$, since each supporting hyperplane has just one point of contact. Its inverse $p$ is continuous. Write
$$
       p=p(u),\qquad q=p(-u),\qquad
       S=d\nu_p,\qquad R=d\nu_q,\qquad A=S+R .
$$
All three tangent hyperplanes at $p,q,u$ are identified with $u^\perp$. In the convention of outward normal derivative, $S,R$ are self-adjoint positive semidefinite operators, by convexity. They are continuous in $u$ even where the inverse Gauss map is not smooth. The set $\Omega$ where $S,R$ are both positive definite is open and dense. Indeed the critical values of $\nu$ and their antipodes form a closed null set by compactness and Sard's theorem. On $\Omega$ all these data are smooth.

Any pair of parallel graph tangent spaces must project to parallel tangent hyperplanes to $M$, hence arise from $p,q$ as above. At these points the tangent spaces to the graph are graphs of linear forms on the same hyperplane. Thus the condition on a height $F$ is precisely
$$
                D_F(u):=\nabla_M F(p)-\nabla_M F(q)\ne0
                \qquad\text{for all }u.                           \tag{1}
$$
If $M$ has center $c$, the function $F(p)+F(2c-p)$ has a critical point on $M$. At that point its gradient is $D_F$, so (1) is impossible. Assume from here on that $M$ is not centrally symmetric.

The lift of a function on $X$ is even. The lift of a tangent vector field is odd as an ambient vector-valued function on the sphere. We use the same symbol for a function or field and its lift. For a smooth even $G$ and a smooth odd $\phi$ on the sphere, the chain rule gives
$$
      D_{(G+\phi)\circ\nu}=A\nabla G+(S-R)\nabla\phi.               \tag{2}
$$
The gradients on the right are spherical. The formula uses only derivatives of the forward Gauss map.

**Lemma 3.** Suppose a smooth height $F_0$ satisfies $D_{F_0}=AW$ where $W(u)\in u^\perp$ is a bounded odd field. Suppose there is a smooth odd tangent field $Y$ with $W\cdot Y\ge c_*>0$ everywhere. Then some smooth height satisfies (1).

**Proof.** Set $h(p)=p\cdot Y(\nu(p))$ on $M$. Since $Y$ is odd, its ambient-valued derivative on the common tangent hyperplane is the same at $u$ and $-u$. Differentiation gives
$$
            D_h=2Y+S(dY_u)^*p-R(dY_u)^*q,
$$
where the adjoint maps ambient vectors to $u^\perp$. Let $E=W\cdot AW$. The error in $W\cdot D_h$ relative to $2W\cdot Y$ has absolute value at most $C\sqrt E$ for a fixed $C$. Indeed $p,q,dY$ are bounded and $|SW|^2\le\|S\|W\cdot SW$, with the same estimate for $R$. Hence
$$
        W\cdot D_{F_0+\epsilon h}
         \ge E+2\epsilon c_*-\epsilon C\sqrt E
         \ge 2\epsilon c_*-\epsilon^2 C^2/4>0
$$
for sufficiently small positive $\epsilon$. This proves (1), even if $W$ itself is discontinuous or $A$ vanishes. $\square$

## 4. The case of a nonscalar operator

On $\Omega$ put
$$
                         B=A^{-1}(S-R).
$$
It changes sign under $u\mapsto-u$. Suppose $B$ is not a scalar multiple of the identity at some $u_0\in\Omega$.

There is a smooth odd $\phi$ supported in a pair of small antipodal neighborhoods in $\Omega$ such that the form dual to $B\nabla\phi$ is not closed. To see this in orthonormal normal coordinates at $u_0$, take $d\phi(u_0)=0$ and prescribe a symmetric Hessian $L$. The derivative matrix of $B\nabla\phi$ there is $BL$. If this were symmetric for every symmetric $L$, taking $L=I$ would give $B=B^T$. Then $B$ would commute with every symmetric matrix, making it scalar. For instance, commuting with all rank-one orthogonal projections preserves every line. Choose $L$ so that $BL$ is nonsymmetric, realize the prescribed jet with a cutoff, and extend by oddness.

Extend $B\nabla\phi$ by zero away from these neighborhoods. It is a smooth odd tangent field, hence dual to a one-form $\alpha$ on $X$. Lemma 2 gives a smooth $G$ on $X$ such that
$$
                        W=\nabla G+B\nabla\phi
$$
never vanishes. Equation (2) says $D_{F_0}=AW$ for $F_0=(G+\phi)\circ\nu$, also outside $\Omega$ where both terms involving $\phi$ vanish. Apply Lemma 3 with $Y=W$.


## 5. The scalar case with different antipodal shape operators

It remains to consider the case where $B$ is scalar everywhere on $\Omega$. Set
$$
 b(u)=
 \begin{cases}
   \operatorname{tr}(S-R)/\operatorname{tr}(S+R), & \operatorname{tr}(S+R)>0,\\
   0, & \operatorname{tr}(S+R)=0.
 \end{cases}
$$
Then $b$ is odd and $|b|\le1$. We have $S-R=bA$ on $\Omega$, and by continuity on the set of positive denominator. At zero denominator both operators vanish, so the identity is global.

Suppose $S\ne R$ somewhere. Then $b$ has strict constant sign on some small open ball $U\subset\Omega$ disjoint from its antipode. Move the critical circles of $H_0$ on $X$ so each meets the image of $U$. For $n=1$ there is only one circle, namely $X$ itself, and no movement is needed. Denote the resulting function by $H$.

On each lifted critical circle choose a short arc inside $U$. Define an odd function $\phi$ there and on the rest of this lifted circle as follows. Give the circle an orientation. In traversing the chosen arc increase smoothly from $-1$ to $1$, with derivative supported inside the arc and nonnegative in the chosen orientation. Keep the value $1$ up to the antipodal arc and use the odd extension on the other half. The involution on the connected lift acts by a half turn in an arclength parameter. This defines a smooth odd function on the whole circle.

Extend to disjoint antipodally invariant tubular neighborhoods of the lifted circles, constant on the normal fibers near each circle, then multiply by invariant cutoffs to extend by zero. Use sufficiently narrow neighborhoods that, **near the critical circles**, the support of $d\phi$ is contained in $U\cup(-U)$. Such neighborhoods exist since the transition arcs were chosen with derivative supports compactly inside those balls. No support restriction away from the circles is needed.

The form $b\,d\phi$ is invariant under the antipodal map, bounded on the sphere and smooth near every critical circle. On each lifted circle it has nonzero integral. On the first arc $b$ has fixed nonzero sign and $d\phi$ has a nonzero integral of fixed sign. The antipodal arc gives an equal contribution. Its integral on the quotient circle is half the sum. We can therefore apply Lemma 1 to the descended field. Write $G=g+\lambda H$. We obtain
$$
                         W=\nabla G+b\nabla\phi
$$
and a smooth odd field $Y$ pairing uniformly positively with it. From (2),
$D_{(G+\phi)\circ\nu}=AW$, including at points where the definition of $b$ required zero denominator. Lemma 3 gives (1).

## 6. Equal shape operators everywhere

Finally suppose $S=R$ everywhere. Define the continuous even midpoint map
$$
                         m(u)=\frac{p(u)+p(-u)}2 .
$$
It cannot be constant, since a constant value would be a center of symmetry of $M$. Choose a real linear functional $L$ on $\mathbb R^{2n}$ such that $l(u)=L(m(u))$ is nonconstant. View $l$ as a continuous function on $X$.

There are two nonempty open sets on $X$ on which the ranges of $l$ are strictly separated. Move two distinct marked points of each critical circle of $H_0$ into these two sets, one point into each, again using the identity if $n=1$. Write $H$ for the resulting function. There is a smooth $\sigma$ on $X$ such that $l\,d\sigma$ has nonzero integral on every critical circle. Indeed on each oriented circle prescribe the derivative of $\sigma$ to be a smooth nonnegative pulse of integral one in the higher set minus another such pulse in the lower set. This integrates to a periodic function, and strict separation gives a positive weighted integral. Extend to $X$ by tubular neighborhoods and cutoffs.

Apply Lemma 1 to $l\,d\sigma$ and set $G=g+\lambda H$. This yields a field
$$
                        W=\nabla G+l\nabla\sigma
$$
and a smooth odd field $Y$ pairing uniformly positively with it. Use the height
$$
                  F_0(p)=G(\nu(p))+L(p)\,\sigma(\nu(p)).
$$
The terms differentiating the linear factor cancel in $D_{F_0}$ because $\sigma$ is even and $p,q$ have the same tangent hyperplane. Since $S=R$, the remaining terms give
$$
                D_{F_0}=A\nabla G+(L(p)+L(q))S\nabla\sigma=AW .
$$
Lemma 3 now finishes the proof. $\square$

## Scope and checks

The last two cases avoid any differentiability assumption on the inverse Gauss map at singular normals. In particular, the proof uses no conclusion that equal shape operators on the regular set force central symmetry. The [checker](verify.py) verifies finite algebraic identities used in the reductions. It does not verify the differential-topological arguments.
