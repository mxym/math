# Sharp negative moments and Schatten radii of positive perturbations

**Yongxian Zhang** · AI-assisted research draft. This is the English proof of the [negative moment theorem](../negative-moments.md). Section 5 uses the [two-amplitude theorem](disk.md), which has a finite coefficient calculation. The proof does not assume decomposability of the block-positive operator.

Let $d=\min(m,n)\ge2$. For a trace-one block-positive $W$ on $\mathbb C^m\otimes\mathbb C^n$ let $\mu_i$ be the magnitudes of its negative eigenvalues, listed in descending order and padded with zeros. Write $S_p(W)=\sum_i\mu_i^p$ and $K_r=r(r-1)/2$.

**Theorem.** For all real $1\le p<\infty$,
$$
 \boxed{\quad\max_W S_p(W)=C_d(p)=
      \max_{2\le r\le d,\ r\in\mathbb Z} K_r r^{-p}.\quad} \tag{1}
$$
For $p>2$ all maximizers are, up to local unitaries and padding, the partial transposes of pure projectors with $r$ equal Schmidt coefficients, for any maximizing integer $r$. The switch from $r+1$ to $r$ occurs at
$$
 p_r=\frac{\log((r+1)/(r-1))}{\log((r+1)/r)},\qquad r\ge2 . \tag{2}
$$

**Corollary.** For $1\le q\le\infty$ and $1/p+1/q=1$, the largest Schatten $q$ radius guaranteeing APPT for **all** $I+X$ with $X\succeq0$ equals the corresponding AS radius. Both equal
$$
 R_d(q)=\min_{2\le r\le d,\ r\in\mathbb Z} r/K_r^{1/p} .
$$
Use $K_r^{1/\infty}=1$. The radius is two throughout $1\le q\le\log 3/\log 2$. This is a uniform guarantee for a norm ball of positive perturbations. The boundary of that ball need not contain every APPT boundary spectrum.

## 1. Two constraints at a maximum

Let $H,K$ be the marginals of $W$, $D=\sqrt H\otimes\sqrt K$ and $z=\mathrm{Tr}\,W^2$. By the [marginal inequalities](triangular.md), $W+D\succeq0$ and $z\le1$. Whenever $z=1$ with a strictly negative eigenvalue, $W$ is a pure partial transpose.

