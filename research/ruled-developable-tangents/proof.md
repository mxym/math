# Parallel tangents on ruled developable disks without a genericity hypothesis

**Yongxian Zhang** · AI-assisted research draft. Independent peer review and formal verification are pending. No priority claim is made.

## 1. The problem

In [*On skew loops, skew branes and quadratic hypersurfaces*](https://doi.org/10.17323/1609-4514-2003-3-2-681-690), Mosc. Math. J. 3 (2003), S. Tabachnikov proves [Theorem 3](https://arxiv.org/pdf/math/0302263#page=3) for generic immersed closed curves on ruled developable disks. [Problem 6](https://arxiv.org/pdf/math/0302263#page=12) asks if the genericity hypotheses in Theorems 1 and 3 can be dropped. [B. Solomon](https://arxiv.org/abs/math/0412197) treated the hyperquadric question of Theorem 1. We give an affirmative answer for the ruled developable problem of Theorem 3.

**Theorem.** On a smooth regular ruled developable disk in $\mathbb R^3$, every regular closed $C^1$ curve has parallel tangent lines at two distinct parameters. In the ruling parametrization the two points can be taken on the same generator, with distinct positions on it.

We use the usual smooth one-parameter family of straight generators, as in [Tabachnikov's proof of Theorem 3 and Lemma 3.1](https://arxiv.org/pdf/math/0302263#page=9). Explicitly, the ruled patch has the form
$$
                       R(t,s)=a(t)+s\,d(t),\qquad |d(t)|=1,         \tag{1}
$$
on a connected regular parameter domain, with tangent plane constant along each generator. We need only that the curve be given by periodic coordinates $(t(u),s(u))$ in such a patch. A circular parameter for the generators lifts to a real one on a disk by simple connectivity. The proof handles a curve meeting the boundary of a regular patch as well. Section 4 gives a separate local argument for removing genericity when using the generic same-leaf conclusion.

The ruling matters. [Remark 3.3](https://arxiv.org/pdf/math/0302263#page=11) gives a developable disk with flat regions but without a continuous ruling, where a skew loop can occur.

## 2. A shift preserving tangent directions

Write $e(t)$ for a unit tangent vector in the ruling plane perpendicular to $d(t)$. The generator parameter varies in an interval, so a smooth choice is possible. Equivalently the line of $e(t)$ is spanned by the orthogonal projection of $a'(t)+s\,d'(t)$ onto $d(t)^\perp$. This line is independent of $s$ by developability, and $d'(t)$ is parallel to it because $|d|=1$. Write
$$
    d'(t)=b(t)e(t),\qquad
    R_t=c(t)d(t)+q(t,s)e(t),\qquad q(t,s)=q_0(t)+s b(t).
$$
The coefficient $q$ does not vanish by regularity. By connectedness we choose $e$ so $q>0$.

Take the closed curve $\gamma(u)=R(t(u),s(u))$, and cut its parameter circle at a point to be specified shortly. On the resulting interval define a positive function $h$ by
$$
                 \frac{h'}h=
                     \frac{b(t)}{q(t,s)}\big(s'+c(t)t'\big),
                 \qquad h(0)=1.                                   \tag{2}
$$
Primes on functions of the curve parameter here mean $d/du$. The equation has a positive $C^1$ solution by integration. We do not require the two endpoint values of $h$ to agree.

For a constant $\delta$, consider the displacement along the generator
$$
       \gamma_\delta(u)=R(t(u),s(u)+\delta h(u))
                       =\gamma(u)+\delta h(u)d(t(u)).
$$
This expression can be evaluated on the full line even if part of the shifted curve lies outside the given patch. Differentiating and using (2) gives
$$
 \begin{aligned}
    \gamma'&=(s'+ct')d+qt'e,\\
    \gamma_\delta'
       &=(s'+ct'+\delta h')d+(q+\delta hb)t'e
         =\frac{q(t,s+\delta h)}{q(t,s)}\,\gamma'.                  \tag{3}
 \end{aligned}
$$
In particular a shifted point lying on the original regular patch has a nonzero velocity parallel to the unshifted velocity. The different shifts at the two ends of the cut are harmless in the argument below.

## 3. Last contact

There are two parameters with the same $t$ and different $s$. Indeed, near a maximum of $t$ we have $t'=0$ at the maximum and $s'\ne0$ there, hence $s$ is strictly monotone on a small interval. If $t$ is constant on any subinterval, two points of that subinterval work immediately. Otherwise a level just below the maximum occurs on both sides in this small interval, with different $s$ values.

Make the cut in Section 2 at a global maximum of $s$, and identify the parameter interval with $[0,1]$. Over the compact set of pairs with $t(u)=t(v)$ take
$$
                      \delta_*=\max\frac{s(v)-s(u)}{h(u)}>0.
$$
For example the second parameter $v$ may be taken on the original circle. The first parameter $u$ of any maximizing pair belongs to the open interval $(0,1)$, since at either cut endpoint the numerator is nonpositive. The two parameters are distinct and
$$
             (t(u),s(u)+\delta_* h(u))=(t(v),s(v)).                 \tag{4}
$$

If the tangents at $u$ and $v$ were not parallel, (3) would say the shifted velocity at $u$ and the unshifted velocity at $v$ are linearly independent in the common tangent plane at (4). Since $R$ is regular there, the two columns of the derivative in $(u,v)$ of
$$
              (t(u)-t(v),\ s(u)+\delta h(u)-s(v))
$$
would be linearly independent. The implicit function theorem would continue (4) to larger $\delta$, contradicting maximality. Thus the tangents are parallel. $\square$

This argument needs neither a bound on the number of tangencies to the rulings nor any hypothesis on the self-intersections of the curve. In particular the maximizing pair cannot collapse onto the diagonal, the obstruction to simply taking a limit of generic curves.


## 4. A local way to remove genericity for smooth curves

For completeness we record a second argument which only needs local ruling charts. It makes precise the passage from a generic **same-leaf** result to all smooth curves. Here a leaf is a connected straight ruling segment. Suppose that a smooth embedded ruled patch with such a foliation has the following property from the generic argument of [Tabachnikov, Lemma 3.1](https://arxiv.org/pdf/math/0302263#page=9). A $C^2$-dense family of smooth immersed closed curves has a pair of parallel tangents at distinct parameters on a common leaf. Then every smooth immersed closed curve in the interior has a pair of parallel tangents. The argument below does not need a single transverse label for all leaves.

Assume that a smooth immersion has no pair of parallel tangents. Transverse parameters, where the velocity is not along the ruling, are dense. Otherwise a nontrivial arc would lie in a single ruling and already give a pair.

### There can be only finitely many changes of transverse direction

Near any tangency use the coordinate $s$ along the ruling as curve parameter, since its derivative is nonzero there. The curve is a graph $t=t(s)$ in (1). Choose a compact subinterval with transverse endpoints in a slightly larger such chart and solve (2) there using $s$ as parameter. For all sufficiently small positive $\delta$ the function
$$
                  L_\delta(s)=s+\delta h(s)
$$
is increasing and takes values in the larger chart interval. Consider
$$
                  \Delta_\delta(s)=t(L_\delta(s))-t(s).
$$
Every zero is simple. Otherwise the curves
$$
        R(t(L_\delta(s)),L_\delta(s)),\qquad R(t(s),L_\delta(s))
$$
would agree in value and first derivative there. The tangent of the second is parallel by (3) to the original tangent at $s$. That of the first is parallel to the original tangent at $L_\delta(s)\ne s$, contradicting the assumption.

Now $\Delta_\delta/\delta\to h t'$ uniformly, so neither endpoint is a zero for small positive $\delta$. For each such $\delta$ there are finitely many zeros by simplicity and compactness, and their number is locally constant by the implicit function theorem. Hence it is constant for all sufficiently small positive $\delta$. The limiting function $ht'$ cannot have more strict sign alternations than this number, by the intermediate value theorem applied at any fixed finite list of alternating signs.

Consequently the interval splits into finitely many monotone pieces. Indeed the components of the open set where $t'\ne0$, in their order along the interval, have only finitely many successive blocks of equal sign. The gap between two such blocks is a point since $t'$ vanishes on no interval. On each piece $t$ is strictly monotone, even if it has stationary points inside the piece.

### Approximation that prevents collapse of a pair

Choose finitely many disjoint compact parameter intervals with transverse endpoints covering all tangencies in their interiors, each in a graph chart as above. To do this, subdivide the circle finely using the open cover by graph charts and the transverse set, with subdivision points chosen transverse. Shorten the selected subintervals slightly at their transverse ends.

On each interval choose a smooth function $v$ agreeing with $t$ near the endpoints, with the same directions of monotonicity on the pieces, and whose derivative has simple zeros precisely at the changes of direction. One construction takes $v'$ equal to a polynomial with simple roots at the change points, with overall sign chosen correctly, times a smooth positive factor. Choose the factor to match $t'$ divided by the polynomial on short endpoint collars, and to be small elsewhere. Then the integral of $|v'|$ on each monotone piece can be increased to the corresponding positive change of $t$ in absolute value by a bump in that piece. Integrate with the prescribed initial value. This gives the required matching.

Replace $t$ there by $(1-\epsilon)t+\epsilon v$ for small $\epsilon>0$. The derivative is nonzero away from the specified turns and the turns are nondegenerate, since the second derivative of $t$ at a minimum is nonnegative and at a maximum nonpositive. These smooth curves converge to the given one in $C^2$. For a sequence $\epsilon\downarrow0$, take generic curves sufficiently close in $C^2$ to the respective replacements. They still have precisely one nondegenerate turn near each specified change point, and no other tangencies to the rulings. This follows from the strict signs away from the turns and strict monotonicity of the derivative on small neighborhoods of the turns. The neighborhoods can be taken shrinking to the change points. Graph coordinates on the chosen intervals persist by the nonzero $s$ velocity.

Choose the promised same-leaf pair for each generic curve and pass to a convergent subsequence of parameter pairs. If the limiting parameters are distinct, their tangents are parallel by continuity. In the application to a putative skew curve, this is already a contradiction.

If they coincide, the short straight segment of the common leaf joining the two nearby positions is contained in one local ruling chart, by embeddedness. The limiting velocity must be along the ruling, since two parameters with equal $t$ force an intervening zero of the transverse derivative. By the controlled approximations the common limit is one of the specified turns. In its neighborhood there is exactly one turn. The two distinct parameters therefore lie on opposite sides, with nonzero opposite signs of $dt/ds$. But in the graph coordinate the tangent is
$$
                    (1+c\,dt/ds)d+q(dt/ds)e .
$$
Near the limiting tangency the first coefficient is positive, while $q>0$. The two tangent lines cannot be parallel because their slopes have opposite signs. This excludes collapse of a same-leaf pair.

In particular the generic same-leaf argument suffices to exclude any smooth skew curve, using only local ruling charts. The direct proof in Sections 2–3 gives the stronger $C^1$ conclusion and the same-generator statement in the one-parameter ruling model.
