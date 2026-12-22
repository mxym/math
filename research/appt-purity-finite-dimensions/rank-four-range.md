# A conditional rank-four bound and an interval of sharp radii

**Yongxian Zhang** · AI-assisted proof draft. This note uses the [weighted cubic estimate](weighted-cubic.md) and sharpens the [comparison across rows](ranks-seven-eight.md) by keeping both copies of some matrix entries. The [verification script](coupled-rank-check.py) checks the [integer parameters](rank-four-range-parameters.txt) in rational arithmetic.

**Theorem 1.** Let $4\le m\le n$ be complex local dimensions. Among trace-one block-positive $W$ maximize the $\ell_p$ norm of the four largest negative magnitudes $\mu_i$ padded with zeros, for $1\le p\le2$. Write $S_j=\sum_{\mu_i>0,\,i\le4}\mu_i^j$ and $C=S_p^2/S_{2p-2}$, counting strictly positive magnitudes in $S_0$. Then
$$
 C\ge0.3136\quad\Longrightarrow\quad W^\Gamma\text{ is a pure state}.
$$

**Corollary 2.** For positive perturbations $I+X$ with $\mathrm{rank}\,X\le4$, the sharp AS and APPT Schatten radii agree for $1\le q\le18/7$. For every trace-one block-positive $W$,
$$
 \sum_{i=1}^4\mu_i(W)<1.12 .
$$
The exact supremum on pure partial transposes is $\ell_4/2$, where $\ell_4$ is the largest adjacency eigenvalue of a triangle with one pendant edge, $2.1700864<\ell_4<2.171$. Our bound on the unrestricted sum leaves a gap.

