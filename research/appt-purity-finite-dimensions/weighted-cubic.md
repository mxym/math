# A weighted cubic estimate from pairs of marginal eigenvalues

**Yongxian Zhang** · AI-assisted research draft. This proof keeps the two marginal losses together when estimating a cubic trace. A [short verification program](weighted-cubic-check.py) checks the polynomial inequalities by rational arithmetic.

**Proposition 1.** Let $1\le p\le2$ and $k<\binom m2$ where $2\le m\le n$ are the complex local dimensions. Let $W$ maximize the $\ell_p$ norm of the first $k$ negative magnitudes on the trace-one block-positive section. For the three ranks below the largest eigenvalue of its partial transpose satisfies
$$
 \lambda_{\max}(W^\Gamma)>
 \begin{cases}
 0.760 & k=4,\\
 0.861 & k=7,\\
 0.857 & k=8.
 \end{cases}
$$

There is also a conditional bound at rank four. If $C=1/\|X\|_{\rm F}^2\ge0.3136$ for the dual optimizer $X$ defined [here](cubic-radii.md#4-an-ordered-negative-moment-with-a-rank-constraint), then $\lambda_{\max}(W^\Gamma)>0.864$. We denote this case by 4b.

## 1. Setup

Put $k=\binom r2+s$ with $1\le s<r$. Take $\ell_0$ from the table below and put $c=\ell_0^2/(4k)$, $\alpha=\ell_0/(2k)$, $\Delta=1-2c-\alpha$. Each $\ell_0$ is below the largest adjacency eigenvalue of the clique with one added vertex of degree $s$ since $(\ell_0^2+\ell_0-s)(\ell_0-r+1)<s^2$.

| $k$ | $\ell_0$ | $c_0$ | $\alpha_0$ | $d_0$ | $h_*$ | $\gamma$ | $\tau$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 2.1700864 | 0.294 | 0.272 | 0.253 | 0.46 | 0.80 | 0.375 |
| 7 | 3.0861301 | 0.340 | 0.221 | 0.189 | 0.424 | 0.85 | 0.300 |
| 8 | 3.3234042 | 0.340 | 0.221 | 0.189 | 0.424 | 0.85 | 0.300 |
| 4b | — | 0.3136 | 0.281 | 0.176 | 0.444 | 0.85 | 0.345 |

For 4b take $c=0.3136$ and $\alpha=0.28$. Indeed for the selected negative magnitudes with power sums $S_j$, Cauchy–Schwarz gives $S_2\ge C$, so $S_3\ge c^{3/2}/2$. Also $S_{p+1}/S_p\ge S_2/S_1\ge\sqrt{S_2}/2$ by log convexity. The same marginal variation therefore gives the bounds below.

Use $H,K$ for the two marginals of $W$, $D=\sqrt H\otimes\sqrt K$, $d=1-\mathrm{Tr}\,W^2$, $a=\mathrm{Tr}(WD)$ and $A=\mathrm{Tr}(WD^2)$. Write $P_j=(\mathrm{Tr}\,H^j+\mathrm{Tr}\,K^j)/2$ and
$$
 G=P_2-\tfrac12\mathrm{Tr}[(H\otimes I+I\otimes K)W^2].
$$
The [ordered moment argument](cubic-radii.md#4-an-ordered-negative-moment-with-a-rank-constraint), [row estimate](rank-thirteen.md#1-a-marginal-bound-for-all-the-maximizers) and [scaled change of signs](rank-twelve.md#1-allowing-the-reflected-eigenvalues-to-change-magnitude) give
$$
 \begin{gathered}
 a\ge\alpha,\quad \mathrm{Tr}\,W_-^2\ge c,\quad \mathrm{Tr}\,W_-^3\ge c\alpha,\quad
 \max(\|H\|,\|K\|)\le 1/(1+4c)<h_*,\\
 0\le d\le d_*:=1-c-(c+\alpha)^2/(1-c)<d_0,\qquad
 \||W|-D\|_{\rm F}^2\le2\Delta-d.
 \end{gathered}
$$
In particular $c\ge c_0$, $\alpha\le\alpha_0$. Our main estimate is
$$
 \boxed{\quad \gamma(P_2-a-G)+2(P_3-A)-(A-2\alpha a+\alpha^2)\le\tau d .\quad} \tag{1}
$$

## 2. The contribution of one marginal

First prove (1) with only $H$, using its purity, cubic trace and $G_H=\mathrm{Tr}\,H^2-\mathrm{Tr}[(H\otimes I)W^2]$. Diagonalize $H$, omit zero rows, and use the [two-row notation](en/half.md#1-two-losses-for-a-pair-of-rows)
$$
 h_i=H_{ii},\quad y_i=\frac{h_i}{1-h_i},\quad
 W_{ii}=h_i A_i,\quad s_i=\|A_i\|_{\rm F},\quad
 o_{ij}=\mathrm{Tr}(A_iA_j),\quad
 d_{ij}=1-\frac{\|W_{ij}\|_{\rm F}^2}{h_i h_j}.
$$
Thus $d_{ij},o_{ij}\ge0$ and
$$
 d_{ij}+o_{ij}\ge1-s_i s_j,\qquad
 d_{ij}-o_{ij}\ge-\sqrt{(1-s_i^2)(1-s_j^2)} . \tag{2}
$$
The [square root bound in that proof](en/half.md#2-allocating-the-diagonal-loss) yields
$$
 a\ge\sum_i h_i^2 s_i^{3/2}
       +\frac38\sum_{i<j}h_i h_j(y_i+y_j)o_{ij}.
$$
Here $(\sqrt{s_i}+2)/(\sqrt{s_i}+1)^2\ge3/4$.

There are two further losses. The variance term in (1) is a sum with weights $h_i$ of the expectations of $(\sqrt{h_i K}-\alpha I)^2$ against $A_i$. Each expectation is at least
$$
 (\sqrt{h_i\,\mathrm{Tr}(A_i K)}-\alpha)^2
 \ge 2b_i(h_i s_i-\alpha_0)-b_i^2
$$
for any $b_i\ge0$. The first estimate is Cauchy–Schwarz, and the second uses $K\succeq h_iA_i$ and the tangent at $b_i$ to the square. Also, before bounding the first norm in [the local row estimate](rank-thirteen.md#1-a-marginal-bound-for-all-the-maximizers) one has $\sum_{j\ne i}\|W_{ij}\|_{\rm F}^2\ge4c h_i^2$. Thus
$$
 \sum_{j\ne i} h_i h_j(1-4c_0 y_i-d_{ij})\ge0 .
$$
We can add this quantity multiplied by $m_i\ge0$ to an upper bound on the left side minus the right side of (1).

For a weight $h$ with $y=h/(1-h)$ and coefficients $m,b$, put
$$
 f_h(s)=y\{\gamma(1-s^{3/2})+[(2-\gamma)h-\tau](1-s^2)\}
       +m(1-4c_0y)-(1+y)[2b(hs-\alpha_0)-b^2] .
$$
For each pair of weights $h=h_i,k'=h_j$ with coefficients $m,b$ and $m',b'$, put
$$
 D_0=2\tau+\gamma(h+k')+m+m',\qquad
 O_0=2(h+k')+\tfrac38\gamma(y_i+y_j).
$$
It suffices to prove
$$
 f_h(s_i)+f_{k'}(s_j)\le D_0 d_{ij}+O_0o_{ij}. \tag{3}
$$
Indeed multiply by $h_i h_j$ and sum over $i<j$. Use $h_i^2=\sum_{j\ne i}h_i h_j y_i$ and $h_i=\sum_{j\ne i}h_i h_j(1+y_i)$. In this calculation
$$
 \begin{aligned}
 d&=\sum_i h_i^2(1-s_i^2)+2\sum_{i<j}h_i h_jd_{ij},\\
 G_H&=\sum_i h_i^3(1-s_i^2)+\sum_{i<j}h_i h_j(h_i+h_j)d_{ij},\\
 \mathrm{Tr}\,H^3-A&=\sum_i h_i^3(1-s_i^2)-\sum_{i<j}h_i h_j(h_i+h_j)o_{ij}.
 \end{aligned}
$$

## 3. Checking the pair inequality

Choose the parameters by the following tables. In each group the lower endpoint for $h$ is the preceding upper endpoint or zero, with either choice at a shared endpoint. The last entry is a lower bound on $\sqrt{s_i}$.

| $k$ | Upper endpoint for $h$ | $m$ | $b$ | Lower bound |
|---|---:|---:|---:|---:|
| 4 | 0.397 | 0 | 0 | 0 |
| 4 | 0.430 | 0 | 0.07 | 0.60 |
| 4 | 0.460 | 0.19 | 0.08 | 0.624 |
| 7, 8 | 0.36 | 0 | 0 | 0 |
| 7, 8 | 0.39 | 0 | 0.06 | 0.62 |
| 7, 8 | 0.424 | 0.2 | 0.10 | 0.648 |
| 4b | 0.365 | 0 | 0 | 0 |
| 4b | 0.395 | 0 | 0.07 | 0.65 |
| 4b | 0.420 | 0.10 | 0.10 | 0.66 |
| 4b | 0.444 | 0.23 | 0.10 | 0.67 |

Indeed $o_{ij}\le s_i s_j$ and (2) give $d_{ij}\ge1-2s_i$. Consequently $d\ge h_i^2(1-s_i^2)+2h_i(1-h_i)(1-2s_i)$, which exceeds $d_0$ at each positive last entry squared and the corresponding lower endpoint for $h_i$. This comparison persists for smaller $s_i$ and larger $h_i\le1/2$.

For fixed $s_i,s_j,o_{ij},d_{ij}$ the left side minus the right side of (3) is separately convex in $y_i,y_j$ on each rectangle. Indeed $h=y/(1+y)$ is concave, $yh=y-h$ is convex, and $(1+y)h=y$. Thus just the endpoints are needed, with the indicated lower bounds on $\sqrt{s_i}$ retained.

* If both endpoints are zero, (3) is immediate.
* For two positive endpoints $O_0\ge D_0$. For each positive endpoint the script verifies
$$
 2 f_h(s)\le[2\tau+\gamma(h+h_{\min})+m](1-s^2),
$$
where $h_{\min}$ is the first upper endpoint of the group. Apply this on each side and use $(2-s_i^2-s_j^2)/2\le1-s_i s_j$ and (2).
* If only $h$ is positive, put $o=\min(D_0,O_0)$, $p=(D_0+o)/2$, $q=(D_0-o)/2$. By (2) the right side of (3) is at least
$$
 p(1-s_i s_j)-q\sqrt{(1-s_i^2)(1-s_j^2)}
 \ge p-\sqrt{p^2s_i^2+q^2(1-s_i^2)} .
$$
The script checks $p-f_h(s_i)\ge0$ and $D_0o(1-s_i^2)\ge(2p-f_h(s_i))f_h(s_i)$, which prove the claim after squaring.

These are univariate polynomials in $\sqrt{s_i}$. The [integer substitution](hyperplane-uniform-check.py) verifies 15 intervals per rank and 24 for 4b. This proves (1) for $H$ and the same argument for $K$ gives (1) by averaging.

## 4. Centering on the positive subspace

Put $S=1-c-d$, $E=S-2\gamma(\alpha+c)+\gamma^2(1-c)$ and
$$
 \beta=\tfrac12\min\{\sqrt S,h_*+\sqrt{2\Delta-d}\}.
$$
Then $\|W_+\|_\infty\le2\beta$. For the support projection $P$ of $W_+$ put $J=W_+-\gamma PDP$. We have $\mathrm{Tr}(DW_+)\ge a+c$ by $W+D\succeq0$, while $\|PDP\|_{\rm F}^2\le1-c$ since the compression of $D$ to the negative subspace dominates $W_-$ there. Thus
$$
 \mathrm{Tr}(JW_+)\le S-\gamma(a+c),\qquad
 \|J\|_{\rm F}^2\le E-2\gamma(a-\alpha).
$$
Centering $W_+^2$ at $\beta W_+$ gives
$$
 \mathrm{Tr}(JW_+^2)
 \le\beta\left[S-\gamma(a+c)+\sqrt{S(E-2\gamma(a-\alpha))}\right].
$$
The arithmetic-geometric mean bound on $D$ gives $\mathrm{Tr}(D W^2)\le P_2-G$. Also $\mathrm{Tr}(D W_-^2)\ge\mathrm{Tr}\,W_-^3\ge c\alpha$. It follows from (1) that
$$
 \mathrm{Tr}\,W^3+2P_3-3A
 \le(\gamma-2\alpha)a+\alpha^2-(1+\gamma)c\alpha+\tau d+\mathrm{Tr}(JW_+^2).
$$
After inserting the preceding estimate, the upper bound is nonincreasing in $a\ge\alpha$. In fact $E\le4S/9$, $\beta\ge h_*/2$ and $\gamma-2\alpha<5\gamma h_*/4$. Differentiate on the interior and use continuity at a vanishing radicand. Therefore the [cubic inequality](en/frobenius.md#2-extracting-a-pure-direction-from-a-cubic-inequality) yields
$$
 \mathrm{Tr}[(W^\Gamma)^3]\ge
 1-\tfrac32d-\left[\gamma\alpha-\alpha^2-(1+\gamma)c\alpha+\tau d+
 \beta\left(S-\gamma(\alpha+c)+\sqrt{SE}\right)\right]. \tag{4}
$$

For completeness, divide $[0,d_*]$ into 32 equal intervals, using 128 for 4b. On each one round the bound on $\beta$ at the left endpoint upward, and replace $\sqrt{SE}$ by $(uE+S/u)/2$ with $u$ the upward rounding of $\sqrt{S/E}$ at the midpoint. The script rounds each square root up to the next multiple of $10^{-6}$. This gives an affine lower bound since the expression multiplying $\beta$ is nonnegative by Cauchy–Schwarz. For the proposed eigenvalue bound $z$ in Proposition 1 the script checks at both endpoints that the result exceeds
$$
 (1-d)^{3/2}/\sqrt2,\qquad z^3+(1-d-z^2)^{3/2}.
$$
Both functions are convex on the interval. The first gives $\lambda_{\max}(W^\Gamma)>\sqrt{(1-d)/2}$ by the cubic trace bound from above by $\lambda_{\max}(W^\Gamma)(1-d)$. On this range the second comparison and the sum of the remaining squares give $\lambda_{\max}(W^\Gamma)>z$, proving the proposition.
