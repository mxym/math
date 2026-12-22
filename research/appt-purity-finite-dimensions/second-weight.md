# Hyperplane bounds using two Schmidt weights

**Yongxian Zhang** · AI-assisted research draft. We combine the [two-point radial estimate](conditional-cubic.md) and [inner hyperplane comparison](schmidt-purity.md), allowing the reciprocal scales in the norm estimate to vary. The [integer check](second-weight-check.py) uses no numerical optimization.

**Theorem 1.** Let $Y=PWP$ for a block-positive operator $W$, $P=I-\psi\psi^*$, with $\psi$ a unit vector. Let $h,k$ be the largest and second largest squared Schmidt coefficients of $\psi$. If $h\le0.58$ and $m=k/(1-h)$ satisfies one of the following upper bounds, then $\|Y\|_{\rm F}\le v_*\mathrm{Tr}\,Y$ with the corresponding constant.

| Upper bound for $m$ | $v_*$ |
|---:|---:|
| $0.88$ | $2.28$ |
| $0.73$ | $\sqrt5$ |
| $0.70$ | $2.23$ |
| $0.65$ | $2.21$ |
| $0.60$ | $2.20$ |
| $0.56$ | $2.18$ |
| $0.52$ | $2.17$ |
| $0.50$ | $2.16$ |
| $0.47$ | $2.15$ |

## 1. Choice of scale