For $p\ge2$ a maximizer exists by compactness, and $S=S_p>0$ by the examples in (1). The maximizer also maximizes the linear pairing of ordered negative magnitudes with fixed weights $\mu_i^{p-1}$ by Hölder. Let $T=W_-^{p-1}$. Differentiating $-\mathrm{Tr}(YT)\le S\mathrm{Tr}\,Y$ at $Y=W$ along local congruences gives common marginals for $W$ and $R=W_-^p/S$. In the [same marginal estimate](triangular.md#2-why-the-two-marginals-agree-at-the-extremum) use $-\mathrm{Tr}(WR)=S_{p+1}/S$ to get
$$
 2S_2+S_{p+1}/S\le\sqrt z\le1 . \tag{3}
$$
Also $S_1\le(d-1)/2$, since $\|W\|_1\le d$ by summing all row block trace norms over the smaller factor. For $p=2$, $S_3/S_2\ge S_2/S_1$ gives $S_2\le(d-1)/(2d)$. Equality forces $z=1$ and hence equal Schmidt coefficients of rank $d$ by the pure-state formula $2S_2=1-\sum_i s_i^4$.

For $p>2$ write $s=p-2$, $u=s/(1+s)$, $g(h)=h^s(1-h)$ and $U=g(u)$. With probabilities $\mu_i^p/S$ on the positive magnitudes, the left side of (3) is the mean of $2S x^{-s}+x$ at $x=\mu_i$. The minimum at $(2sS)^{1/(1+s)}$ gives
$$
 \sqrt z\ge(2S/U)^{1/(1+s)} . \tag{4}
$$
This matches the answer with a continuous rank parameter. We need an additional estimate to distinguish adjacent integers.

## 2. A fractional-power estimate in a row

For $0<s\le0.41$ put $\theta=(1+s)/2$. Use a basis diagonalizing $H$ and define
$$
 h_i=H_{ii},\qquad P_i=W_{ii},\qquad
 \ell_i=h_i-\sum_j\|W_{ij}\|_{\rm F}^2\ge0,\qquad
 \sum_i\ell_i=1-z .
$$
For a nonzero row put $h=h_i$, $A=P_i/h$, $B=(K-P_i)/h$, $b=(1-h)/h$, $a=\|A\|_{\rm F}$, $o=\mathrm{Tr}(AB)$ and $F_i=\mathrm{Tr}[A(A+B)^\theta]$. We claim
$$
 h^2(1-F_i)\le
 \begin{cases}\ell_i/2& h\le2/5,\\ \ell_i& h>2/5.\end{cases} \tag{5}
$$

First, for $i\ne j$,
$$
 \|W_{ij}\|_{\rm F}^2
 \le\min(h_i h_j,\|P_i\|_{\rm F}\|P_j\|_{\rm F}+\mathrm{Tr}(P_iP_j)).
$$
For the second bound put $L=tP_i+P_j/t+\epsilon I$, $t,\epsilon>0$. Product positivity implies $2|v^*W_{ij}v|\le v^*Lv$, so the Hermitian real and imaginary parts of $E=L^{-1/2}W_{ij}L^{-1/2}$ have norms at most $1/2$. Thus $EE^*+E^*E\preceq I$. In the eigenbasis of $L$ use $l_a l_b\le(l_a^2+l_b^2)/2$ to obtain $\|W_{ij}\|_{\rm F}^2\le\mathrm{Tr}(L^2)/2$. Let $\epsilon\downarrow0$ and optimize in $t$. Summing in $j\ne i$ gives
$$
 \ell_i/h^2\ge1-a^2+\big(b(1-a)-o\big)_+ .
$$
Since $F_i\ge\mathrm{Tr}\,A^{1+\theta}\ge a^{1+\theta}\ge a^2$, the weaker case of (5) follows.

For $b\ge3/2$ we have
$$
 F_i\ge a^{1+\theta}+oL,\qquad
 L=\frac{b^{1+\theta}-a^{1+\theta}-(1+\theta)a^\theta(b-a)}{(b-a)^2}.
$$
Indeed use $x^\theta=c_\theta\int_0^\infty t^{\theta-1}x/(x+t)\,dt$ with the constant fixed by $x=1$. The resolvent difference contains
$$
 (A+tI)^{-1}B^{1/2}
 (I+B^{1/2}(A+tI)^{-1}B^{1/2})^{-1}
 B^{1/2}(A+tI)^{-1}.
$$
The inner inverse dominates $tI/(b+t)$. Pairing with $A$ and using $A\preceq a I$ gives at least $to/[(b+t)(a+t)^2]$. Thus the coefficient of $o$ is bounded below by $c_\theta\int_0^\infty t^{\theta+1}/[(b+t)(a+t)^2]\,dt=L$. The equality follows by taking the second divided difference of the integral for $x^{1+\theta}$ at $a,a,b$, using $x^2/(x+t)=x-t+t^2/(x+t)$. The same resolvent identity justifies monotonicity used above.

Taylor's integral remainder and Jensen give
$$
 L=\theta(1+\theta)\int_0^1(1-v)(a+(b-a)v)^{\theta-1}dv
 \ge\tfrac12\theta(1+\theta)((2a+b)/3)^{\theta-1}.
$$
After multiplication by $b$ the lower bound increases in $b$. At $b=3/2$, bound the power from below by its tangent at $a=1$ to obtain
$$
 \begin{aligned}
 2bL&\ge\tfrac32\theta(1+\theta)(7/6)^{\theta-1}
       (1+4(1-\theta)(1-a)/7)\\
 &\ge 2\theta+(1-\theta(1+\theta))(1-a).
 \end{aligned}
$$
The last step uses $\tfrac32(1+\theta)(7/6)^{\theta-1}\ge\tfrac94\sqrt{6/7}>2$ and $8\theta(1-\theta)/7+\theta(1+\theta)\ge1$. This last affine expression in $1-a$ is at most $b$ as its endpoint values are $2\theta\le1.41$ and $1+\theta-\theta^2\le5/4$. Finally the second derivative of $x^{1+\theta}$ on $(0,1]$ is at least $\theta(1+\theta)$. Therefore
$$
 \begin{aligned}
 1+a^2-2a^{1+\theta}
 &\le(1-a)[2\theta+(1-\theta(1+\theta))(1-a)]\\
 &\le b(1-a)\min(1,2L)
 \le2Lo+(b(1-a)-o)_+ .
 \end{aligned}
$$
This gives (5).


## 3. Summing with weights

Each sum over sides below uses the row notation of Section 2 separately for each marginal. For every block-positive $W$ of trace one and $0<s\le0.41$ we have
$$
 2S_p\le\tfrac12\sum_{\rm sides}
 \left(\sum_i h_i^{1+s}(1-h_i)+
       \tfrac12\sum_{h_i>2/5} h_i^s\ell_i\right). \tag{6}
$$
Indeed, a normalized eigenvector $v$ with eigenvalue $-\mu<0$ satisfies $\mu^{p-1}\le(v^*Dv)^{p-1}\le v^*D^{p-1}v$ by (1) in the [marginal argument](triangular.md) and scalar Jensen. Hence
$$
 2S_p\le\mathrm{Tr}(D^{p-1}|W|)-\mathrm{Tr}(D^{p-1}W).
$$
For the first term take the squared Frobenius norm of $D^{(p-2)/2}(|W|-D)$ to get
$$
 \begin{aligned}
 \mathrm{Tr}(D^{p-1}|W|)
 &\le \tfrac12\mathrm{Tr}\,D^p+\tfrac12\mathrm{Tr}(D^{p-2}W^2)\\
 &\le \tfrac12\sum_{\rm sides}\sum_i(h_i^{p-1}-\tfrac12 h_i^s\ell_i).
 \end{aligned}
$$
The last step uses $(\sum_i h_i^{p/2})^2\le\sum_i h_i^{p-1}$ on each side and $D^{p-2}\preceq(H^s\otimes I+I\otimes K^s)/2$ by commutativity. The second trace $\mathrm{Tr}(D^{p-1}W)$ equals $\sum_i h_i^pF_i$ on either side. Average the two and apply (5). Equality in (6) forces the displayed squared norm to be zero. Since all row and column blocks outside the marginal supports vanish, this implies $|W|=D$ and $z=1$.

**Simplex maximum.** For any probability vector of length $l\ge2$,
$$
 \sum_i h_i^{1+s}(1-h_i)\le\max_{2\le r\le l}g(1/r),\qquad 0<s<1. \tag{7}
$$
Every maximizing vector is uniform on its support. For $f(x)=x^{1+s}(1-x)$ two distinct positive entries $x<y$ at a maximum would give $f'(x)=f'(y)$ and $f''(x)+f''(y)\le0$ by varying the split between them. But $f^{(4)}(t)>0$ on $t>0$ makes $f''$ strictly convex. Its endpoint average must exceed its integral average over this interval, which is zero. A single positive entry has value zero and cannot maximize.

## 4. Exponents close to two

Take $1/(d-1)\le s\le0.41$. Since $1/u\le d$ and $g$ increases on $[0,u]$, allowing integers $r>d$ in the maximum in (1) does not improve it. Write
$$
 C=C_d(p),\qquad e=1-2C/U,\qquad
 L=1-(1-e)^{1/(1+s)},\qquad R=(2/5)^s/U.
$$
At a maximum $S_p\ge C$ by the uniform examples. By (4), $1-z\le 2L$.

We will use the scalar estimates
$$
 R<1.608,\qquad e+R L<0.014 . \tag{8}
$$
Indeed $R=(1+s)(0.4(1+s)/s)^s$ increases by its logarithmic derivative $\log(0.4/u)>0$. Evaluation at $s=0.41$ gives the first estimate.

* For $s\le0.34$, take the integer $k$ nearest $1/u$. With $v=ku-1$, we have $|v|\le u/2$ and
$$
 \frac{g(1/k)}U=\frac{1+(1+s)v}{(1+v)^{1+s}}.
$$
Bound the quadratic remainder of $(1+v)^{1+s}$ about zero and the denominator using $1-|v|$ to get
$$
 e\le\frac{s(1+s)}2\left(\frac{|v|}{1-|v|}\right)^2<0.005.
$$
The last bound uses $s\le0.34$ and $|v|\le s/(2(1+s))$. Now use $L\le e$.
* For $0.34\le s\le0.41$, use $k=4$. Since $u>1/4$, the ratio $g(1/4)/U$ decreases. At $s=0.41$ it still exceeds $0.9939$. Thus $1-e>0.9939$. Using $L\le e/[(1-e)(1+s)]$ gives $e+R L<0.0061(1+1.608/(0.9939\cdot1.34))<0.014$.

The two power comparisons at $s=0.41$ follow by raising each side to the power 100 in
$$
 1.41(0.4\cdot141/41)^{41/100}<1.608,\qquad
 \tfrac34\cdot1.41(141/164)^{41/100}>0.9939 .
$$

On either side of (6), if every $h_i\le2/5$, (7) bounds the parenthesis by $2C$. Otherwise put $h=\max h_i>2/5$. Then the same parenthesis is at most
$$
 U-h(U-g(h))+h^sL<2C .
$$
For the strict inequality it suffices to show
$$
 h^{1-s}(U-g(h))>Ue/h^s+L .
$$
The left side increases for $h\ge2/5$ while the right side is nonincreasing. At $h=2/5$, multiplication by $R$ reduces this to $0.4(1-0.6R)>e+RL$, which holds by (8) and $0.4(1-0.6\cdot1.608)=0.01408$. Hence $S_p=C$. Equality in (6) forces $z=1$, so $W$ is a pure partial transpose. Equality in (7) gives a uniform Schmidt vector on a maximizing rank.

## 5. The transition between ranks two and three

Take $p=p_2=\log3/\log(3/2)$ and $t=1/p$. At a maximum $S=S_p\ge2^{-p}$. Define $w_i=\mu_i^p/S$. The [two-amplitude theorem](disk.md) and $S^t\ge1/2$ give
$$
 \sum_i w_i=1,\qquad w_1^{2t}+w_2^{2t}\le1. \tag{9}
$$
By (3),
$$
 1\ge 2S^{2t}\sum_i w_i^{2t}+S^t\sum_i w_i^{1+t}
 \ge\tfrac12\sum_i(w_i^{2t}+w_i^{1+t}).
$$
We prove that for any decreasing probability vector satisfying (9),
$$
 \sum_i f(w_i)\ge0,\qquad f(w)=w^{2t}+w^{1+t}-2w, \tag{10}
$$
with equality only for a point mass or three equal positive entries.

In fact $3^{-t}=2/3$, so $f(1/3)=f(1)=0$. The bounds
$$
 0.369<t<0.37,\quad 0.15^{0.74}>0.245,\quad
 0.15^{0.37}>0.495,\quad 0.7^{0.74}>0.768
$$
follow from $3^{631}>2^{1000}$, $3^{63}<2^{100}$ and raising the remaining inequalities to the power 100. For $0<w\le1/3$, $g_0(w)=f(w)/w$ has derivative with the sign of $2t-1+t w^{1-t}$, which is strictly negative since $3^{t-1}=1/2$. Thus $f\ge0$ there with equality only at $1/3$.

The sign of $f''(w)$ is that of $(1+t)w^{1-t}-2(1-2t)$. Hence $f$ is strictly convex on $[1/3,1]$ with at most one curvature change to its left. We need
$$
 f(w)\ge f'(1/3)(w-1/3)\qquad(0.15\le w\le1), \tag{11}
$$
with equality only at $1/3$. We have $f'(1/3)=(10t-4)/3>-31/300$, while
$$
 f(0.15)>0.245+0.15\cdot0.495-0.3=0.01925
 >(31/300)(1/3-0.15).
$$
Use the tangent inequality on the convex part and the chord bound on any remaining concave part to obtain (11).

Write $x=w_1,y=w_2$, padding by zero. It suffices to consider $1/3<x<1$. If $y\le0.15$, the tangent at one gives
$$
 f(x)\ge-(3t-1)(1-x),\qquad
 \sum_{i\ge2} f(w_i)\ge(1-x)g_0(0.15)>(3t-1)(1-x).
$$
For $y>0.15$ we must have $x+y<0.85$. Otherwise reduce them to sum $0.85$ keeping each at least $0.15$ and use concavity and monotonicity to get $x^{2t}+y^{2t}\ge0.7^{2t}+0.15^{2t}>1$, contrary to (9).

Put $z_0=1-x-y>0.15$. If $y\ge(1-x)/2$, then $z_0\le(1-x)/2<1/3$, so the contribution from $i\ge3$ is at least $f(z_0)$ by monotonicity of $g_0$. Apply (11) to $x,y,z_0$ to get a strictly positive sum. If $y<(1-x)/2$, the sum over all $i\ge2$ is at least $2 f((1-x)/2)$ by the same monotonicity. Apply (11) to $x,(1-x)/2,(1-x)/2$ for strict positivity again. This proves (10).

It follows that $S=2^{-p}$ and equality holds in (3), forcing $z=1$. The negative spectrum of a pure partial transpose and equality in (10) now give precisely the allowed uniform rank-two and rank-three examples.

## 6. Interpolation and the sharp radius

For $1\le p\le2$, $S_p\le S_1^{2-p} S_2^{p-1}$, and both bounds are attained at uniform rank $d$. For $2<p\le2+1/(d-1)$ put $a=S_{p+1}/S_p$ at the maximum. Jensen for $x^{2-p}$ with probabilities $\mu_i^p/S_p$ and (3) give
$$
 S_p\le a^{p-2} S_2\le\tfrac12a^{p-2}\min\{1-1/d,1-a\}.
$$
This is maximized only at $a=1/d$. Equality forces $S_2=(d-1)/(2d)$, proving the claim in this range.

At $p=2+1/r$ the optimal continuous rank is $r+1$, and at $p=2+1/(r-1)$ it is $r$. Thus $2+1/r<p_r<2+1/(r-1)$ and the switch exponents in (2) strictly decrease with $r$. We have $p_3<2.41$ by $2^{100}<(4/3)^{241}$. Section 4 therefore covers $p_{d-1},\dots,p_3$ when $d\ge4$. Section 5 supplies $p_2$. For $d=3$ interpolate from $2+1/(d-1)$ to $p_2$. For $d=2$ the initial range already reaches three.

Whenever the same rank $r$ attains the maximum at two exponents, Hölder bounds $\log S_p$ between them by the chord joining the two values, precisely $\log K_r-p\log r$. Equality at an interior exponent forces equality at both ends. This gives all intervening exponents. For $p>p_2$ use $S_p\le 2^{p_2-p} S_{p_2}$ since every negative magnitude is at most $1/2$. Only uniform rank two gives equality there.

Finally, for positive $X$ and $1<q\le\infty$,
$$
 \mathrm{Tr}[W(I+X)]\ge1-S_p(W)^{1/p}\|X\|_q
$$
by Hölder. For $q=1$ use the individual bound $1/2$. Duality with the block-positive cone gives absolute separability at the stated radius. For any maximizing $r$, let $P$ be the projector onto the negative space of the corresponding uniform pure partial transpose. Then $X=2P/(r-1)$ has the stated norm and zero pairing. Increasing its coefficient violates PPT in this orientation. This proves both sharp radii.
