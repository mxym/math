# Sharp Schatten radii at every rank limit from nineteen on

**Yongxian Zhang** · AI-assisted research draft. The proof uses the [Schmidt purity bound](schmidt-purity.md) to estimate the norm of the remainder and the graph of the leading negative directions to estimate how much of this norm can enter the extremal pairing. A [script](rank-nineteen-check.py) verifies the scalar comparisons by rational arithmetic.

**Theorem 1.** In complex dimensions $2\le m\le n$, the sharp radii for APPT and AS coincide for
$$
 I+X,\qquad X\succeq0,\qquad \mathrm{rank}\,X\le k,\qquad \|X\|_q\le R
$$
for **every** $1\le q\le\infty$ if $19\le k\le mn$, and also for $k=14,16$. The exact values are given by [the moment and graph formulas](en/rank.md#1-results).

For $k<\binom m2$ and $2\le q\le\infty$ in these cases, every trace-one block-positive maximizer of the conjugate $\ell_p$ norm of the first $k$ negative magnitudes is a pure partial transpose. In particular, for two-level spectra with $k\le\binom m2$ copies of the high level in the indicated ranges, APPT is equivalent to AS by taking $q=\infty$.

## 1. Setup

Write $K_r=r(r-1)/2$. The [cubic estimate](cubic-radii.md#1-main-results) and [earlier rank theorem](en/rank.md#1-results) leave only $2\le q\le\infty$, $k<K_m$, and
$$
 k\in\{14,16,19,23,24,25,26,30,31,32,33,39,40,41,49,50\}. \tag{1}
$$
For the maximizer assertion at triangular ranks one can use the switch and power mean argument of [the rank theorem, Section 3](en/rank.md#3-from-all-magnitudes-to-the-first-k). Equality forces equality at the switch exponent, where the full moment equality statement applies.

Put $k=K_r+s$, $0<s<r$. Write $\ell_0$ for a lower bound on the adjacency spectral radius of the clique on $r$ vertices with one further vertex adjacent to $s$ of them. Take the left endpoint after 24 bisections in $[r-1,r]$ for the equation
$$
 (x^2+x-s)(x-r+1)=s^2 .
$$
The left side is increasing there, and the equation is [the eigenvalue equation for this graph](cubic-radii.md#5-all-exponents). Set
$$
 c=\frac{\ell_0^2}{4k},\qquad \alpha=\frac{\ell_0}{2k},\qquad
 \Delta=1-2c-\alpha,\qquad \delta=2\Delta-\Delta^2.
$$
The script checks $c\ge0.394$, $0\le\Delta\le0.066$, hence $\delta\le0.128$.

Take any trace-one block-positive maximizer $W$ for $p$ conjugate to $q$. By [the ordered moment argument](cubic-radii.md#4-an-ordered-negative-moment-with-a-rank-constraint), there is a positive semidefinite $X$ of rank at most $k$ with
$$
 I+X\text{ APPT},\quad \mathrm{Tr}(WX)=-1,\qquad
 C:=1/\|X\|_{\rm F}^2\ge c .
$$
The same argument gives
$$
 \mathrm{Tr}\,W_-^2\ge c,\qquad \mathrm{Tr}(WD)\ge\alpha,\qquad
 \mathrm{Tr}\,W_-^3\ge c\alpha ,
$$
where $D=\sqrt H\otimes\sqrt K$ for the marginals $H,K$ of $W$. As in the cubic estimate,
$$
 d=1-\mathrm{Tr}\,W^2\le\delta,\qquad e^2=\||W|-D\|_{\rm F}^2\le2\Delta-d .
$$

## 2. A bound on the residual trace

Let $\lambda=\lambda_{\max}(W^\Gamma)$, $Q=\psi\psi^*$ for a unit eigenvector for $\lambda$, $Y=W^\Gamma-\lambda Q$, $y=\|Y\|_{\rm F}$, and $t=1-\lambda$. We first establish
$$
 \lambda>0.87,\qquad t<0.102,\qquad y\le (5/2)t . \tag{2}
$$

In the [weighted row calculation](five-cubic.md#1-keeping-a-weighted-row-deficit), take $\epsilon=1-2c\le0.212$ and $h=0.461>\sqrt{\epsilon}$. The marginal norms are at most $h$ by [the marginal purity estimate](cubic-radii.md#2-extracting-an-eigenvalue-above-45). The coefficient of $d$ in (2) of the weighted row calculation can now be taken as $0.121\ge (4h/(1+h)-1)h$. In the centering step use $\beta=0.39$ since $2\beta\ge\sqrt{1-c}$. Explicitly the estimate is
$$
 \mathrm{Tr}[(W^\Gamma)^3]\ge 1-\tfrac32d-B,
$$
$$
 B=\epsilon-2c\alpha-\alpha^2-e^2/2+0.121d
   +\beta\left(\Delta/2+e^2/4-3d/4+e\sqrt{1-c-d}\right).
$$
Indeed the two marginal purities average at most $\epsilon-e^2/2$ by the same half-marginal bound, and the centering term uses $\mathrm{Tr}[(|W|-D)W_+]\le\Delta/2+e^2/4-3d/4$ as there. Replace the first three terms by $(1+\alpha)\Delta\le0.08$ and the final product by $2e^2+(0.606-d)/8$. The coefficient of $e^2$ in the resulting bound on $B$ is positive. Use $e^2\le0.132-d,\ \Delta\le0.066$. At $d=0,0.128$ the affine lower bound on the cubic trace exceeds both
$$
 0.71(1-d),\quad 0.87^3+(1-d-0.87^2)^{3/2}.
$$
By convexity this holds throughout. The [largest eigenvalue argument](cubic-radii.md#2-extracting-an-eigenvalue-above-45) gives $\lambda>0.87$.

The largest squared Schmidt coefficient of $\psi$ is at most $0.461/\lambda^2<4/5$ by domination of the marginals of the square. Hence the [uniform bound](hyperplane-uniform.md) gives $y\le(5/2)t$. In particular
$$
 \delta\ge d=2t-t^2-y^2\ge2t-(29/4)t^2.
$$
The last quadratic exceeds $0.128$ at $t=0.102,0.13$, proving (2).

## 3. Exploiting the rank twice

Put $R=\sqrt C X$, so $R\succeq0$ and $\|R\|_{\rm F}=1$. With $M=Q^\Gamma$, define
$$
 b=\mathrm{Tr}(M_- R),\qquad a=\mathrm{Tr}\,M_-^2=(1-d_\psi)/2,
 \qquad d_\psi=\sum_i u_i^2
$$
for the squared Schmidt coefficients $u_i$ of $\psi$. Then $a>0$. We have
$$
 0\le b\le\sqrt C,\qquad b^2\le\ell\,d_\psi/2, \tag{3}
$$
where $\ell$ bounds the adjacency spectral radius for the graph of the largest $k$ products $u_i u_j$, $i<j$.

For the first inequality, the maximum of $\mathrm{Tr}(M_- U R U^*)$ over unitaries $U$ is attained by aligning the decreasing eigenvalues. One can align any remaining positive eigenvalues of $R$ with zero eigenvalues of $M$ since $M$ has at least $K_m$ nonpositive eigenvalues. Indeed at Schmidt rank $j$ it has $K_j$ strictly negative and $mn-j^2$ zero eigenvalues. Thus the maximum equals $-\mathrm{Tr}(M U R U^*)$ at such an alignment, bounded by $\sqrt C$ by APPT. The second inequality follows by rearrangement and Cauchy–Schwarz followed by the Rayleigh bound for the vector $u$.

The [separable compression](projected-marginals.md) gives $\mathrm{Tr}(M_-Y^\Gamma)\ge0$. Subtract the component of $R$ along $M_-$ in the residual pairing to get
$$
 \sqrt C=-\mathrm{Tr}(W R)\le (1-t)b+y\sqrt{1-b^2/a} . \tag{4}
$$
We prove $t=0$. In each of the cases below take an upper bound $y\le\sqrt L t$ and set $z=b/\sqrt C\in[0,1]$. With $b,a$ fixed the resulting right side of (4) is affine in $t$ and at most $\sqrt C$ at zero. It suffices to prove strict inequality in the opposite direction at some upper bound $t_*$ for $t$.

* For $d_\psi\ge2/9$ take $L=25/4$ and $t_*=0.102$. At $t_*$ the square of the upper bound is at most $a(1-t_*)^2+L t_*^2$ by Cauchy–Schwarz. This is less than $0.394$ since $a\le7/18$.
* For $d_\psi\le2/9$ take $L=21/4$ by [Theorem 1 of the Schmidt purity bound](schmidt-purity.md). Then $t<0.089$ by $2t-(1+L)t^2\le\delta$ and (2). When $k=24$ and $d_\psi\ge7/50$, take $t_*=0.089$. The preceding Cauchy–Schwarz bound is at most $0.43(1-t_*)^2+L t_*^2<0.402<c$.
* In the remaining cases keep $L=21/4$ except at $k=24$, where $d_\psi\le7/50$ allows $L=5$ by [Corollary 2](schmidt-purity.md#4-one-more-step). Take $t_*$ to be the first positive multiple of $1/10000$ with $2t_*-(1+L)t_*^2>\delta$. It is at most $0.089$ and exceeds $t$ by concavity and the same comparison at $0.102$.

For the last case, (3) gives $a\le(1-2cz^2/\ell)/2$, since $C\ge c$. After dividing (4) by $\sqrt C$ and using $C\ge c$, the desired strict inequality at $t_*$ follows from
$$
 c[1-(1-t_*)z]^2(\ell-2c)
 -L t_*^2[\ell-2c(1+\ell)z^2]>0. \tag{5}
$$
Here we decreased the factor $\ell-2cz^2$ to $\ell-2c$ after squaring. In all cases (5) is a quadratic with positive leading coefficient and negative discriminant, checked by the [script](rank-nineteen-check.py).

For $k\ne24$ we take $\ell$ just above $(\sqrt{8k+1}-1)/2$ using integer square root. Indeed for an adjacency matrix $A$, the row sum of $A^2+A$ at a vertex is the sum of its own degree and the degrees of its neighbors, at most $2k$. For $k=24$ take $\ell=6.2151$. The [strict partition argument](four-nine.md#4-the-small-graphs) reduces the verification to 122 graphs. The script checks positive elimination pivots of $\ell I-A$ for each.

Thus $t=0$, and by (2) $W=M$. This gives the maximizer assertion and equality of the radii by duality.