**Deduction.** Use the [result through exponent two](five-flip.md#4-consequence-for-every-rank-and-every-exponent-up-to-two) for $q\le2$. At a maximizer the [ordered moment argument](cubic-radii.md#4-an-ordered-negative-moment-with-a-rank-constraint) gives
$$
 \sqrt C\ge 2(S_p/4)^{1/p}.
$$
Use the pure test with squared Schmidt coefficients $(A,B,B,D)=(0.34,0.326,0.326,0.008)$ on the four edges $12,13,23,14$. At $p=18/11$ the powers of the magnitudes have lower bounds $0.16534,0.16534,0.15975,0.00796$. Their mean exceeds $0.12456>0.28^{18/11}$, by taking eleventh powers to check each bound. Monotonicity of the power mean on this one example gives $\sqrt C>0.56$ for $18/11\le p\le2$. The theorem and [duality](en/rank.md#2-duality-and-graphs) give the radius result. At $p=1$, a maximum of at least $1.12$ would again give $\sqrt C\ge0.56$. For a pure partial transpose the only shifted four-edge graphs are the triangle with a leaf and the four-edge star, of respective adjacency radii $\ell_4$ and $2$. The Rayleigh quotient gives the stated supremum, a contradiction. The same two conclusions on radii and sums in smaller local dimensions follow from the full moment result.

## 1. Reduction to two graphs in a bounded region

Assume the hypothesis on $C$ and put
$$
 c=0.3136,\quad p_0=0.56,\quad \alpha=0.28,\quad \kappa=0.865,\quad t_0=0.136.
$$
Use the notation of [the rank-seven and rank-eight proof, Section 1](ranks-seven-eight.md#1-concentration). By case 4b of the weighted cubic estimate the largest eigenvalue of $W^\Gamma$ is $1-t>0.864$ and each marginal norm is less than $0.444$. If $t=0$, the [Frobenius bound](en/triangular.md) gives the conclusion. Suppose $t>0$. With the same notation $Y,\psi,y,\mu,\nu,d_\psi,s,a,g$ as in that proof we will use
$$
 1.60<y\le2.28,\quad 0.14<d_\psi<0.418,\quad
 u_1<0.52,\quad \nu\le\mu<0.88,\quad s>0.91. \tag{1}
$$

First $u_1\le0.444/(1-t_0)^2<0.625$. If $y\le1.60$, the scaled trace comparison
$$
 2t-(1+v^2)t^2\le1-c-(c+\alpha)^2/(1-c),\qquad v\ge y,
$$
at $v=1.60$ forces $t<0.10685$ by checking the endpoints $0.10685,t_0$. The [single quadratic comparison](rank-thirteen.md#3-one-quadratic-for-each-graph) with $p_0=0.56$, $v=1.60$, $t_*=0.10685$, $\ell=2.171$, $\rho=6.05$ gives a contradiction.

For $1/2\le h=u_1<0.625$, [the large row argument](five-concentration.md#2-keeping-the-marginal-in-a-single-row) still gives $M_1>0$ since
$$
 1.42L^2+1.85g'^2+4Lg'\le1.60^2(g'+0.82L)^2
$$
for nonnegative $L,g'$. Thus the average of the leading Schmidt entries of the two marginals of $Y$ is nonnegative and $u_1\le0.444/(1-t_0)<0.52$. This bound holds also if $u_1<1/2$. With this improvement the [one-row estimate](five-row.md#1-deleting-an-arbitrary-schmidt-direction) gives $M_i>0$ for every $u_i\ge0.08$, as checked with lower endpoint $1.60$.

If $y>2.23$ and $\nu\ge0.88$, both leading weights exceed $0.36$. The average marginal entry of $Y$ in each is then at least $0.81u_i$ by [the same large row argument](five-concentration.md#2-keeping-the-marginal-in-a-single-row). The average purity of the two marginals of $W$ is at least
$$
 (1-0.19t_0)^2\,2(0.88)^2/(1+0.88)^2>1-2c,
$$
contradicting the [half-marginal inequality](en/half.md). Thus $y\le2.28$ by the [two-weight theorem](second-weight.md). The projection estimate now gives
$$
 d_\psi\le1-2(c-2.28^2t_0^2)/(1-t_0)^2<0.418<0.88^2/(1+0.88^2),
$$
so $\nu\le\mu<0.88$. The [omitted-square test](rank-twelve.md#2-controlling-all-omitted-negative-directions) at $\sigma=0.42$ gives $a-g<0.282^2$. As before $g\le2.171d_\psi/2$, $g\le s^2/2$ and $a-g\ge s(1-s)$ prove the remaining claims of (1).

## 2. Using both orientations

In the [common error estimate](coupled-remainder.md#2-two-estimates-on-a-common-error) define
$$
 D_i=\sum_{j\ne i}|V_{jj,ii}|^2,\qquad
 O_i=\sum_{\substack{j,l\ne i\\j\ne l}}|V_{lj,ii}|^2,\qquad d_i^2=D_i+O_i .
$$
Here $V=Y^\Gamma$. The [charges across rows](coupled-rows.md#1-notation-and-result) satisfy the stronger inequality
$$
 \sum_i N_i=2\sum_j u_j O_j
$$
when all indices are included, since each ordered off-diagonal entry in the defining matrix for $d_j$ is picked up by its row and its column. A sum over fewer indices only requires the upper bound.

In the error $E=V-\rho M_-+AR$, entries of type $O_i$ and their adjoints are disjoint, since one tensor index is diagonal and the other is not. They are orthogonal in Frobenius inner product to the entries of type $D_i$ and to the compression $\Pi E\Pi$. Keep both orientations in the squared error, while using the same share from the positive subspace as in that estimate. In detail, with $h=u_i$ and $b=A t_*\|R\|_\infty/(1-t_*)$, the share per column entry is $(2h/b)|AR_{lj,ii}|^2$. For $z=V_{lj,ii}$ and $r=AR_{lj,ii}$,
$$
 j|z+r|^2+(2h/b)|r|^2\ge \frac{2jh}{jb+2h}|z|^2 .
$$
Use $j=1$ on $D_i$, $j=2$ on $O_i$. This accounts for exactly one column charge for each entry before taking adjoints. For $A=(1+\rho)p_0$ the bound on marginal norms gives $b\le0.444/(1-t_0)<b_*=0.52$ as in [the graph comparison](ranks-seven-eight.md#4-from-the-rows-to-each-graph).

For $0<\rho\le r_*$ choose $\eta$ with $1/3\le\eta r_*$ and $2b_*\eta r_*\le1$. Put
$$
 \gamma(h)=\frac{2h}{r_*(h+b_*)}-2\eta h\ge0 .
$$
Since $h/[(h+b_*)(2h+b_*)]\le1/[(3+2\sqrt2)b_*]<1/3$, we have
$$
 \frac1\rho\sum_i\left(\frac{2u_iD_i}{2u_i+b_*}+\frac{2u_iO_i}{u_i+b_*}\right)
 \ge\sum_i\left[\gamma(u_i)d_i^2+\eta N_i\right].
$$
The new left side therefore replaces the sum on the left of (3) of the rank-seven and rank-eight proof, preserving both the upper estimate from the common error and the lower estimate from the rows.

## 3. Certificate details

Apply [Sections 2–5 of the rank-seven and rank-eight proof](ranks-seven-eight.md#2-summing-the-conditional-estimates) with (1), the constants above and the modified $\gamma$. Use $0.52$ as the upper bound on $h$ and $u_1$, including the linear constraint $0.52\tau-u_1$, and $0.91$ as the lower bound for $s$. The lower bounds $\nu_0$ are as there, including $0.75$ for $y>2.23$. For $m\le0.88$ the factor $25/4$ in the inner norm bound remains valid by the [two-weight proof](second-weight.md). Here $r_*T\le1$.

The first interval for $\beta$ now begins at $x=0.96$ and uses $0.19996$ in place of $0.19999$. Clip the resulting intervals to $h\le0.52$. The other two formulas are unchanged. The simultaneous trace test applies by (1). In the row matrix clear $H^2(2+2b_* H)$, leaving degree at most nine. The graph tests have exactly the form of (5) there. Their strict positivity is impossible at the maximizer. This rules out $t>0$ and proves Theorem 1.

The script checks both graphs on 90 blocks, with 1,863 row intervals, 37,260 coefficient matrices, 250 graph quadratic forms and 215 quartic intervals. It also checks the trial power comparisons and all new numerical constants in the concentration step.