Use [the notation of the Schmidt purity argument](schmidt-purity.md#1-keeping-the-norm-on-the-inner-hyperplane). For $h\le1/5$ the [pairwise bound](hyperplane-pairs.md#4-an-improvement-from-triples-of-edges) with $H=1/5,\ p=3/10$ gives the smallest constant in the table. Otherwise $0.85\le x=\sqrt{(1-h)/h}\le2$. As before let $q=xr$, $c=e^*Ze$, $g=c+b_0+q$ and $H_0=1-h$. The inner hyperplane has largest weight $m\le0.88$. Its squared norm factor is at most $25/4$ by the [uniform bound](hyperplane-uniform.md) for $m\le4/5$ and [the sharp large-weight bound](hyperplane-sharp.md) afterwards, since $1+1/(2m(1-m))\le25/4$ on $[4/5,0.88]$.

In the [reciprocal scale proof of (4)](hyperplane-sharp.md#1-two-reciprocal-choices-of-scale) put $\theta=pq/2$ with $p=1/(1-\nu)$, $0\le\nu<1$. That calculation gives
$$
 \begin{aligned}
 \|Z\|_{\rm F}^2
 &\le (g+(p+1/p-2)q/2)^2-pqc-p^2q^2/4+q^2/(4p^2)\\
 &=g^2-qc-\nu gq+\tfrac12\nu^2 q^2+\frac{\nu}{1-\nu} b_0 q . \tag{1}
 \end{aligned}
$$
At $q=0$ use the limit $\theta\downarrow0$.

## 2. Scalar comparison

Put $K=v_*^2$. Use $v=(1-z^2)/(1+z^2)$, $w=2z/(1+z^2)$, $r=vL$, $l=1-hxv$ for $0\le z\le1$. With an upper bound $m_0$ for $m$, the new conditional estimate gives
$$
 \mathcal E\le4 Lg-4H_0 L(g-b_0/j)_+,\qquad
 j=\frac{14(1-m_0)}{15(1+2m_0 w)} .
$$
For a row with cap $M$ take $a=(1+\lfloor1000/\sqrt M\rfloor)/1000$. On the three successive intervals in $x$ with endpoints $0.85,a,1.691,2$ use $m_0=M,1/x^2,0.35$ respectively. These are valid by $k\le h$. We have $0<j\le0.61$.

Use the coefficients $A,B_f,C_f,D,E_f,F_f$ and the quadratics $P_f$ of [Section 2 of the Schmidt purity argument](schmidt-purity.md#2-two-intervals-for-the-inner-trace), with $K$ as above. For $f=0$ keep $\nu=0$. For $f=1$ use (1) with $\nu=1/3$ in the inner comparison. This changes just three coefficients for $f=1$,
$$
 D\ \mapsto\ D-hx^2v^2/18,\qquad
 E_1\ \mapsto\ E_1+hxv/6,\qquad F_1\ \mapsto\ F_1-hxv/4.
$$
Below the letters include the changes on that branch. Thus
$$
 K(\mathrm{Tr}\,Y)^2-\|Y\|_{\rm F}^2\ge
 P_f+4H_0 L(g-b_0/j)_+ .
$$
Here $A,D>0$ since $(x+1/x)^2\le25/4$, $K\ge2.15^2$, $hx\le1/2$, $hx^2<1$. Also $C_1<0$, $B_0+0.61C_0>0$, $C_0,F_0>0$, as follows directly from $1/5\le h\le0.58$. The mixed coefficient at $b_0=0$ with $f=1$ is
$$
 E_1+2H_0=h[Kl-2+(h-1/3)xv]>0,
$$
by $Kl\ge2.15^2/2$ and $(1/3-h)xv\le4/15$.

As before use $f=0$ above $b_0=0.61g$, where $P_0$ is nondecreasing in $b_0$. Below that cutoff use $f=1$ and concavity on the two intervals separated by $jg$. The remaining endpoint tests are
$$
 D(A+2s B_f+s^2 C_f)>(E_f+s F_f-\sigma)^2
$$
for $(f,s,\sigma)=(0,0.61,0),(1,0.61,2z^2/(1+z^2)),(1,j,0)$. A nonnegative $\sigma$ is allowed because it decreases the mixed coefficient of $2Lg$ before completing the square. We can use the smallest $K=2.15^2$ for the first two tests everywhere and for the last test on $x\ge1.691$, since the change with $K$ in the underlying quadratic is a nonnegative multiple of $(\mathrm{Tr}\,Y)^2$.

For the [exact test](second-weight-check.py) write $K=k_1/k_2$, $H=1+x^2$, $J=1+z^2$, $s=a'/b'$. Multiply the difference by $(36k_2)^2 H^4 J^2 x^2(b')^2$. The [integer substitution](hyperplane-uniform-check.py) certifies the sign on each rectangle by positivity of all coefficients. When needed, bisect alternately in $z$ and $x$. The 21 tests use 88 rectangles in total, proving Theorem 1.

## 3. Consequence for five negative squares

Use the [rank-five maximization](five-cubic.md) and suppose the remainder $Y$ is nonzero. Use $t=\mathrm{Tr}\,Y$ and $v=\|Y\|_{\rm F}/t$. We show
$$
 t<0.105,\qquad 1.8<v\le2.21,\qquad 0.14<d_\psi<0.303 . \tag{2}
$$
Here $h\le0.423/0.86^2<0.58$. Put $a=(1-d_\psi)/2$, $b=\mathrm{Tr}(M_- R)$ for the normalized rank-five negative part $R$ as in [the graph estimate](four-nine.md#3-using-the-graph-twice). For any upper bounds $t_*,v_*$ on $t,v$, with $t_*\le0.14$,
$$
 1/\sqrt3\le (1-t_*) b+t_*v_*\sqrt{1-b^2/a}
       \le\sqrt{(1-t_*)^2 a+t_*^2v_*^2}. \tag{3}
$$
Indeed the first expression on the right is affine in the trace parameter and at zero is $b\le1/\sqrt3$. Its value at $t>0$ is at least $1/\sqrt3$ by the projected estimate. Also
$$
 2t-(1+v_*^2)t^2\le1-(2/3+\sqrt{1/15})^2<0.1447,\qquad
 d_\psi\ge h^2+k^2\ge2m^2/(1+m)^2 .
$$
For the last inequality minimize $h^2+m^2(1-h)^2$ over $h\ge m/(1+m)$. Starting with the bounds from the rank-five calculation, use (3) to bound $d_\psi$, and then $m$, to obtain these successive rows.

| $v_*$ | $t_*$ | Upper bound on $d_\psi$ | Upper bound on $m$ |
|---:|---:|---:|---:|
| $2.50$ | $0.140$ | $0.430$ | $0.88$ |
| $2.28$ | $0.111$ | $0.319$ | $0.70$ |
| $2.23$ | $0.106$ | $0.306$ | $0.65$ |
| $2.21$ | $0.105$ | $0.303$ | $0.65$ |

In each new row the trace quadratic exceeds $0.1447$ at the stated trace bound and the preceding one, so concavity gives the improvement. Finally if $d_\psi\le0.14$, then $b^2\le 2.562(0.14)/2$, so $b<0.424$. In (3) use $a\le1/2$. The middle expression with $a=1/2$ increases up to $b=0.424$ and is less than $1/\sqrt3$ there in the last row. This proves (2).

## 4. Four smaller constants

The same argument gives four additional rows of Theorem 1. Here $L_e$ denotes the squared norm factor on the inner hyperplane.

| Upper bound for $m$ | $v_*$ | $L_e$ |
|---|---:|---:|
| $0.46$ | $2.12$ | $5.2$ |
| $0.42$ | $2.09$ | $5$ |
| $0.40$ | $2.08$ | $5$ |
| $0.38$ | $2.07$ | $5$ |

Indeed, when $m\le0.46$, the corresponding second weight ratio for the inner vector is at most $0.46/0.54<0.88$. Use the first row of Theorem 1 and $2.28^2<5.2$. For $m\le0.42$, use $0.42/0.58<0.73$ and the second row.

The [same script](second-weight-check.py) now uses the small-weight comparison with $H=0.191$, $p=0.28$, leaving $0.85\le x\le2.06$. In the inner bound replace $29/4$ by $1+L_e$, take $\nu=1/5$ in (1), and replace the three corrections in Section 2 by
$$
 -hx^2v^2/50,\qquad hxv/10,\qquad -hxv/8,
$$
respectively. Use the two intervals divided at the same $a$ as in Section 2, with $m_0=M$ and $m_0=1/x^2$. Replace the cutoff $0.61$ by $0.75$, still above $j$. The same elementary signs hold with $0.191\le h\le0.58$ and $K\ge2.07^2$. At zero the mixed coefficient divided by $h$ is now $Kl+(h-2/5)xv-2$. This is minimized in $v$ at one and is strictly positive by the univariate polynomial test in the script. The other comparisons use the same clearing of denominators with $36$ replaced by $200$. The 14 additional tests use 46 rectangles.
