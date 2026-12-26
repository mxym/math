# Removing all zeros of a nonclosed one-form by an exact perturbation

**Yongxian Zhang** · AI-assisted research draft. Independent peer review and formal verification are pending. No priority claim is made.

## 1. Statement

**Theorem.** Let $M$ be a connected closed smooth manifold and $\alpha$ a smooth real one-form on $M$ such that $d\alpha$ is nonzero somewhere. There exists a smooth real function $f$ on $M$ for which $\alpha+df$ is nowhere zero **if and only if** $\chi(M)=0$.

This answers [S. Tabachnikov, Conjecture 3.2 in the 2005 preprint](https://arxiv.org/pdf/math/0504484#page=13) of [*Existence and nonexistence of skew branes*, 2010](https://doi.org/10.1007/s11784-010-0015-y), with the usual connectedness convention. The [companion note](proof.md) treats the geometric conjecture and gives a shorter argument for the one-form problem on odd-dimensional projective spaces.

A nonvanishing covector field gives a nonvanishing vector field by a metric, proving necessity. For sufficiency we use the classical converse to Poincaré–Hopf, that a connected closed smooth manifold of Euler characteristic zero admits a smooth nowhere-zero vector field. Our construction works for orientable and nonorientable manifolds.

The hypothesis $d\alpha\not\equiv0$ concerns the exterior derivative. A nonexact closed one-form is outside this theorem. In dimension one the stated hypothesis is impossible. On a circle the analogous question for an arbitrary one-form is settled by its period, as in Remark 3.1 of the cited preprint.

If a convention allows disconnected manifolds, the stated sufficiency applies component by component when every component has Euler characteristic zero and $d\alpha$ is nonzero somewhere on each. Mere vanishing of the total Euler characteristic and nonclosedness on one component are insufficient. For example take two tori, a nonclosed form on the first and zero on the second. Every exact perturbation has a zero on the second.

## 2. An averaging criterion

Let $X$ be a smooth vector field on a compact manifold, with flow $\varphi_t$. Set $a=\alpha(X)$. Suppose that for each $p$ the integral
$$
                          \int_0^t a(\varphi_s p)\,ds
$$
is positive for some positive time $t$, which may depend on $p$.

Then there is one time $T$ for which the integral is positive at every point. Indeed by continuity and compactness we can choose finitely many positive times $t_j$ and a number $\eta>0$ so that at each point some $t_j$ gives an integral at least $\eta$. Put $B=\max t_j$. Along any orbit concatenate such intervals, starting a new one while the remaining time is at least $B$. This ends after finitely many steps since $\min t_j>0$. At least $(T-B)/B$ intervals are completed and the remainder contributes at worst $-B\|a\|_\infty$. Large $T$ works uniformly.

For such a $T$ set
$$
           f(p)=\frac1T\int_0^T(T-s)a(\varphi_s p)\,ds.
$$
This is smooth and differentiation along $X$ gives
$$
             (\alpha+df)(X)(p)=\frac1T\int_0^T a(\varphi_s p)\,ds>0. \tag{1}
$$
We shall construct $X$ with every forward trajectory asymptotic, with a phase, to a periodic trajectory on which the integral of $\alpha$ is positive. Then the long-time average at each starting point tends to the positive average on the corresponding periodic trajectory. This certainly meets the criterion.

## 3. The surface case

A connected closed surface with Euler characteristic zero is the torus or the Klein bottle. View either as the mapping torus of the identity or a reflection of a circle, with base coordinate $\theta$ of period $2\pi$. The function $H=\cos\theta$ has two critical circles, with nondegenerate normal Hessian.

Move one marked point of each circle into the open set where $d\alpha\ne0$ by an isotopy of the surface. This can be done one point at a time by flows in coordinate balls along paths avoiding the other marked point. At each moved point a nonzero two-form pairs the circle tangent nontrivially with a suitable transverse vector. A vector field $Z$ supported close to that point can therefore be chosen so that
$$
       \left.\frac{d}{ds}\right|_{s=0}\int_{\Phi_s(C)}\alpha
                          =\int_C\iota_Z d\alpha\ne0
$$
for the flow $\Phi_s$ of $Z$, by the Lie derivative formula. Use disjoint supports for the two circles. This ensures both periods are nonzero after small motions. Transport $H$ by the same diffeomorphism.

Prescribe $g$ on each critical circle so that $(\alpha+dg)$ restricted to it is its constant mean in a periodic coordinate. This is possible by integrating a zero-mean difference. Extend $g$ smoothly by tubular neighborhoods and cutoffs. Near each critical circle use local product coordinates transported from the mapping torus. The fiber direction annihilates $dH$ and pairs nontrivially with $\alpha+dg$ near the circle by continuity. Outside these neighborhoods $|dH|$ has a positive lower bound. Thus $f=g+\lambda H$ works for sufficiently large $\lambda>0$.

## 4. Disjoint flow boxes meeting every orbit

Assume from now on that $\dim M=d+1\ge3$, and choose a smooth nowhere-zero field $X_0$ by $\chi(M)=0$. We give the flow construction in detail. It uses the plug method of [F. W. Wilson Jr., *On the minimal sets of non-singular vector fields*, Annals of Mathematics 84 (1966), 529–536](https://doi.org/10.2307/1970458). The version here has families of periodic circles. We need control of their orientations and locations.

Write $\varphi^0$ for the flow of $X_0$. Take finitely many flow boxes
$$
      F_i:(-3,3)^d\times(-3\tau_i,3\tau_i)\longrightarrow M
$$
with time derivative $X_0$, whose inner boxes $(-1,1)^d\times(-\tau_i,\tau_i)$ cover $M$. Put $0<\delta<\min_i\tau_i/4$. We will find finitely many disjoint compact flow boxes, each with a central transverse window, so that every forward $X_0$ orbit passes through a window. The windows fit well inside the transverse extent of each box.

Fix $C=100$. For sufficiently small $r>0$, in each chart take centers $a$ on the grid $r\mathbb Z^d$ within $[-1-r,1+r]^d$. The cubes of radius $r$ in the sup norm about these centers cover $[-1,1]^d$. For each $(i,a)$ choose a time $s_{ia}\in[-\delta,\delta]$ so that all the expanded transverse disks
$$
                  F_i(a+[-Cr,Cr]^d,s_{ia})                         \tag{2}
$$
are pairwise disjoint.

Here is the choice argument. Assign the times in any order. If a trial disk at time $s$ meets an already assigned disk in chart $j$ at time $s_{jb}$, flowing by $-s$ gives
$$
                 F_i(x,0)=F_j(y,s_{jb}-s),
$$
with $|x-a|_\infty,|y-b|_\infty\le Cr$ and $|s_{jb}-s|\le2\delta$. For fixed $i,a,j$, all possible pairs $(y,s_{jb}-s)$ have diameter $O(r)$ uniformly in the assignments. Indeed they are values of $F_j^{-1}F_i(x,0)$ with $x$ in one cube, restricted to the compact overlap given by $|x|_\infty,|y|_\infty\le2$ and time difference at most $2\delta$. The smooth transition is locally Lipschitz with a uniform bound for sufficiently close points on that compact subset, by a finite cover. Hence only a bounded number of grid centers $b$ are possible in chart $j$, independently of $r$. For each such center the excluded $s$ lie in an interval of length $O(r)$. The finitely many charts together exclude total length $O(r)<2\delta$. This proves (2) by induction.

Thicken the finitely many disjoint compact disks (2) by a common sufficiently small time interval $[-2h,2h]$ to get disjoint compact flow boxes. The transverse windows are the corresponding cubes of radius $r$ at time $s_{ia}$. Every forward $X_0$ orbit passes through a window at arbitrarily large positive times. Indeed a point far along the orbit is $F_i(x,t)$ in some inner box. Choose $a$ with $|x-a|_\infty\le r$. Changing the time by the bounded amount $s_{ia}-t$ gives a window point.


## 5. A local flow with periodic limiting circles

Use coordinates $(x_1,x_2,w,z)$ on each of these boxes, with $w\in\mathbb R^{d-2}$ omitted if $d=2$. For the transverse coordinate $a+u$ in the previous chart set
$$
                (x_1,x_2,w)=(1,0,0)+u/(20r).
$$
Let $z$ be the time relative to $s_{ia}$ divided by $h$, so $-2\le z\le2$ and $X_0=h^{-1}\partial_z$. The windows have $z=0$, $|x_1-1|,|x_2|,|w|_\infty\le1/20$. Write $R=\sqrt{x_1^2+x_2^2}$ and $\partial_\theta=-x_2\partial_{x_1}+x_1\partial_{x_2}$.

Take smooth functions with the following properties. They may be constructed by ordinary plateau cutoffs.

- $0\le c(R,w)\le1$ is one exactly on $3/4\le R\le5/4$, $|w|_\infty\le1/4$, and has support in $1/2<R<3/2$, $|w|_\infty<1/2$.
- $0\le b(z)\le1$ is even with compact support in $(-2,2)$ and is one exactly at $z=\pm1$.
- $v(z)$ is odd with compact support in $(-2,2)$, equal to $1$ near $-1$ and $-1$ near $1$.

Inside the box replace $X_0$ by
$$
              X_1=\frac1h\big((1-cb)\partial_z+c\,v\partial_\theta\big).
                                                                    \tag{3}
$$
Outside the boxes keep $X_0$. Formula (3) agrees with $X_0$ near the box boundary and is smooth at the polar axis because $c$ vanishes near it. The field never vanishes. If $1-cb=0$ then $c=1$ and $z=\pm1$, where $v\ne0$ and $R>0$.

Both $R$ and $w$ are constant along an orbit within a box. If $c<1$ an orbit entering at $z=-2$ exits at $z=2$ in finite time. Its total change of angle is
$$
                  \int_{-2}^{2}\frac{c\,v(z)}{1-cb(z)}\,dz=0
$$
by oddness, with the axis itself unchanged. Thus exiting points are exactly those of the old straight-through flow. If $c=1$, an entering orbit approaches $z=-1$ and stays in the box. In particular all the transverse coordinates of the original windows lie in this region. A trajectory starting between $-1$ and $1$ with $c=1$ approaches $1$. Those starting at the limiting levels are periodic circles. A trajectory starting above $1$ exits if it does not already lie on a limiting level. Whenever $z$ tends to one of the limiting levels with $c=1$, the angular velocity eventually equals the constant angular velocity on its limiting circle. Thus convergence is with a phase.

Every forward trajectory either approaches such a circle or, after possibly leaving its initial box, follows the $X_0$ orbit between boxes, with each complete passage through a box restoring the original exit point. The latter pattern cannot continue indefinitely. The old forward orbit must eventually hit a central window of Section 4, and the corresponding entrance to its box is trapped. For clarity, a bounded old time interval has only finitely many complete box passages since each takes time $4h$. Passages along the side boundaries require no change. Taking a window sufficiently far along the old orbit ensures its entire passage would start after the initial point. This proves the claimed forward asymptotics for $X_1$.

## 6. Giving all the limiting circles positive periods

In each box there are two compact families of periodic circles, at $z=-1$ and $z=1$, parametrized by
$$
                      3/4\le R\le5/4,\qquad |w|_\infty\le1/4 .
$$
The first runs counterclockwise and the second clockwise in the $(x_1,x_2)$ plane. Each circle bounds its horizontal planar disk in the box at the same fixed $w,z$. All the disks of a given family lie in one compact rectangular neighborhood of the center $(0,0,0,\pm1)$ in this chart. We may choose these rectangles with transverse ranges $|x_i|\le3/2$, $|w|_\infty\le1/2$, and $z$ within $1/4$ of the indicated level. They have pairwise disjoint slightly enlarged neighborhoods, still inside the boxes.

There is a diffeomorphism $\Psi$ of $M$ making the integrals of $\Psi^*\alpha$ positive on **all** of these oriented circles. Here are the details.

First choose distinct target points in the open set where $d\alpha\ne0$, one for each family. There is a diffeomorphism $\Psi_0$ moving the finitely many centers to these targets, by the same path and local flow argument as for the surface case. Compose near each target with a local rotation so that
$$
       (\Psi_0^*d\alpha)(\partial_{x_1},\partial_{x_2})
$$
at the original center is positive for the counterclockwise family and negative for the clockwise family. This uses dimension at least three. A rotation can send an oriented orthonormal two-frame to either orientation of a chosen two-plane, by changing a complementary direction as well. More explicitly, take an oriented orthonormal frame of the image plane of the indicated coordinate vectors with their order, send it to a frame on which $d\alpha$ has the desired sign, and extend the two frames to oriented bases in local coordinates. A path of rotations realized by a cutoff vector field fixes the target and implements this derivative. By continuity the sign is strict on a small neighborhood of each center.

Before applying $\Psi_0$, shrink each entire rectangle into that small neighborhood by a positive homothety about its center in its original box coordinates. Such homotheties on the rectangles extend simultaneously to a diffeomorphism $\Psi_1$ of $M$. Use the time maps of inward linear radial fields cut off outside the disjoint enlarged rectangles. Inside a rectangle the contracting paths stay in it. The two coordinate vectors in the horizontal plane are multiplied by the same positive scale factor. Hence $\Psi=\Psi_0\circ\Psi_1$ has the prescribed sign for $\Psi^*d\alpha$ on every spanning disk, throughout each family.

By Stokes' theorem each periodic circle, oriented by $X_1$, now has strictly positive integral of $\Psi^*\alpha$. The two opposite directions in one box cause no cancellation because the families occupy disjoint levels and their disks have been treated separately.

Use the vector field $X=\Psi_*X_1$. Every forward trajectory is asymptotic to a periodic trajectory with positive $\alpha$ integral. Equation (1) furnishes the required smooth $f$. $\square$

## Scope of the construction

This proof prescribes an exact perturbation of the given one-form. Neither $d\alpha$ nor any integral along a closed curve is changed. The auxiliary diffeomorphism moves the flow used to test positivity. The argument uses no recurrence or classification theorem for three-dimensional flows.
